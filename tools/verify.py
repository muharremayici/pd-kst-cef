"""Offline publication checks for a trusted checkout. Python 3.12, standard library."""
import argparse
from collections import Counter
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
READER = ROOT / 'reader'
CHECKS = ROOT / 'tools/checks'
LAYERS = ('pd-ksrm', 'erm', 'sedm', 'product-architecture',
          'system-specification', 'implementation-runtime')
RM, ER, SD, PA, SS, IR = [DOCS / x / 'data' for x in LAYERS]
O1 = DOCS / 'layers/o1'
CASES = ('AC2-no-time-left', 'AC2-time-unknown', 'SPA-known-ban', 'SPA-grant-unknown')
ZIP = 'PD-KST_CEF_v1_10_29_Okur.zip'


def read(path):
    return path.read_text(encoding='utf-8')


def data(path):
    return json.loads(read(path))


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as fp:
        return list(csv.DictReader(fp))


def digest(path):
    with path.open('rb') as fp:
        return hashlib.file_digest(fp, 'sha256').hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def same(actual, expected, label):
    require(actual == expected, f'{label} expected {expected!r}, got {actual!r}')


def files(folder):
    return {f for f in folder.rglob('*') if f.is_file() and '__pycache__' not in f.parts}


def paths_equal(found, expected):
    for action, paths in [('missing', expected-found), ('unlisted', found-expected)]:
        require(not paths, f'{action} {sorted(map(str, paths))[:5]}')


def manifest(folder):
    entries = {}
    for line in read(folder / 'SHA256SUMS.txt').splitlines():
        match = re.fullmatch(r'([a-f0-9]{64})  (.+)', line)
        require(match, f'bad checksum line {line!r}')
        sha, name = match.groups()
        p = folder / name
        require(p.resolve().is_relative_to(folder) and p.relative_to(folder).as_posix() == name
                and '..' not in p.parts and not p.is_symlink() and p not in entries, name)
        entries[p] = sha
    return entries


def inventory(folder):
    entries = manifest(folder)
    paths_equal(files(folder), set(entries) | {folder / 'SHA256SUMS.txt'})
    for p, sha in entries.items():
        same(digest(p), sha, p.relative_to(ROOT))
    return f'{len(entries)} hashes'


def release(archive):
    entries = manifest(DOCS)
    paths_equal(set(entries), set(DOCS.glob('*.pdf')) | {DOCS / ZIP})
    same(len(entries), 3, 'release assets')
    for p, sha in entries.items():
        if p.suffix == '.pdf':
            copy, = READER.rglob(p.name)
            for f in (p, copy):
                same(digest(f), sha, f.relative_to(ROOT))
    if archive:
        same(digest(archive), entries[DOCS / ZIP], 'reader ZIP')
    return '2 PDF pairs, reader ZIP ' + ('verified' if archive else 'NOT SUPPLIED (external)')


def pins():
    spec = data(CHECKS / 'edition.json')
    covered = {ROOT / n for n in spec['pins']}
    for p, sha in spec['pins'].items():
        same(digest(ROOT / p), sha, p)
    for folder in [READER, O1, *(DOCS / n for n in LAYERS)]:
        covered.update(manifest(folder))
    covered.update(DOCS.glob('*.pdf'))
    paths_equal(files(DOCS) | files(READER) | {CHECKS/'decisions.json'}, covered)
    return f'{len(spec["pins"])} pinned files including manifests'


def sources():
    verified = other = 0
    for name in LAYERS:
        for source in rows(DOCS / name / 'data/sources.csv'):
            access = source['access']
            if access.startswith(('Internal', 'Identity only')):
                other += 1
                continue
            if access.startswith('https://'):
                _, filename = access.split('/blob/')[1].split('/', 1)
                path = ROOT / filename
            else:
                path = DOCS / name / access
            require(path.resolve().is_relative_to(ROOT), access)
            same(digest(path), source['sha256'], f'{name}/{source["key"]} {access}')
            verified += 1
    same((verified, other), (63, 32), 'source rows')
    return f'{verified} local hashes, {other} internal or identity only'


