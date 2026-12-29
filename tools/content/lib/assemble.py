"""Fill placeholders in a new chapter draft from the chapter's previous version.
  {{COMPARISON}}                       -> the old <ComparisonTable .../> block
  {{USECASES finance=0 healthcare=2}}  -> <UseCaseGrid> with those cards only
  {{DEEPDIVE}}                         -> the old Deep-Dive section body
  {{DEEPDIVE_PART "Bold heading"}}     -> one bold-led paragraph from the old Deep-Dive
"""
import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import re, sys, glob, os
import os as _os
PH = _os.environ.get('PHASE', '01-ai-ml-foundations')
_legacy = PH == '01-ai-ml-foundations'
OLD = WORK + '/old_p1/' if _legacy else f'{WORK}/old/{PH}/'
NEW = WORK + '/new_p1/' if _legacy else f'{WORK}/new/{PH}/'
DST = f'{ROOT}/docs/{PH}/'

def block(text, tag):
    m = re.search(r'<' + tag + r'\b.*?\n/>', text, re.S)
    return m.group(0) if m else ''

def cards(text, domain):
    m = re.search(domain + r'=\{\[(.*?)\n  \]\}', text, re.S)
    return [c.strip().rstrip(',') for c in re.findall(r'\n    (\{title:.*?\}),?(?=\n|$)', m.group(1))] if m else []

def section(text, name):
    m = re.search(r'## ' + re.escape(name) + r'\n(.*?)\n## ', text, re.S)
    return m.group(1).strip() if m else ''

for path in sorted(glob.glob(NEW + '*.mdx')) if len(sys.argv) < 2 else [NEW + a for a in sys.argv[1:]]:
    name = os.path.basename(path)
    new, old = open(path).read(), open(OLD + name).read()
    # Keep the chapter's existing front matter; add fields the draft sets.
    fm_old = re.match(r'^---\n(.*?)\n---\n', old, re.S).group(1)
    m = re.match(r'^---\n(.*?)\n---\n', new, re.S)
    extra = m.group(1) if m else ''
    keys = {l.split(':')[0] for l in extra.splitlines() if ':' in l}
    fm = '\n'.join([l for l in fm_old.splitlines() if l.split(':')[0] not in keys] + extra.splitlines())
    new = '---\n' + fm + '\n---\n' + (new[m.end():] if m else new)
    new = new.replace('{{COMPARISON}}', block(old, 'ComparisonTable'))
    def uc(m):
        parts = dict(p.split('=') for p in m.group(1).split())
        out = ['<UseCaseGrid']
        for dom, idx in parts.items():
            cs = cards(old, dom)
            picked = [cs[int(i)] for i in idx.split(',')]
            out.append(f'  {dom}={{[\n    ' + ',\n    '.join(picked) + ',\n  ]}')
        return '\n'.join(out) + '\n/>'
    new = re.sub(r'\{\{USECASES ([^}]*)\}\}', uc, new)
    dd = section(old, 'Deep-Dive Explanation') or section(old, 'High-Level Explanation')
    new = new.replace('{{DEEPDIVE}}', dd)
    def part(m):
        p = re.search(r'(\*\*' + re.escape(m.group(1)) + r'.*?)(?=\n\n\*\*|\Z)', dd, re.S)
        if not p: raise SystemExit(f'{name}: no deep-dive part {m.group(1)!r}')
        return p.group(1).strip()
    new = re.sub(r'\{\{DEEPDIVE_PART "([^"]*)"\}\}', part, new)
    # Chapter-specific clean-ups of reused Deep-Dive text
    new = re.sub(r'\s*\(Phase 15 covers this in\s+depth\)', '', new)
    left = re.findall(r'\{\{[A-Z_]+[^}]*\}\}', new)
    if left: raise SystemExit(f'{name}: unfilled {left}')
    open(DST + name, 'w').write(new)
    print('wrote', name, len(new.split()), 'words')
