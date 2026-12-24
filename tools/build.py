"""Build every readable page from data/. Run from the repo root: python tools/build.py"""
import csv, html, io, json, pathlib, re, sys
from collections import Counter, OrderedDict, defaultdict
from urllib.parse import unquote
R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
def J(p, d=None): return json.loads((R / p).read_text(encoding='utf8')) if (R / p).exists() else d
TAX, TOP, TEAMS, GUIDES = J('data/taxonomy.json'), J('data/topics.json', {}), J('data/teams.json', {}), J('data/guides.json', {})
SHOW, SPLIT = 25, 230_000     # rows shown per table before the rest is folded away; page size (bytes) above which small items move to their own page
NOTE = '<!-- Built by tools/build.py from data/. Edit the data, not this page. -->\n'
KIND = {'code': 'code', 'tool': 'tool', 'cad': 'CAD', 'hardware': 'electronics', 'dataset': 'dataset', 'rules': 'rules', 'manual': 'manual', 'pdf': 'PDF', 'report': 'report', 'article': 'article', 'wiki': 'wiki',
        'course': 'course', 'slides': 'slides', 'template': 'template', 'paper': 'paper', 'video': 'video', 'thread': 'discussion', 'product': 'product', 'website': 'website', 'community': 'community'}
GROUPS = [('Designs, CAD and boards', ('cad', 'hardware')), ('Code and tools', ('code', 'tool', 'dataset')), ('Rules and manuals', ('rules', 'manual')), ('Guides, reports and articles', ('pdf', 'report', 'article', 'wiki', 'course', 'slides', 'template', 'paper')),
          ('Videos', ('video',)), ('Discussions', ('thread',)), ('Products, sites and communities', ('product', 'website', 'community'))]
EXT = r'\.(pdf|zip|rar|7z|step|stp|docx?|pptx?|xlsx?|stl|epro2?|sldasm|x_t)'
HOSTS = (('github.com', 'GitHub'), ('gitee.com', 'Gitee'), ('bilibili.com', 'Bilibili'), ('youtu', 'YouTube'), ('onshape', 'Onshape'), ('oshwhub', 'OSHWHub'), ('drive.google', 'Google Drive'), ('bbs.robomaster.com', 'Forum post'), ('zhihu.com', 'Zhihu'), ('csdn.net', 'CSDN'))

def esc(s): return re.sub(r'\s+', ' ', str(s)).replace('|', '/').replace('[', '(').replace(']', ')').replace('<', '&lt;').strip()
def link(t, u): return f"[{esc(t)}]({u.replace(' ', '%20').replace('(', '%28').replace(')', '%29')})"
def norm(u): return re.sub(r'^(www|m)\.', '', re.sub(r'^https?://', '', u.strip().lower())).split('?utm')[0].rstrip('/')
def anchor(t): return re.sub(r'[^a-z0-9 _-]', '', t.lower()).replace(' ', '-')
def slug(t): return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower())).strip('-')[:70].strip('-')
WROTE = set()
def write(p, s):
    WROTE.add(p); p = R / p; p.parent.mkdir(parents=True, exist_ok=True); s = re.sub(r'\n{3,}', '\n\n', s).rstrip() + '\n'
    if not p.exists() or p.read_text(encoding='utf8') != s: p.write_text(s, encoding='utf8', newline='\n')
def year(e): m = re.match(r'(20\d\d)', str(e.get('season') or '')); return int(m[1]) if m else 0
def label(x):
    n, u = x['name'], x['url'].lower(); m = re.search(EXT + '$', n.lower()) or re.search(EXT + r'(?:$|\?)', u)
    if 'pan.baidu.com' in u: return 'Baidu Pan' + (f" (code {x['code']})" if x.get('code') else '')
    k = m.group(1).upper() if m else ''; t = re.sub(EXT + '$', '', n, flags=re.I).strip()
    if re.fullmatch(r'[\x20-\x7e]{3,}', t) and not t.lower().startswith('http'):     # a readable name: show it, with the file type
        t = short(t, 52); return t if not k or k.lower() in t.lower() else f'{t} ({k})'
    return f'{k} (Chinese)' if k and re.search('[\u3400-\u9fff]', n) else k or next((t for h, t in HOSTS if h in u), 'File')
