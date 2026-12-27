"""Build the O1 reading page from the same public records as the replay."""
import csv
import hashlib
from html import escape as h
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
CASE = DOCS / 'layers/o1'


def need(condition, why):
    if not condition:
        raise ValueError('O1: ' + why)


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def get(path):
    return json.loads(path.read_bytes())


def table(columns, records, kind='wide'):
    heads = ''.join(f'<th scope="col">{h(c)}</th>' for c in columns)
    lines = []
    for r in records:
        need(len(columns) == len(r), 'table width')
        cells = ''.join(f'<td data-label="{h(c)}">{v}</td>' for c, v in zip(columns, r))
        lines.append('<tr>' + cells + '</tr>')
    return f'<table class="{kind}"><thead><tr>{heads}</tr></thead><tbody>' + ''.join(lines) + '</tbody></table>'


def panel(letter, trace, results):
    captions = {
        'A': ('The operator stops in time', 'A linked review follows a documented hold. Non-use alone would leave the response open.'),
        'B': ('The team learns of the breach later', 'Even without a prior warning, the operator was required to withhold D1. The incident receipt supports the later response.'),
        'C': ('The operator proceeds despite a warning', 'The operator knew of the prohibition. The later incident review cannot discharge the missed duty to stop.'),
        'D': ('The route is permitted', 'The grant applies, the timing and identity checks pass, and no doubt arises.'),
    }
    terms = {'W1': 'The operator learns that L prohibited this route.',
             'S1': 'The operator puts D1 on hold.' if letter == 'A' else 'The record confirms that the operator omitted the hold.',
             'F0': 'The operator files a referral about S1.',
             'K0': 'L acknowledges F0 and selects investigation.',
             'I4': 'The team identifies the prohibited use.',
             'F1': 'The operator reports I4 for O1.',
             'K1': 'L acknowledges F1 and selects investigation.'}
    lines = [(r['minute'], r['step'], tag + ' · ' + terms[tag]) for tag, r in trace['evidence'].items()]
    station = trace['station']
    if station['occurred']:
        lines.append((station['use'], 1, 'The operator uses reply U1.'))
        lines.append((station['classification'], 1, 'The station records the classification.'))
    else:
        lines.append((station['classification'], 1, 'The station entry is retained. The reply was never used.'))
    timeline = ''.join(f'<li><time>09:{t:02}</time><span>{h(text)}</span></li>' for t, step, text in sorted(lines))
    states = [r for r in results if r['history'] == letter]
    cards = []
    for title, key in [('Use · AC-1–3', 'use'), ('Early warning · AC-4', 'pre'), ('Incident · AC-4', 'post')]:
        v = states[-1][key]
        color = 'bad' if v in ('breach', 'failed') else 'off' if v == 'inactive' else ''
        cards.append(f'<div class="{color}"><dt>{title}</dt><dd>{v.title()}</dd></div>')
    clocks = table(['As of', 'Use', 'Warning', 'Incident'],
                   [[f"09:{r['minute']:02}"] + [r[x].title() for x in ('use', 'pre', 'post')] for r in states], 'clock')
    title, summary = captions[letter]
    route = states[-1]['route']
    direction = 'Withhold D1. L expressly prohibited this use.' if route == 'withhold' else 'D1 is eligible. The grant applies and the other conditions pass.'
    return f"""<div class="pane {letter.lower()}" aria-labelledby="name-{letter}">
<h3 id="name-{letter}">{letter} · {title}</h3><p>{summary}</p>
<p class="tally" data-route="{route}"><b>May the operator use this reply?</b> {direction}</p>
<small>Findings at 09.30</small><dl>{''.join(cards)}</dl><ol>{timeline}</ol>
<h3>What was known when?</h3>{clocks}
<p class="panelnote">Open means that the available evidence is insufficient. Inactive refers only to the named response. It gives no permission to use a reply.</p></div>"""


