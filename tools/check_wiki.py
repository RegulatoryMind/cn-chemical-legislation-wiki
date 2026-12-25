"""Quality checks for the bilingual wiki. Run from the repository root:  python tools/check_wiki.py

Exit code 1 if a problem is found.
"""
import json, os, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding='utf-8')

def read(p):
    """Read a file, also when its full path exceeds the Windows 260-character limit."""
    s = str(p)
    if os.name == 'nt' and not s.startswith('\\\\?\\'):
        s = '\\\\?\\' + s
    with open(s, encoding='utf-8') as f:
        return f.read()

def links(t):
    return [m.rstrip('\\').strip() for m in re.findall(r'\[\[([^\]|#]+)', t)]

rows = json.loads(read(ROOT / 'tools' / 'registry.json'))['rows']
legal = {p.stem for p in (ROOT / 'legal-texts').rglob('*.md') if p.name != 'README.md'}
pages = {l: {p.stem: p for p in (ROOT / 'wiki' / l).rglob('*.md')} for l in ('en', 'zh')}
to_zh = {r['en'].lower(): r['zh'] for r in rows}
low = {l: {n.lower() for n in pages[l]} for l in pages}
KEYS = ('type', 'title', 'lang', 'counterpart', 'status', 'jurisdiction', 'last_verified', 'tags')

missing, broken, no_fm, no_kt, parity = [], [], [], [], []
for l in pages:
    for name, p in pages[l].items():
        t = read(p)
        end = t.find('\n---', 3) if t.startswith('---') else -1
        if end < 0 or not all(re.search(rf'^{k}:', t[:end], re.M) for k in KEYS):
            no_fm.append(name)
        if p.relative_to(ROOT / 'wiki' / l).parts[0] == 'analyses' and f"> **{'Key takeaways' if l == 'en' else '要点'}**" not in t:
            no_kt.append(name)
        partner = re.search(r'^counterpart: "?\[\[(.+?)\]\]', t, re.M)
        partner = partner.group(1) if partner else ''
        for k in links(t):
            if k.lower() not in low[l] and k not in legal and k != partner:
                broken.append((l, name, k))
for r in rows:
    if r['en'] not in pages['en'] or r['zh'] not in pages['zh']:
        missing.append(r['en']); continue
    e, z = (re.sub(r'(?s)\A---.*?\n---', '', read(pages[l][r[l]])) for l in ('en', 'zh'))
    if len(re.findall(r'^#{1,6} ', e, re.M)) != len(re.findall(r'^#{1,6} ', z, re.M)): parity.append((r['en'], 'headings'))
    if len(re.findall(r'^\s*\|.*\|\s*$', e, re.M)) != len(re.findall(r'^\s*\|.*\|\s*$', z, re.M)): parity.append((r['en'], 'table rows'))
    le = {to_zh.get(k.lower(), k) for k in links(e)} - {r['zh']}
    lz = set(links(z)) - {r['zh'], r['en']}
    if {k.lower() for k in le} != {k.lower() for k in lz}: parity.append((r['en'], 'links'))

def show(title, items, limit=30):
    print(f'{"OK  " if not items else "!!  "}{title}: {len(items)}')
    for x in items[:limit]: print('      ', x)
    if len(items) > limit: print(f'       ... and {len(items) - limit} more')

print(f"Wiki pages: {len(pages['en'])} English + {len(pages['zh'])} Chinese | legal texts: {len(legal)}\n")
show('Registry pages missing in a language', missing)
show('Broken wikilinks', broken)
show('Pages without complete frontmatter', no_fm)
show('Analysis pages without a takeaways box', no_kt)
show('Differences between English and Chinese pages', parity)
sys.exit(1 if (missing or broken or no_fm or no_kt or parity) else 0)