NAME = {}     # our own page or PDF -> its title
def short(t, n=60): t = esc(t); return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(' ,:;(-') + '...'
def own(e, up, n=4):
    """Links to our own English material: about this link itself (plain label), or about a file or project that it points to (label with a title)."""
    o = []
    for k, t in (('_pdf', '**English PDF**'), ('_card', 'English notes'), ('_repo', 'Repo notes'), ('_tour', 'Code tour')):
        A, B = e.get(k) or [], e.get(k + '2') or []
        if len(A) == 1: o.append(link(t, up + A[0]))
        else: o += [link(f'{t}: {short(NAME[p])}', up + p) for p in A[:n]] + ([f"{len(A) - n} more in {link('translations' if k == '_pdf' else 'notes', up + ('translations/README.md' if k == '_pdf' else 'notes/pdfs/README.md'))}"] if len(A) > n else [])
        o += [link(f'{t}: {short(NAME[p])}', up + p) for p in B[:n - 1]]
    return o
def more(e, up):
    used, F = defaultdict(int), []
    for x in (e.get('files') or [])[:6]:
        t = label(x); used[t] += 1; F.append(link(t + (f' {used[t]}' if used[t] > 1 else ''), x['url']))
    return ' · '.join(own(e, up) + F + ([esc(e['access'])] if e.get('access') else []))
def tag(e): return (' `EN`' if e['lang'] in ('en', 'both') else '')
def row(e, up):
    lic = str(e.get('license') or ''); lic = lic if 1 < len(lic) < 28 and lic.upper() != 'NOASSERTION' else ''
    who = ' · '.join(str(x) for x in (e.get('team'), e.get('season'), lic) if x)
    return f"| {'⭐ ' if e.get('best') else ''}{link(e['title'], e['url'])}{tag(e)} | {KIND.get(e['kind'], e['kind'])} | {esc(e['desc'])} | {esc(who)} | {more(e, up)} |"
HEAD = '| Resource | Type | What you get | Team · season · license | More |\n|---|---|---|---|---|\n'
def rank(e): return (not e.get('best'), not (e.get('_pdf') or e.get('_pdf2')), bool(e.get('minor')), -year(e), e['title'].lower())
def table(L, up, show=SHOW):
    s = HEAD + '\n'.join(row(e, up) for e in L[:show])
    if len(L) > show: s += f"\n\n<details><summary>Show {len(L) - show} more</summary>\n\n{HEAD}" + '\n'.join(row(e, up) for e in L[show:]) + '\n\n</details>'
    return s
def load():
    E = []
    for f in sorted((R / 'data/entries').rglob('*.json')): E += json.loads(f.read_text(encoding='utf8'))
    return E
def sources(E):
    """Attach our translations, notes and tours to the entries they belong to."""
    src = defaultdict(lambda: defaultdict(list)); docs, cards = [], []
    for f in sorted((R / 'translations').rglob('meta.json')) if (R / 'translations').exists() else []:
        m = json.loads(f.read_text(encoding='utf8')); m['_d'] = f.parent.relative_to(R).as_posix(); docs.append(m); NAME[f"{m['_d']}/{m['pdf']}"] = m['title']
        for u in {norm(x) for x in (m.get('page'), m.get('source')) if x}: src[u]['_pdf'].append(f"{m['_d']}/{m['pdf']}")
    for folder, key in (('notes/pdfs', '_card'), ('notes/repos', '_repo'), ('notes/code-tours', '_tour')):
        for f in sorted((R / folder).rglob('*.md')) if (R / folder).exists() else []:
            s = f.read_text(encoding='utf8'); g = lambda k: (re.search(rf'<!-- {k}: (.+?) -->', s) or [0, ''])[1]
            if not g('source'): continue
            p = f.relative_to(R).as_posix(); NAME[p] = s.split('\n')[0].lstrip('# ') if key == '_card' else unquote(g('source').rstrip('/').split('/')[-1]); cards.append({'p': p, 'k': key, 't': s.split('\n')[0].lstrip('# ').removeprefix('Code tour: '), 'cat': g('section'), 'about': g('about')}); src[norm(g('source'))][key].append(p)
    for e in E:
        for u in dict.fromkeys(norm(x) for x in [e['url']] + [x['url'] for x in e.get('files') or []]):
            for k, v in src.get(u, {}).items():
                q = k if u == norm(e['url']) else k + '2'; e[q] = [p for p in dict.fromkeys(e.get(q, []) + v) if q == k or p not in e.get(k, [])]
    return docs, cards
