"""Public P3 supplement: preserve the reviewed ZIP and replay public checks."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
FOLDER = ROOT / 'docs/research/p3/v1.1'
ARCHIVE = FOLDER / 'PD-KST_CEF_P3_Reader_Candidate_v1_1.zip'
DIGEST = 'bb017b28da20869a3ce0ea5ac0ef672be38cf335cbad74adeebf99b24dbc237c'
MEMBERS = {'reader/' + f for f in ('NOTE_EN.md', 'README.md', 'SHA256SUMS', 'check.py',
    'data/controls.csv', 'data/merges.csv', 'data/pools.csv', 'data/queries.csv',
    'data/ranking.csv', 'data/reported.json', 'data/sensitivity.csv')}

def need(ok, what):
    if not ok:
        raise ValueError(what)

def main():
    need(sha256(ARCHIVE.read_bytes()).hexdigest() == DIGEST, 'Reviewed P3 ZIP digest')
    with ZipFile(ARCHIVE) as z:
        names = z.namelist()
        need(len(names) == len(MEMBERS) and set(names) == MEMBERS, 'P3 ZIP allowlist')
        need(z.testzip() is None, 'P3 ZIP CRC')
        found = {p.relative_to(FOLDER).as_posix() for p in (FOLDER/'reader').rglob('*') if p.is_file()}
        need(found == MEMBERS, 'Public P3 reader inventory')
        for name in sorted(MEMBERS):
            p = FOLDER / name
            need(not p.is_symlink() and p.read_bytes() == z.read(name), 'ZIP / public reader: '+name)
    landing = (FOLDER/'index.html').read_text(encoding='utf-8')
    need(DIGEST in landing and ARCHIVE.name in landing, 'Download and digest on Pages')
    for path in ('README.md','ROLE_EVIDENCE.md','docs/layers/evidence/README.md'):
        need('research/p3/v1.1/reader/NOTE_EN.md' in (ROOT/path).read_text(encoding='utf-8'),
             'Missing supplement note link: '+path)
    for path in ('docs/index.html','docs/paper.html','docs/layers/evidence/index.html'):
        need('research/p3/v1.1/index.html' in (ROOT/path).read_text(encoding='utf-8'),
             'Missing supplement Pages link: '+path)
    run = subprocess.run([sys.executable,'-IB','check.py','--ranks',
        str(ROOT/'reader/evidence/ranks.csv')], cwd=FOLDER/'reader',
        encoding='utf-8', stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
    need(run.returncode == 0, 'P3 reader check failed\n'+run.stdout[-2000:])
    for marker in ('Five tables and linked text matched. 28 data rows.',
                   'Public A8 ranks: verified for CEF15, PKAF4 and text.',
                   'Aggregate and reported inputs only. No private retrieval rerun.'):
        need(marker in run.stdout,'P3 reader marker: '+marker)
    print('P3 v1.1 verified · 11 public files · 28 rows · published ranks · unchanged archive')

if __name__ == '__main__':
    main()
