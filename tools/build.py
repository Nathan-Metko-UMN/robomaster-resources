"""Build the readable pages from data/entries. Run from the repo root: python tools/build.py"""
import json, pathlib, re, sys
from collections import defaultdict
R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
TAX = json.loads((R / 'data/taxonomy.json').read_text(encoding='utf8'))
INLINE, PICKS, PER_PAGE = 30, 12, 400
LANG = {'zh': 'Chinese', 'en': 'English', 'both': 'Chinese + English', 'other': 'Other'}
NOTE = '<!-- Built by tools/build.py from data/. Edit the data, not this page. -->\n'

def esc(s): return re.sub(r'\s+', ' ', str(s)).replace('|', '/').replace('[', '(').replace(']', ')').strip()
def link(t, u): return f"[{esc(t)}]({u.replace(' ', '%20').replace('(', '%28').replace(')', '%29')})"
def load():
    E = []
    for f in sorted((R / 'data/entries').rglob('*.json')):
        for e in json.loads(f.read_text(encoding='utf8')): e['_f'] = f.name; E.append(e)
    return E
def label(x):
    n, u = x['name'], x['url'].lower()
    if 'pan.baidu.com' in u: return 'Baidu Pan' + (f" (code {x['code']})" if x.get('code') else '')
    for h, t in (('github.com', 'GitHub'), ('gitee.com', 'Gitee'), ('bilibili.com', 'Bilibili'), ('youtube.com', 'YouTube'), ('youtu.be', 'YouTube')):
        if h in u: return t
    m = re.search(r'\.(pdf|zip|rar|7z|step|stp|docx?|pptx?|xlsx?|stl|epro2?)$', n.lower()) or re.search(r'\.(pdf|zip|rar|7z|step|stp|docx?|pptx?|xlsx?|stl|epro2?)(?:$|\?)', u)
    return m.group(1).upper() if m else (esc(n)[:28] if re.fullmatch(r'[\x20-\x7e]+', n) else 'File')
def row(e, up):
    who = ' · '.join(str(x) for x in (e.get('team'), e.get('season')) if x)
    more = [link(label(x), x['url']) for x in e.get('files') or []][:5]
    if e.get('_card'): more.insert(0, link('English notes', up + e['_card']))
    if e.get('_pdf'): more.insert(0, link('English PDF', up + e['_pdf']))
    if e.get('access'): more.append(esc(e['access']))
    return f"| {'⭐ ' if e.get('star') else ''}{link(e['title'], e['url'])} | {esc(e['desc'])} | {esc(who)} | {LANG.get(e['lang'], e['lang'])} | {'<br>'.join(more)} |"
HEAD = '| Resource | What you get | Team · season | Language | More |\n|---|---|---|---|---|\n'
def order(E): return sorted(E, key=lambda e: (not e.get('_pdf'), not e.get('star'), -(e.get('season') or 0), e['title'].lower()))
def write(p, s):
    p = R / p; p.parent.mkdir(parents=True, exist_ok=True); s = s.rstrip() + '\n'
    if not p.exists() or p.read_text(encoding='utf8') != s: p.write_text(s, encoding='utf8', newline='\n')
def norm(u): return re.sub(r'^(www|m)\.', '', re.sub(r'^https?://', '', u.strip().lower())).split('?')[0].rstrip('/')

def main():
    E = load(); by = defaultdict(list); docs = []; src = defaultdict(dict)
    for f in sorted((R / 'translations').rglob('meta.json')) if (R / 'translations').exists() else []:
        m = json.loads(f.read_text(encoding='utf8')); m['_d'] = f.parent.relative_to(R).as_posix(); docs.append(m)
        for u in [m.get('page')] + [m.get('source')]:
            if u and m.get('pdf'): src[norm(u)]['_pdf'] = f"{m['_d']}/{m['pdf']}"
    for f in sorted((R / 'cards').rglob('*.md')) if (R / 'cards').exists() else []:
        m = re.search(r'<!-- source: (\S+) -->', f.read_text(encoding='utf8')[:600])
        if m: src[norm(m.group(1))]['_card'] = f.relative_to(R).as_posix()
    for e in E:
        for u in [e['url']] + [x['url'] for x in e.get('files') or []]:
            for k, v in src.get(norm(u), {}).items(): e.setdefault(k, v)
        for c in [e['cat']] + (e.get('also') or []): by[c].append(e)
    rows = []
    for c, v in TAX.items():
        tot = len({id(e) for s in v['subs'] for e in by[f'{c}/{s}']}); rows.append((c, v, tot))
        if not tot: continue
        o = [NOTE + f"# {v['title']}", '', v['blurb'], '', '| Section | Links |', '|---|---|']; body = []
        for s, t in v['subs'].items():
            L = order(by[f'{c}/{s}'])
            if not L: continue
            big = len(L) > INLINE; o.append(f"| [{t}]({s + '.md' if big else '#' + re.sub(r'[^a-z0-9 _-]', '', t.lower()).replace(' ', '-')}) | {len(L)} |")
            show = [e for e in L if e.get('star') or e.get('_pdf')][:PICKS] if big else L
            if big and not show: show = L[:6]
            body += ['', f'## {t}', '']
            if big: body += [f'Best picks. See [all {len(L)}]({s}.md).', '']
            body.append(HEAD + '\n'.join(row(e, '../') for e in show))
            if big:
                pages = [L[i:i + PER_PAGE] for i in range(0, len(L), PER_PAGE)]
                for i, P in enumerate(pages):
                    name = f"{c}/{s}{'-' + str(i + 1) if i else ''}.md"; nav = ' · '.join(f"[Page {j + 1}]({s}{'-' + str(j + 1) if j else ''}.md)" for j in range(len(pages))) if len(pages) > 1 else ''
                    write(name, NOTE + f"# {t}\n\n[{v['title']}](README.md) · {len(L)} links, best first\n\n{nav + chr(10) + chr(10) if nav else ''}" + HEAD + '\n'.join(row(e, '../') for e in P))
        write(f'{c}/README.md', '\n'.join(o + body))
    if docs:
        o = [NOTE + '# Translated documents', '', 'English versions of Chinese PDFs whose license allows translation. Each folder names the authors, source and license.', '', '| Document | Topic | Team | Pages | License | Original |', '|---|---|---|---|---|---|']
        for m in sorted(docs, key=lambda m: (m.get('cat', ''), m['title'].lower())):
            if m.get('pdf'): o.append(f"| {link(m['title'], m['_d'].split('/', 1)[1] + '/' + m['pdf'])} | {esc(m.get('cat', ''))} | {esc(m.get('team', ''))} | {m.get('pages', '')} | {esc(m.get('license', ''))} | {link('Source', m.get('page') or m.get('source'))} |")
        write('translations/README.md', '\n'.join(o))
    uniq = len({norm(e['url']) + e['title'] for e in E}); t = (R / 'tools/README.template.md').read_text(encoding='utf8')
    table = '| Section | What is inside | Links |\n|---|---|---|\n' + '\n'.join(f"| [{v['title']}]({c}/README.md) | {v['blurb']} | {n:,} |" for c, v, n in rows if n)
    cards = len(list((R / 'cards').rglob('*.md'))) if (R / 'cards').exists() else 0
    write('README.md', t.replace('{{TABLE}}', table).replace('{{TOTAL}}', f'{uniq:,}').replace('{{PDFS}}', str(sum(1 for m in docs if m.get('pdf')))).replace('{{CARDS}}', str(cards)))
    print('entries', uniq, 'pages', len(rows), 'translations', len(docs), 'cards', cards)
main()