def name(c): s, _, t = c.partition('/'); return TAX[s]['subs'].get(t, c) if s in TAX else c

def topic_page(c, L, ID):
    s, t = c.split('/'); v = TAX[s]; X = TOP.get(c, {}); up = '../'; title = v['subs'][t]; best = sum(bool(e.get('best')) for e in L)
    head = [NOTE + f'# {title}', '', f"[Home](../README.md) › [{v['title']}](README.md) · {len(L)} links" + (f', {best} marked ⭐ as the best' if best and len(L) > 12 else ''), '']
    b = list(head)
    if X.get('intro'): b += [X['intro'], '']
    P = [(ID[p['id']], p['why']) for p in X.get('picks', []) if p['id'] in ID]
    if P:
        b += ['## Open first', '']
        for k, (e, w) in enumerate(P): o = own(e, up); b.append(f"{k + 1}. **{link(e['title'], e['url'])}**{tag(e)}: {esc(w)}" + (f" ({' · '.join(o)})" if o else ''))
        b.append('')
    rd = [f"- {what}: " + ' · '.join(link(g['title'], up + g['path']) for g in M) for what, M in ((w, [g for g in GUIDES.get(c, []) if g['type'] == k]) for k, w in (('guide', 'Guide'), ('compare', 'Compare open designs'), ('faq', 'Common problems and fixes'))) if M]
    pdfs = list(dict.fromkeys(p for e in sorted(L, key=rank) for p in e.get('_pdf', []) + e.get('_pdf2', []))); pdfs.sort(key=lambda p: not p.startswith(f'translations/{c}/'))
    n, q = Counter(), []
    for p in pdfs:                       # at most two parts of one series, so that a series does not fill the line
        n[NAME[p][:24]] += 1
        if n[NAME[p][:24]] < 3: q.append(p)
    if pdfs: rd.append(f'- Translated to English: ' + ' · '.join(link(short(NAME[p], 90), up + p) for p in q[:8]) + (f' and {len(pdfs) - len(q[:8])} more in the tables below' if len(pdfs) > len(q[:8]) else ''))
    if X.get('terms'): rd.append('- Chinese search terms: ' + ' · '.join(f'{esc(z)} ({esc(x)})' for z, x in X['terms']))
    if rd: b += ['## Read and compare', ''] + rd + ['']
    big = [e for e in L if not e.get('minor')] if len(L) >= 12 else list(L); small = [e for e in L if e not in big]; G = OrderedDict(); left = {e['id']: e for e in big}
    for g in X.get('groups', []):
        M = [left.pop(i) for i in g['ids'] if i in left]
        if M: G[g['name']] = M
    if left:
        if G and len(left) <= 0.12 * len(big) + 3: G['More links'] = sorted(left.values(), key=rank)
        else:
            for n, K in GROUPS:
                M = sorted((e for e in left.values() if e['kind'] in K), key=rank)
                if M: G.setdefault(n, []); G[n] += M
    if len(G) > 1 or small: b += ['Jump to: ' + ' · '.join(f'[{n}](#{anchor(n)}) ({len(M)})' for n, M in G.items()) + (f' · [Small or older items](#small-or-older-items) ({len(small)})' if small else ''), '']
    for n, M in G.items(): b += [f'## {n}', '', table(sorted(M, key=lambda e: (not e.get('best'),)), up), '']
    small.sort(key=rank); tail = f'<details><summary>Show {len(small)} links</summary>\n\n{HEAD}' + '\n'.join(row(e, up) for e in small) + '\n\n</details>'
    if small and len('\n'.join(b).encode()) + len(tail.encode()) > SPLIT:
        b += ['## Small or older items', '', f'[{len(small)} links on their own page]({t}-more.md): small projects, forks, older versions and short posts.', '']
        write(f'{s}/{t}-more.md', '\n'.join([NOTE + f'# {title}: small or older items', '', f"[Home](../README.md) › [{v['title']}](README.md) › [{title}]({t}.md) · {len(small)} links", '', HEAD + '\n'.join(row(e, up) for e in small)]))
    elif small: b += ['## Small or older items', '', tail, '']
    write(f'{c}.md', '\n'.join(b)); return P or [(e, '') for e in sorted(L, key=rank)[:2]]

