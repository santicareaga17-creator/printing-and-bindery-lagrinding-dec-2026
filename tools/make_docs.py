#!/usr/bin/env python3
"""Writes docs/links/ and the README.md of every asset folder from the built pages, so they never drift.
Run after build.py:  python3 tools/make_docs.py"""
import collections, csv, html, json, pathlib, re, urllib.parse
from html.parser import HTMLParser
R = pathlib.Path(__file__).resolve().parent.parent
LINKS, SITE = R/'docs/links', R/'site'
LIVE = 'https://la-grinding-printing-bindery.vercel.app'
RAW = 'https://raw.githubusercontent.com/santicareaga17-creator/printing-and-bindery-lagrinding-dec-2026/main/site'  # opens the image file itself
PAGES = {'printing-and-bindery': 'Printing & Bindery', 'folder-and-printing-press-parts': 'Folder Parts - Baumfolder, MBO and Stahl'}
P = json.loads((R/'src/products.json').read_text())
HTML = {s: (SITE/s/'index.html').read_text() for s in PAGES}
CSS = (SITE/'assets/css/printing-bindery.css').read_text()
FILTERS = {'c': 'Categories', 'g': 'Part Family', 'h': 'Compatible Machine', 'o': 'Compatible Machine Models', 'i': 'Industry', 'b': 'Brand', 't': 'Product Type', 'm': 'Material'}
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and')).strip('-')
sq = lambda s: re.sub(r'\s+', ' ', s or '').strip()
md = lambda s: html.escape(str(s), quote=False).replace('|', '\\|')

# ---------------------------------------------------------------- read every link and button of a page
VOID = {'img', 'br', 'input', 'meta', 'link', 'source', 'hr'}
AREAS = [('modal', 'Pop-ups'), ('offcanvas', 'Slide-out main menu'), ('tc-header__mobile-utility', 'Header, phones'), ('tc-header__mobile-actions', 'Header, phones'), ('tc-header__mobile-menu', 'Header, phones'),
         ('tc-header__mobile-searchbar', 'Header, phones'), ('tc-header__mega-menu', 'Header, Services and Shop All menus'), ('tc-header__search-wrap', 'Header search'), ('tc-header', 'Header, desktop'),
         ('tc-hero', 'Hero banner'), ('hd-express', 'Express Delivery bar'), ('hd-oem', 'OEM Compatible strip'), ('hd-ask', 'Banner: Not sure which part fits?'), ('hd-promo', 'Offers carousel'), ('hd-side', 'Left menu'),
         ('hd-p', 'Product card'), ('hd-reviews', 'Reviews'), ('hd-list', 'Product list'), ('hd-knives', 'Paper Knives by maker'), ('hd-crumbs', 'Breadcrumb'), ('hd-tabs', 'Tabs'), ('ftr-bottom', 'Footer'), ('wrapper', 'Footer')]