def structure():
    edition = data(CHECKS / 'edition.json')
    cat = data(DOCS / 'layers/catalog.json')
    ex = cat['worked_example']
    history = data(O1 / 'histories.json')
    same(cat['theory'], edition['theory'], 'theory')
    same(ex['edition'], edition['example'], 'O1')
    same(history['basis'], ex['source_commit'], 'O1 basis')
    ids = 'theory reference engineering software family system implementation'.split()
    same([v['id'] for v in cat['layers']], ids, 'layer order')
    same([v['parent'] for v in cat['layers']], [None] + ids[:-1], 'parents')
    same(ex['layers'], ids, 'O1 path')
    require('Optional' in cat['layers'][4]['access'], 'optional architecture')
    same((cat['example']['layer'], cat['example']['parent']), ('implementation','family'), 'SAGE')
    theory = read(next((READER / 'manuscript').glob('PD-KST_Theory*.md')))
    names = [v['name'] for v in cat['roles']]
    same(len(set(names)), 15, 'roles')
    same(re.findall(r'^## 5\.\d+ (\w+) — ', theory, re.M), names, 'theory roles')
    for role in cat['roles']:
        heading = '## {section} {name} — {meaning}'.format(**role)
        require(heading in theory, heading)
    same([v['role'] for v in data(O1 / 'roles.json')], names, 'O1 roles')
    links = rows(RM / 'role_element.csv')
    same(len(links), 40, 'role associations')
    same(Counter(tuple(row.values()) for row in links),
         Counter((x['element'], x['region'], role, x['authority'])
                 for x in cat['elements'] for role in x['cef_roles']), 'associations')
    for layer in LAYERS:
        same(len(rows(DOCS / layer / 'data/dependencies.csv')), 15, layer)
    return '7 layers, 15 roles, 40 associations, optional product architecture, O1'


def decide(index):
    fixtures = data(CHECKS / 'decisions.json')
    same(tuple(r['id'] for r in fixtures), CASES, 'case ids')
    f = fixtures[index]
    if index < 2:
        same(f['base'], 'C15', 'base')
        base, = [c['record'] for c in data(SS/'cases.json')['cases'] if c['id'] == f['base']]
        actual = runpy.run_path(str(SS/'check_cases.py'))['assess'](base | f['change'])
    else:
        same(f['base'], 'Bench-A', 'base')
        cases = data(PA/'cases.json')
        scope = dict(product='Bench', station='A')
        actual = runpy.run_path(str(PA/'scope_check.py'))['classify'](
            cases['job'] | scope, cases['reply'] | scope | f['change'])
    same(list(actual), f['expected'], f['id'])
    return f"expected {f['expected']}, got {list(actual)}"


def joins():
    """Only join projections that refer to the same operation and time."""
    assess = runpy.run_path(str(O1/'check.py'))['assess']
    station = runpy.run_path(str(SS/'check_cases.py'))['assess']
    runtime = runpy.run_path(str(IR/'check_cases.py'))['check']
    classify = runpy.run_path(str(PA/'scope_check.py'))['classify']
    histories = data(O1/'histories.json')['histories']
    cases = {c['id']: c for c in data(IR/'cases.json')['cases']}
    obs = {v['id']: v for v in rows(IR/'observations.csv')}
    family = data(PA/'cases.json')
    software = data(SD/'cases.json')
    same(software['base']['request'], family['job'], 'SEDM request')
    same(software['receipt'], family['reply'], 'SEDM reply')
    for x in 'ABCD':
        trace = histories[x]
        rec = trace['station']
        same(rec['instruction'], family['job']['revision'], x + ' revision')
        same(rec['classification'] + 540, family['job']['classified'], x + ' classification')
        for t in (11, 12, 14, 30):
            result = assess(x, trace, t)
            pre = ('open' if t < 12 else 'supported') if x == 'A' else (
                'failed' if x == 'C' else 'inactive')
            post = ('open' if t < 14 else 'supported') if x in 'BC' else 'inactive'
            same((result['pre'], result['post'], result['route'], result['use']),
                 (pre, post, 'eligible' if x == 'D' else 'withhold',
                  {'A':'unused','B':'breach','C':'breach','D':'supported'}[x]), f'{x}/{t}')
        same(station(rec)[-1], result['use'], 'SS ' + x)
        if x != 'A':
            scope = dict(product='Bench', station='A')
            reply = family['reply'] | scope | {'permitted':rec['grant']=='yes'}
            same(classify(family['job'] | scope, reply), ('yes','yes' if x=='D' else 'no'), x)
            same(runtime(cases['H05' if x == 'D' else 'H01'], obs), result['post'], 'IR ' + x)
    trace = histories['A']
    trace['evidence']['K0']['order'] = 'O5'
    same([assess('A', trace, t)['pre'] for t in (11,12)], ['open','invalid'], 'K0 visibility')
    return '16 cutoffs, station and runtime projections, K0 hidden then inconsistent'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.feed(read(path))
        self.close()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == 'id':
                require(value not in self.ids, f'duplicate id {value}')
                self.ids.add(value)
            if key in ('href','src'):
                self.urls.append(value)