def team_pages(E):
    """One page per team with five or more links, and a directory of all teams."""
    by = defaultdict(list)
    for e in E:
        if e.get('team'): by[e['team']].append(e)
    page, used = {}, set()
    for t, L in sorted(by.items(), key=lambda x: -len(x[1])):
        if len(L) < 5: continue
        k = slug(t)
        while k in used: k += '-2'
        used.add(k); page[t] = k; X = TEAMS.get(t, {}); b = [NOTE + f'# {esc(t)}', '', f"[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · {len(L)} links" + (f" · {X['region']}" if X.get('region') else ''), '']
        if X.get('about'): b += [X['about'], '']
        S = defaultdict(list)
        for e in L: S[e['cat'].split('/')[0]].append(e)
        for c, v in TAX.items():
            if S.get(c): b += [f"## {v['title']}", '', table(sorted(S[c], key=rank), '../../', 15), '']
        write(f'teams/by-team/{k}.md', '\n'.join(b))
    reg = defaultdict(list)
    for t, L in by.items(): reg[TEAMS.get(t, {}).get('region') or 'Other'].append((t, L))
    first = ['USA', 'Canada']; order = [r for r in first if r in reg] + sorted((r for r in reg if r not in first + ['Other']), key=lambda r: (-sum(len(L) for _, L in reg[r]))) + (['Other'] if 'Other' in reg else [])
    b = [NOTE + '# Team directory', '', '[Home](../README.md) › [Teams](README.md)', '', 'Every team with a link in this library. Teams with five or more links have their own page.', '', 'Jump to: ' + ' · '.join(f'[{r}](#{anchor(r)}) ({len(reg[r])})' for r in order), '']
    for r in order:
        M = sorted(reg[r], key=lambda x: (-len(x[1]), x[0].lower())); H = '| Team | Links | Mostly about |\n|---|---|---|\n'
        rows = [f"| {link(t, 'by-team/' + page[t] + '.md') if t in page else esc(t)} | {len(L)} | {', '.join(TAX[c]['title'] for c, _ in Counter(e['cat'].split('/')[0] for e in L).most_common(3))} |" for t, L in M]
        b += [f'## {r}', '', H + '\n'.join(rows[:60])] + ([f'\n<details><summary>Show {len(rows) - 60} more</summary>\n\n{H}' + '\n'.join(rows[60:]) + '\n\n</details>'] if len(rows) > 60 else []) + ['']
    write('teams/directory.md', '\n'.join(b)); return len(by), len(page)