class Reader(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack, self.items, self.cur, self.head, self.h = [], [], None, '', None
    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        if tag in ('h2', 'h3'): self.h = ''
        if tag in ('a', 'button') or tag == 'input' and a.get('type') == 'submit':
            classes = {c for s in self.stack for c in s[1]}
            area = next((n for c, n in AREAS if c in classes), None)
            it = {'tag': tag, 'text': a.get('value', ''), 'area': area or self.head or 'Top of page', 'pane': next((s[2] for s in self.stack if 'tab-pane' in s[1]), ''), **{k: a.get(k, '') for k in ('href', 'class', 'aria-label', 'target')},
                  **{k: v for k, v in a.items() if k.startswith('data-')}}
            self.items.append(it)
            if tag != 'input': self.cur = it
        if tag == 'img' and self.cur is not None and not sq(self.cur['text']): self.cur['text'] = a.get('alt', '')
        if tag not in VOID: self.stack.append((tag, a.get('class', '').split(), a.get('id', '')))
    def handle_endtag(self, tag):
        if tag in ('h2', 'h3') and self.h is not None: self.head, self.h = sq(self.h) or self.head, None
        if tag in ('a', 'button'): self.cur = None
        if tag in {s[0] for s in self.stack}:
            while self.stack.pop()[0] != tag: pass
    def handle_data(self, d):
        if self.h is not None: self.h += d + ' '
        if self.cur is not None:
            self.cur['text'] += ' ' + d
            if self.stack[-1][0] == 'strong' and any('hd-c' in s[1] for s in self.stack): self.cur['card'] = d
def read(page):
    r = Reader(); r.feed(HTML[page]); return r.items

def action(i):
    """(what it does, where it goes)"""
    h, s = i['href'], i.get('data-set', '')
    if i.get('data-target') == '#requestModal': return 'Opens the Request a Quote pop-up', '#requestModal'
    if i.get('data-target') == '#pickupModal': return 'Opens the Schedule Pickup pop-up', '#pickupModal'
    if s: return f'Filters the product list on this page: {FILTERS[s[0]]} = {s[2:]}', '#products'
    if i.get('data-toggle') == 'pill': return 'Opens the tab', h
    if i.get('data-toggle') == 'dropdown': return 'Opens the submenu', '(on this page)'
    if h == '#products': return 'Scrolls to the product list', h
    if h.startswith('#'): return 'Jumps to a part of this page', h
    if h.startswith('tel:'): return 'Calls', h
    if h: return 'Opens the page' + (' in a new tab' if i['target'] == '_blank' else ''), LIVE + h if h.startswith('/') else h
    c, l = i['class'], (i['aria-label'] + ' ' + i['text']).lower()
    if 'data-dismiss' in i or 'close' in l: return 'Closes the panel', '(on this page)'
    if 'previous' in l or 'next' in l: return 'Moves the carousel', '(on this page)'
    if 'hd-more' in c: return 'Shows 24 more products', '(on this page)'
    if 'hd-side__open' in c: return 'Opens the left menu as a drawer (phones)', '(on this page)'
    if 'search' in l: return 'Searches the shop', 'https://lagrinding.com/?s=...&post_type=product'
    if i['tag'] == 'input': return 'Sends the form (preview: validates only, sends nothing)', '(on this page)'
    return 'Opens or closes the menu', '(on this page)'
def label(i):
    t, aria = sq(i['text']), sq(i['aria-label'])
    if 'card' in i: return sq(i['card']) + ' (card)'
    if not t or t in '×‹›': return aria or t or '(icon)'
    return f'{t} ({aria})' if aria and aria.lower() != t.lower() else t
def short(u):
    """A link that shows a readable address instead of the full one."""
    t = urllib.parse.unquote(u).split('://')[-1].split('#')[0]
    path, _, query = t.partition('?')
    if '/product-category/' in path: path = 'shop: ' + path.strip('/').split('/')[-1]
    search = re.search(r'(?:^|&)s=([^&]+)', query)
    return f'[{md(path.removeprefix("www.").strip("/")) + (f" (search: {md(search[1].replace('+', ' '))})" if search else "")}]({u.replace(" ", "%20").replace("(", "%28").replace(")", "%29")})'
def does(what, to):
    """One plain sentence for the .md tables; the .csv keeps the full address."""
    if to.startswith('tel:'): return f'Calls {to[4:]}'
    if to.startswith('http') and '...' not in to: return f'Opens {short(to)}' + (', new tab' if 'new tab' in what else '')
    return md(what.replace('Filters the product list on this page: ', 'Shows only these products: '))
def fold(title, body): return ['<details>', f'<summary><b>{title}</b></summary>', '', *body, '</details>', '']
def write_csv(name, head, rows):
    with open(LINKS/name, 'w', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
def table(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows]) + '\n'
AUTO = '\n<sub>Written by `tools/make_docs.py`. Do not edit by hand.</sub>\n'

# ---------------------------------------------------------------- 1. buttons   2. header and footer
SHELL = {'Pop-ups', 'Slide-out main menu', 'Footer'} | {n for _, n in AREAS if n.startswith('Header')}
rows, shell = [], []
for page in PAGES:
    seen = set()
    for i in read(page):
        if i['area'] in ('Left menu', 'Product card') or label(i) == 'Skip to content': continue
        what, to = action(i)
        area = i['area']
        if i['pane'] and area != 'OEM Compatible strip': area = 'Tab: ' + {'pills-baum': 'Baumfolder Parts', 'pills-rollers': 'Rollers', 'pills-slitters': 'Slitters', 'pills-stahl': 'Stahl - Folder Parts'}[i['pane']]
        row = (page, area, label(i), what, to, i.get('data-item', ''), i.get('data-prod', '') if i.get('data-item') else '', ' '.join(c for c in i['class'].split() if c.startswith(('hd-', 'tc-'))))
        if row in seen and what != 'Moves the carousel': continue
        if row in seen: continue
        seen.add(row)
        if i['area'] in SHELL:
            if page == 'printing-and-bindery': shell.append(row[1:5])
        else: rows.append(row)
write_csv('buttons.csv', ['page', 'section', 'button', 'what it does', 'goes to', 'quote pop-up: item', 'quote pop-up: product or service', 'css class'], rows)
out = ['# Buttons', AUTO, f'Every button of the [page]({LIVE}/printing-and-bindery/), top to bottom. [Open as spreadsheet](buttons.csv).', '',
       'Elsewhere: [product cards](products.md) · [left menu](left-menu.md) · [header and footer](header-and-footer.md) · [how each button looks](../../site/assets/icons-and-ui/buttons/)', '']
for page, title in PAGES.items():
    groups, body = collections.OrderedDict(), []
    for r in rows:
        if r[0] == page: groups.setdefault(r[1], []).append(r)
    for g, rs in groups.items():
        fill = any(r[5] for r in rs)  # what the quote form already has written when it opens
        body += [f'### {md(g)}', '', table(['Button', 'What it does'] + ['Already written in the form'] * fill, [(f'**{md(r[2])}**', does(r[3], r[4])) + ((md(r[5]),) if fill else ()) for r in rs])]
    out += body if page == 'printing-and-bindery' else fold(f'Inner page: {md(title)}', body)
(LINKS/'buttons.md').write_text('\n'.join(out))
write_csv('header-and-footer.csv', ['section', 'link', 'what it does', 'goes to'], shell)
out = ['# Header, footer and pop-ups', AUTO, 'Same as lagrinding.com. The code is in `src/lagrinding-shell.json`. [Open as spreadsheet](header-and-footer.csv).', '']
for g in dict.fromkeys(r[0] for r in shell): out += [f'## {md(g)}', '', table(['Link', 'What it does'], [(f'**{md(r[1])}**', does(r[2], r[3])) for r in shell if r[0] == g])]
(LINKS/'header-and-footer.md').write_text('\n'.join(out))

# ---------------------------------------------------------------- 3. products
cats = collections.Counter(p['category'] for p in P)
write_csv('products.csv', ['category', 'part family', 'product', 'model number', 'brand', 'shop page', 'image file', 'final image', 'original image', 'representative photo'],
          [(p['category'], p['family'] or '', p['name'], p['sku'], p['brand'], p['url'], 'site' + p['image'], RAW + p['image'], p['image_source'] or '', 'yes' if p['representative_photo'] else '') for c in cats for p in P if p['category'] == c])
out = ['# Products', AUTO, f'All {len(P)} products. [Open as spreadsheet](products.csv).', '',
       '- **Photo, name and Shop Now** open the product in the shop.', '- **Request a Quote** opens the quote form with the product already written.', '',
       '## Categories', '', table(['Category', 'Products', 'Photos'], [(f'[{md(c)}](#{slug(c)})', n, f'[folder](../../site/assets/products/{slug(c)}/)') for c, n in cats.most_common()])]
for c, n in cats.most_common():
    out += [f'<a id="{slug(c)}"></a>', '', f'## {md(c)} ({n})', '']
    for f in dict.fromkeys(p['family'] for p in P if p['category'] == c):
        ps = [p for p in P if p['category'] == c and p['family'] == f]
        if f: out += [f'### {md(f)}', '']
        out += [table(['Product', 'Model#', 'Shop page', 'Photo'], [(md(p['name']), f'`{p["sku"]}`', f'[open]({p["url"]})', f'[final]({RAW}{p["image"]})' + (f' · [original]({p["image_source"]})' if p['image_source'] else '')) for p in ps])]
(LINKS/'products.md').write_text('\n'.join(out))

# ---------------------------------------------------------------- 4. left menu
rows = []
for page in PAGES:
    aside = re.search(r'<aside class="hd-side".*?</aside>', HTML[page], re.S)[0]
    rows.append((page, 'Top link', sq(html.unescape(re.search(r'hd-side__head"><a href="[^"]+">(.*?)</a>', aside)[1])), '', html.unescape(re.search(r'hd-side__head"><a href="([^"]+)', aside)[1]), ''))
    for g, ul in re.findall(r'<summary>(.*?)</summary>(.*?)</details>', aside, re.S):
        for k, v, body in re.findall(r'<input type="checkbox" data-k="(\w)" value="([^"]*)"[^>]*><span>(.*?)</span></label>', ul, re.S):
            href = re.search(r'<a href="([^"]+)', body); u = html.unescape(href[1]) if href else ''
            rows.append((page, g, html.unescape(v), re.search(r'\((\d+)\)', body)[1], LIVE + u if u.startswith('/') else u, f'data-k="{k}"'))
write_csv('left-menu.csv', ['page', 'group', 'option', 'products', 'name goes to', 'filter key'], rows)
out = ['# Left menu', AUTO, 'The menu on the left of the page. On phones it opens from the **Categories & Filters** button. [Open as spreadsheet](left-menu.csv).', '',
       '- **Click a box**: filters the products on the page.', '- **Click a category name**: opens that category (the link in the table).', '- **Click any other name**: same as its box.', '']
for page, title in PAGES.items():
    body = []
    for g in dict.fromkeys(r[1] for r in rows if r[0] == page):
        rs = [r for r in rows if r[0] == page and r[1] == g]
        if g == 'Top link': body += [f'Top of the menu: **{md(rs[0][2])}** opens {short(rs[0][4])}', '']; continue
        linked = any(r[4] for r in rs)
        body += [f'### {md(g)}', '', table(['Option', 'Products'] + ['Name opens'] * linked, [(md(r[2]), r[3]) + ((short(r[4]) if r[4] else 'only filters',) if linked else ()) for r in rs])]
    out += body if page == 'printing-and-bindery' else fold(f'Inner page: {md(title)}', body)
(LINKS/'left-menu.md').write_text('\n'.join(out))

# ---------------------------------------------------------------- README.md of every asset folder
SRC = json.loads((R/'src/asset-sources.json').read_text())
TITLES = {'home-banners': ('Home banners', 'Everything the big banners use, one folder per banner.'), 'home-banners/hero': ('Hero banners', 'Photo at the top of the page.'),
 'home-banners/express-delivery': ('Express Delivery bar', 'The gray "Express Delivery 2-Day" bar under the hero.'), 'home-banners/promo-carousel': ('Offers carousel', 'The four slides: Order in bulk, Order now get it faster, Visit us Burbank, Visit us Phoenix.'),
 'home-banners/help-banners': ('Help banners', '"Not sure which part fits?" and "Have a question?".'), 'logos': ('Logos', 'The two companies: **L.A. Grinding** and **Arizona Grinding**. The white files are for dark backgrounds, so they look empty on a white page: see the [preview on navy](../../../docs/screenshots/logos.png).\n\nMachine makers (Polar, Baumfolder, MBO...) are always written as **text**. Their logos may not be used.'),
 'icons-and-ui': ('Icons, support graphics and buttons', 'Small interface pieces.'), 'icons-and-ui/flaticons': ('Flat icons', 'Header menu icons (one per industry, transparent PNG) and the browser tab icon.'),
 'icons-and-ui/support': ('Support graphics', 'The saw blade on the cards is orange; CSS turns it gray until hover.'), 'products': ('Product photos by category', 'One folder per shop category. `folder-parts/` has one folder per part family.'),
 'products/category-cards': ('Category card photos', 'Photos of the "Bindery & Bookbinding Supplies" and "Shop by Category" cards that are not a single product.'), 'products/folder-parts': ('Folder Parts', 'Baumfolder parts, one folder per part family.'),
 'reused': ('Reused from existing pages', 'Files from lagrinding.com, **unchanged**. Do not edit them. Our styles are in `../css/printing-bindery.css`.'),
 'reused/lagrinding-pages': ('Images reused from lagrinding.com pages', 'Footer, map, gallery and Rollers tab images.')}
by_img = collections.defaultdict(list)
for p in P: by_img[p['image']].append(p)
def where(a):
    u = [t for s, t in PAGES.items() if a in HTML[s]]
    return ', '.join(u) or ('Stylesheet' if a in CSS else 'Not on the pages, kept for dark-on-light use')
A = SITE/'assets'
for d in [x for x in sorted(A.rglob('*')) if x.is_dir()]:
    rel = d.relative_to(A).as_posix()
    if rel.startswith(('css', 'js', 'reused/lagrinding-theme', 'icons-and-ui/buttons')): continue
    fam = next((p for p in P if p['image'].startswith(f'/assets/{rel}/')), None)
    title, text = TITLES.get(rel) or ((fam['family'] if rel.count('/') == 2 and fam['family'] else fam['category']), '')
    out = [f'# {title}', '', text, '']
    subs = [x for x in sorted(d.iterdir()) if x.is_dir()]
    if subs: out += [table(['Folder', 'Files'], [(f'[`{x.name}/`]({x.name}/)', sum(f.is_file() and f.name != 'README.md' for f in x.rglob('*'))) for x in subs])]
    files = [f for f in sorted(d.iterdir()) if f.is_file() and f.name != 'README.md' and not f.name.startswith('.')]
    if files:
        body = []
        for f in files:
            a = '/assets/' + f.relative_to(A).as_posix(); ps = by_img.get(a, []); s = SRC.get(a, {})
            src = s.get('source') or next((p['image_source'] for p in ps if p['image_source']), ''); edit = s.get('edit') or ('background removed' if ps and f.suffix == '.webp' and not src.endswith('.webp') else '')
            use = (', '.join(f'[`{p["sku"]}`]({p["url"]})' for p in ps[:6]) + (f' and {len(ps) - 6} more' if len(ps) > 6 else '')) if ps else where(a)
            assert src, f'no source for {a}: add it to src/asset-sources.json'
            body.append((f'<img src="{urllib.parse.quote(f.name)}" width="80" alt="">', f'`{f.name}`', use, f'[final {f.suffix[1:]}]({RAW}{urllib.parse.quote(a)})' + (f'<br>{edit}' if edit else ''), f'[original]({src})' if src.startswith('http') else src))
        out += [table(['Preview', 'File', 'Products that use it' if fam and rel != 'products/category-cards' else 'Used on', 'Final image', 'Original'], body)]
    (d/'README.md').write_text('\n'.join(out))
used = {a for a in re.findall(r'/assets/[^\s"\'()?,&]+\.\w+', ''.join(HTML.values()) + CSS)}
missing = [a for a in used if not (SITE/a[1:]).is_file()]
assert not missing, missing
print(f'{len(P)} products, {len(used)} asset files used, none missing')
