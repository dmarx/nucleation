# scratch/tools/adoption_signals.py
# Evidence that a Proposed ADR is functionally adopted, derived from the tree
# on each pass and kept nowhere (the adoption-review skill, step 1).
# Usage: python3 -I scratch/tools/adoption_signals.py <repo root> <out.json> [YYYY-MM-DD] [--lint=LOG]
# --lint reads a `luria lint` log (a CI job's log will do) and adds `unack`:
# the sites the lint lists as citing the decision unacknowledged, which is what
# adopting it would clear. The other counts are of acknowledged citations.
import re, sys, yaml, pathlib, datetime as dt, subprocess, json
flags = [a for a in sys.argv[1:] if a.startswith('--')]
args = [a for a in sys.argv[1:] if not a.startswith('--')]
root = pathlib.Path(args[0])
today = dt.date.fromisoformat(args[2]) if len(args) > 2 else dt.date.today()
unack = {}
for f in flags:
    if f.startswith('--lint='):
        cur = None
        for line in open(f[7:], errors='ignore'):
            line = re.sub(r'^\S+Z ', '', line.rstrip('\n'))
            m = re.match(r'  (\S+) is \w+, cited', line)
            if m:
                cur = m.group(1) if m.group(1).startswith('ADR-') else None
                if cur: unack[cur] = 0
                continue
            if cur and line.startswith('    '): unack[cur] += 1
            elif not line.startswith('  '): cur = None
def fm(p):
    t = p.read_text(); e = t.index('\n---\n', 4); return yaml.safe_load(t[4:e]), t
adrs = {}
for p in sorted((root/'record/decisions.d').glob('ADR-*.md')):
    m, t = fm(p); code = p.stem
    if str(m.get('status')).strip("'") != 'Proposed': continue
    adrs[code] = dict(title=m['title'], date=str(m.get('date')), number=m.get('number'), formerly=m.get('formerly') or [])
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and not str(p.relative_to(root)).startswith('docs/') and p.suffix in ('.md','.yml','.yaml','.py','.sh','.j2')]
texts = {str(p.relative_to(root)): p.read_text(errors='ignore') for p in files}
rows = []
for code, a in adrs.items():
    names = [code] + list(a['formerly'])
    pat = re.compile(r'\b(' + '|'.join(map(re.escape, names)) + r')\b')
    cites = excuses = adopt_excuses = 0; where = {'CLAUDE.md':0,'skills':0,'workflows':0,'luria.yaml':0}
    citing_files = 0
    for path, t in texts.items():
        if path == f'record/decisions.d/{code}.md': continue
        n = len(pat.findall(t))
        if not n: continue
        citing_files += 1; cites += n
        if path == 'CLAUDE.md': where['CLAUDE.md'] += n
        elif path.startswith('.claude/skills'): where['skills'] += n
        elif path.startswith('.github'): where['workflows'] += n
        elif path == 'luria.yaml': where['luria.yaml'] += n
        for line in t.splitlines():
            if ('inactive-ok' in line or 'pattern-ok' in line) and pat.search(line):
                excuses += 1
                if re.search(r'until the owner adopts|the decision (this|these|that) .*(follow|carr|appl)|applied|first application', line, re.I): adopt_excuses += 1
    try: age = (today - dt.date.fromisoformat(a['date'].strip("'"))).days
    except Exception: age = None
    rows.append(dict(code=code, age=age, unack=unack.get(code, 0) if unack else None, files=citing_files, cites=cites, excuses=excuses, adopt=adopt_excuses, **where, title=a['title'][:110]))
rows.sort(key=lambda r: (-(r['CLAUDE.md']>0) - (r['skills']>0) - (r['workflows']>0), -r['adopt'], -r['files']))
json.dump(rows, open(args[1],'w'), indent=1)
print(f"{'code':14} {'age':>4} {'unack':>5} {'files':>5} {'exc':>4} {'adopt':>5} {'CLMD':>4} {'skl':>3} {'wf':>3} {'yaml':>4}  title")
for r in rows:
    print(f"{r['code']:14} {r['age'] if r['age'] is not None else '?':>4} {r['unack'] if r['unack'] is not None else '-':>5} {r['files']:>5} {r['excuses']:>4} {r['adopt']:>5} {r['CLAUDE.md']:>4} {r['skills']:>3} {r['workflows']:>3} {r['luria.yaml']:>4}  {r['title']}")