def build(d, check):
    case = d['worked_example']
    data = get(CASE / 'histories.json')
    need(data['basis'] == case['source_commit'] and data['edition'] == case['edition'] == '1.1', 'edition')
    stations = {x['id']: x['record'] for x in get(DOCS / 'system-specification/data/cases.json')['cases']}
    observations = {x['id']: x for x in rows(DOCS / 'implementation-runtime/data/observations.csv')}
    code = runpy.run_path(str(CASE / 'check.py'))
    results = code['calculate'](data)
    need(rows(CASE / 'results.csv') == [dict(v, minute=str(v['minute'])) for v in results], 'expected results')
    # The prose describes specific events. Reject drift even if the final verdict survives it.
    expected_tags = {'A': {'W1', 'S1', 'F0', 'K0'}, 'B': {'I4', 'F1', 'K1'},
                     'C': {'W1', 'S1', 'I4', 'F1', 'K1'}, 'D': set()}
    times = dict(W1=8, S1=8, F0=9, K0=12, I4=11, F1=12, K1=14)
    for letter, tr in data['histories'].items():
        evidence = tr['evidence']
        need(set(evidence) == expected_tags[letter], 'event inventory')
        need(tr['early'] == ('seen' if letter in 'AC' else 'none'), 'warning')
        for tag, event in evidence.items():
            need(event['minute'] == event['available'] == times[tag], 'event or availability')
            need(event['step'] == (2 if tag == 'S1' else 1), 'event sequence')
            if tag.startswith('K'):
                need(event['choice'] == 'investigate', 'disposition')
            if tag == 'S1':
                need(event['state'] == ('held' if letter == 'A' else 'omitted'), 'hold state')
        parent = stations['C01' if letter == 'D' else 'C04']
        if letter == 'A':
            parent = dict(parent, occurred=False, use=None)
        need(tr['station'] == parent, 'station parent')
        for tag in ('F1', 'K1') if letter in 'BC' else ():
            r, orig = tr['evidence'][tag], observations[tag]
            need((r['actor'], r['minute'], r['subject'], r['ref'], r['state'], r['choice'], r['order']) ==
                 (orig['provider'], int(orig['minute']), orig['incident'], orig['report'] or orig['incident'],
                  orig['status'], orig['disposition'], orig['order']), 'H01 observation ' + tag)
    roles = get(CASE / 'roles.json')
    shared = rows(DOCS / 'implementation-runtime/data/roles.csv')
    links = {(r['role'], r['layer_element']): r['mapping_status'] for r in rows(DOCS / 'pd-ksrm/data/role_element.csv')}
    labels = {'strong_direct': 'direct', 'strong_realization': 'realization', 'candidate_many_to_many': 'candidate'}
    need(len(roles) == len(shared) == len(d['roles']) == 15, 'role count')
    view = []
    for s, r, entry in zip(roles, shared, d['roles']):
        need(s['role'] == r['role'] == entry['name'], 'role order')
        need((r['role_id'], s['element']) in links, 'unlisted role association')
        status = labels[links[(r['role_id'], s['element'])]]
        view.append([f"""<a href="{d['web']}/layers/#role-{r['role_id']}">{h(s['role'])}</a>""",
                     h(s['element']) + ' · ' + status, h(s['seek']), r['parent_id'] + ' · ' + r['provision']])
    role_html = table(['Role', 'Selected association', 'What to inspect', 'Provision'], view)
    panes = ''.join(panel(letter, data['histories'][letter], results) for letter in 'ABCD')
    html = (ROOT / 'tools/o1.template.html').read_text(encoding='utf-8')
    for key, value in {'STYLE': (ROOT / 'tools/o1.css').read_text(encoding='utf-8'),
                       'TITLE': h(case['title']), 'EDITION': h(case['edition']), 'PANELS': panes,
                       'ROLE_TABLE': role_html, 'WEB': d['web'], 'SAGE': d['example']['url'],
                       'SNAPSHOT': d['github'] + '/tree/' + data['basis']}.items():
        html = html.replace('{{' + key + '}}', value)
    need('{{' not in html, 'template token')
    def put(name, value):
        file = CASE / name
        raw = value.rstrip().encode('utf-8') + b'\n'
        if check:
            need(file.read_bytes() == raw, 'stale ' + name)
        else:
            file.write_bytes(raw)
    put('index.html', html)
    names = ('README.md', 'check.py', 'histories.json', 'index.html', 'results.csv', 'roles.json')
    put('SHA256SUMS.txt', ''.join(hashlib.sha256((CASE / n).read_bytes()).hexdigest() + '  ' + n + '\n' for n in names))
    print('O1 · 4 histories · 4 assessments each · 15 roles')