def note_index(folder, title, text, M, kinds):
    o = [NOTE + f'# {title}', '', '[Home](../../README.md)', '', text, '', '| Section | Pages |', '|---|---|']
    for c, v in TAX.items():
        L = sorted((m for m in M if m['cat'].split('/')[0] == c), key=lambda m: (m['cat'], m['t'].lower()))
        if not L: continue
        o.append(f"| [{v['title']}]({c}.md) | {len(L)} |"); b = [NOTE + f"# {v['title']}: {kinds}", '', f'[Home](../../README.md) › [{title}](README.md)', '']; last = None
        for m in L:
            if m['cat'] != last: last = m['cat']; b += ['', f'## {name(last)}', '']
            b.append(f"- {link(m['t'], m['p'].split('/', 2)[2])}: {esc(m['about'])}")
        write(f'{folder}/{c}.md', '\n'.join(b))
    write(f'{folder}/README.md', '\n'.join(o))

def main():
    E = load(); ID = {}; by = defaultdict(list)
    for e in E:
        for i in [e['id']] + e.get('old_ids', []): ID.setdefault(i, e)
    docs, cards = sources(E)
    for e in E:
        for c in dict.fromkeys([e['cat']] + (e.get('also') or [])): by[c].append(e)
    rows = []
    for c, v in TAX.items():
        tot = len({e['id'] for s in v['subs'] for e in by[f'{c}/{s}']}); rows.append((c, v, tot))
        o = [NOTE + f"# {v['title']}", '', '[Home](../README.md)', '', v['blurb'], '']
        if c == 'teams': o += ['**[Team directory](directory.md)**: all teams by country, with a page for each team that shares a lot.', '']
        if c == 'learning': o += ['Just joined a team? Go to **[the table for your group](../guides/member-training.md#what-to-learn-first-in-each-group)**. It says what to learn in your first month and links English homework.', '']
        G = OrderedDict((g['path'], g) for s in v['subs'] for g in GUIDES.get(f'{c}/{s}', []))
        for k, w in (('guide', 'Guides'), ('compare', 'Compare open designs'), ('faq', 'Common problems and fixes')):
            M = [link(g['title'], '../' + p) for p, g in G.items() if g['type'] == k]
            if M: o += [f'**{w}:** ' + ' · '.join(M), '']
        o += ['| Topic | Links | Open first |', '|---|---|---|']
        for s, t in v['subs'].items():
            if by[f'{c}/{s}']: P = topic_page(f'{c}/{s}', by[f'{c}/{s}'], ID); o.append(f"| [{t}]({s}.md) | {len(by[f'{c}/{s}'])} | {'<br>'.join(link(e['title'], e['url']) for e, _ in P[:3])} |")
        write(f'{c}/README.md', '\n'.join(o))
    nt, np = team_pages(E)
    if docs:
        o = [NOTE + '# Translated documents', '', '[Home](../README.md)', '', 'Full English versions of Chinese documents whose license allows it. Pictures, tables and formulas stay in place. Each folder names the authors, the source and the license.', '']
        for c, v in TAX.items():
            M = sorted((m for m in docs if m['cat'].split('/')[0] == c), key=lambda m: (m['cat'], m['title'].lower()))
            if M: o += [f"## {v['title']}", '', '| Document | Topic | Pages | License | Original |', '|---|---|---|---|---|'] + [f"| {link(m['title'], m['_d'].split('/', 1)[1] + '/' + m['pdf'])} | {link(name(m['cat']), '../' + m['cat'] + '.md')} | {m.get('pages', '')} | {esc(m.get('license', ''))} | {link('Source', m['page'])} |" for m in M] + ['']
        write('translations/README.md', '\n'.join(o))
    K = {k: [m for m in cards if m['k'] == k] for k in ('_card', '_repo', '_tour')}
    if K['_card']: note_index('notes/pdfs', 'English notes on Chinese documents', 'These documents have no open license, so they are not translated in full. Each note gives the key points in our own words, says which pages hold what, and links the original.', K['_card'], 'notes on documents')
    if K['_repo']: note_index('notes/repos', 'English notes on Chinese repositories', 'What each repository does, what it needs, how to build it and where things are, for code whose README is in Chinese.', K['_repo'], 'notes on repositories')
    if K['_tour']: note_index('notes/code-tours', 'Code tours', 'How the best open code works: what runs first, which files to read, what to change for your robot, what to reuse and what to watch out for.', K['_tour'], 'code tours')
    T = defaultdict(OrderedDict)
    for c, X in TOP.items():
        for z, x in X.get('terms', []): T[c.split('/')[0]].setdefault(esc(z), (esc(x), c))
    if T:
        o = [NOTE + '# Chinese terms', '', '[Home](README.md)', '', 'Words Chinese teams use. Copy the Chinese term into Bilibili, the RoboMaster forum, Gitee or GitHub search. What the words mean: [Words you will hear](guides/words.md).', '']; seen = set()
        for c, v in TAX.items():
            M = [(z, x, p) for z, (x, p) in T.get(c, {}).items() if z not in seen]; seen |= {z for z, _, _ in M}
            if M: o += [f"## {v['title']}", '', '| Chinese | English | Topic |', '|---|---|---|'] + [f'| {z} | {x} | {link(name(p), p + ".md")} |' for z, x, p in sorted(M, key=lambda m: m[1].lower())] + ['']
        write('glossary.md', '\n'.join(o))
    f = io.StringIO(); w = csv.writer(f, lineterminator='\n'); w.writerow(['title', 'url', 'section', 'topic', 'kind', 'team', 'season', 'language', 'license', 'description', 'original title', 'access', 'best'])
    for e in sorted(E, key=lambda e: (e['cat'], e['title'].lower())): w.writerow([e['title'], e['url'], TAX[e['cat'].split('/')[0]]['title'], name(e['cat']), e['kind'], e.get('team', ''), e.get('season', ''), e['lang'], e.get('license', ''), e['desc'], e.get('orig', ''), e.get('access', ''), 'yes' if e.get('best') else ''])
    (R / 'data/all-links.csv').write_text('\ufeff' + f.getvalue(), encoding='utf8', newline='\n')
    if (R / 'tools/search.template.html').exists():
        S = [[e['title'], e['url'], e['cat'], KIND.get(e['kind'], e['kind']), e.get('team') or '', str(e.get('season') or ''), 1 if e['lang'] in ('en', 'both') else 0, e['desc'], 1 if e.get('best') else 2 if e.get('minor') else 0, e.get('orig') or '', next((p for k in ('_pdf', '_tour', '_repo', '_card') for p in e.get(k, [])[:1]), '')] for e in sorted(E, key=rank)]
        t = (R / 'tools/search.template.html').read_text(encoding='utf8').replace('__ROWS__', json.dumps(S, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')).replace('__TAX__', json.dumps({c: {'t': v['title'], 's': v['subs']} for c, v in TAX.items()}, ensure_ascii=False)); write('search.html', t)
    uniq = len({norm(e['url']) for e in E}); t = (R / 'tools/README.template.md').read_text(encoding='utf8')
    tab = '| Section | What is inside | Links |\n|---|---|---|\n' + '\n'.join(f"| [{v['title']}]({c}/README.md) | {v['blurb']} | {n:,} |" for c, v, n in rows if n)
    val = {'TABLE': tab, 'TOTAL': f'{uniq:,}', 'PDFS': str(len(docs)), 'CARDS': f"{len(K['_card']):,}", 'REPOS': f"{len(K['_repo']):,}", 'TOURS': str(len(K['_tour'])), 'TEAMS': str(nt)}
    for k, x in val.items(): t = t.replace('{{' + k + '}}', x)
    write('README.md', t)
    for d in list(TAX) + ['notes/pdfs', 'notes/repos', 'notes/code-tours']:   # pages of topics or teams that no longer exist
        for p in (R / d).rglob('*.md') if (R / d).exists() else []:
            q = p.relative_to(R).as_posix()
            if q not in WROTE and p.read_text(encoding='utf8').startswith(NOTE[:40]): p.unlink()
    print('links', uniq, 'entries', len(E), 'translations', len(docs), 'notes', {k: len(v) for k, v in K.items()}, 'teams', nt, 'team pages', np, 'topics with an introduction', sum(bool(x.get('intro')) for x in TOP.values()))
main()