def links():
    pages = {p:Page(p) for p in DOCS.rglob('*.html')}
    same(len(pages), 14, 'HTML pages')
    counts = data(CHECKS / 'edition.json')['pages']
    paths_equal(set(DOCS.rglob('*.pdf')), {DOCS / p for p in counts})
    web = data(DOCS / 'layers/catalog.json')['web'].rstrip('/') + '/'
    groups = {p:v.urls for p,v in pages.items()}
    for p in DOCS.rglob('*.css'):
        groups[p] = re.findall(r'url\([\'"]?([^\'")]+)', read(p))
    for p in (ROOT/'README.md', ROOT/'LAYERS.md', ROOT/'ROLE_EVIDENCE.md', *DOCS.rglob('README.md'), DOCS/'layers/evidence/application.md', DOCS/'research/p3/v1.1/reader/NOTE_EN.md'):
        groups[p] = re.findall(r'\]\(([^)]+)\)', read(p))
    total = Counter()
    for p, urls in groups.items():
        for url in urls:
            u = urlsplit(url)
            if url.startswith(web):
                dest = DOCS / unquote(urlsplit(url[len(web):]).path)
            elif u.scheme or u.netloc:
                continue
            else:
                dest = p.parent / unquote(u.path) if u.path else p
            q = dest.resolve()
            if q.is_dir() and (p.suffix != '.md' or (q/'index.html').exists()):
                q = q/'index.html'
            label = f'{p.relative_to(ROOT)} -> {url}'
            boundary = ROOT if p.suffix == '.md' else DOCS
            require(q.is_relative_to(boundary) and q.exists(), label)
            total[p.suffix] += 1
            if not u.fragment:
                continue
            anchor = unquote(u.fragment).split('?')[0]
            if q in pages:
                require(anchor in pages[q].ids, label)
            elif q.suffix == '.pdf':
                require(re.fullmatch(r'page=[0-9]+', anchor)
                        and 1 <= int(anchor[5:]) <= counts[q.relative_to(DOCS).as_posix()], label)
            elif q.suffix == '.md':
                headings = re.findall(r'^#+ (.+)$', read(q), re.M)
                require(anchor in {h.lower().replace(' ','-') for h in headings}, label)
            else:
                raise ValueError(label)
            total['fragments'] += 1
    return str(dict(total))


def replay(wd, args, markers):
    p = subprocess.run([sys.executable, '-B', *args], cwd=wd, text=True,
                       encoding='utf-8', stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
    require(p.returncode == 0, f'{args} exit {p.returncode}\n{p.stdout[-1400:]}')
    for s in markers:
        require(s in p.stdout, f'{args} missing output {s!r}')
    return p.stdout.strip().splitlines()[-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--reader-zip', type=Path, help='also verify the external v1.10.29 archive')
    args = parser.parse_args()
    if not __debug__ or sys.version_info[:2] != (3,12):
        parser.error('use Python 3.12 without optimization')
    checks = []

    def test(name, fn, *params):
        try:
            result = fn(*params)
            checks.append(dict(name=name, ok=True, detail=result))
        except Exception as exc:
            checks.append(dict(name=name, ok=False, detail=f'{type(exc).__name__}: {exc}'))

    for i, name in enumerate(CASES):
        test(name, decide, i)
    test('O1-cross-check', joins)
    test('catalog', structure)
    test('edition', pins)
    for folder in [READER, *(DOCS / n for n in LAYERS), O1]:
        test('hash/' + folder.name, inventory, folder)
    test('assets', release, args.reader_zip)
    test('source-records', sources)
    test('local-links', links)
    test('reader', replay, READER, ['evidence/check_11029.py'],
         ['70 verified reader entries','All 135 original rows','Internal controls reproduced'])
    scripts = [('check_example', 'Rejected missing provider'), ('check_job', 'All 12 named'),
               ('receipt_check','All 16 examples'), ('scope_check','16 single-reply examples'),
               ('check_cases','C16 | open pass fail yes breach'), ('check_cases','H16 | C04 supported')]
    for layer, (script, marker) in zip(LAYERS, scripts, strict=True):
        test(layer, replay, DOCS/layer, [f'data/{script}.py'], [marker])
    test('O1', replay, O1, ['check.py'], ['A | 11 | withhold | unused | open | inactive',
                                         'D | 30 | eligible | supported | inactive'])
    test('after-C', replay, DOCS/'layers/evidence/after-c', ['check.py'],
         ['18 readings match the decision key', '8 earlier and 13 new boundary checks passed',
          '36 review probes passed', '8 effect checks passed', '3 handoff and timing checks passed'])
    test('evidence-guide', replay, ROOT, ['tools/checks/evidence.py'], ['Evidence guide verified'])
    test('P3-v1.1', replay, ROOT, ['tools/checks/p3.py'], ['P3 v1.1 verified'])
    test('generated', replay, ROOT, ['tools/build_layers.py','--check'], ['4 histories · 4 assessments each · 15 roles',
          '15 roles','40 associations'])
    ok = all(c['ok'] for c in checks)
    if args.json:
        print(json.dumps(dict(ok=ok, checks=checks), ensure_ascii=False, indent=2))
    else:
        for c in checks:
            print('PASS' if c['ok'] else 'FAIL', c['name'], c['detail'])
        print(sum(c['ok'] for c in checks), '/', len(checks), 'passed')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
