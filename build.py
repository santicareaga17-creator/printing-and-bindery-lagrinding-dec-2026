#!/usr/bin/env python3
"""Builds the two pages in site/ from src/. Standard library only:  python3 build.py

src/products.json          the 496 Printing & Bindery products of the lagrinding.com shop
src/shop-categories.json   shop category name -> its page in the shop
src/lagrinding-shell.json  header, footer, pop-up forms and closing sections: live lagrinding.com markup, as is
site/assets/               every image, stylesheet and script the pages load
Edit this file or src/, never site/*/index.html: the next build overwrites them."""
import hashlib, json, re, html, pathlib, itertools, collections
R = pathlib.Path(__file__).parent
LAG = 'https://lagrinding.com'
A = '/assets/'
THEME = A + 'reused/lagrinding-theme/assets/dist/'       # WordPress theme files, same folder layout as the live site
CAT = LAG + '/product-category/la-grinding-catalog/'
LOCAL = ('/printing-and-bindery/', '/folder-and-printing-press-parts/')
e = html.escape
L = json.loads((R/'src/lagrinding-shell.json').read_text())
P = json.loads((R/'src/products.json').read_text())

def live(s):
    """Point live markup at lagrinding.com, except for the pages rebuilt here."""
    s = re.sub(r'<noscript>.*?</noscript>', '', s, flags=re.S)
    s = re.sub(r'(href|src|action)="(/[^"]*)"', lambda m: m[0] if m[2] in LOCAL or m[2].startswith(A) else f'{m[1]}="{LAG}{m[2]}"', s)
    for p in LOCAL: s = s.replace(f'"{LAG}{p}"', f'"{p}"')
    return re.sub(r'action="[^"]*#wpcf7[^"]*"', 'action="#"', s)

QUOTE = 'href="#requestModal" data-toggle="modal" data-target="#requestModal"'
PICKUP = 'href="#pickupModal" data-toggle="modal" data-target="#pickupModal"'
def quote(label, item, cls='hd-btn', part='', prod='Other Products or Services'):
    return f'<a class="{cls}" {QUOTE} role="button" data-item="{e(item)}" data-part="{e(part)}" data-prod="{e(prod)}">{label}</a>'

# ---------------------------------------------------------------- products
def featured(ps):
    """Rotate through categories so the first rows show the range."""
    g = collections.OrderedDict()
    for p in ps: g.setdefault(p['category'], []).append(p)
    return [p for row in itertools.zip_longest(*g.values()) for p in row if p]

def card(p):
    name = re.sub(rf'^{re.escape(p["brand"])}\s+', '', p['name'], flags=re.I) if p['brand'] else p['name']
    prod = p['category'] if p['category'] in ('Paper Knives', 'Cutting Sticks') else 'Other Products or Services'
    fits = ', '.join(p['models'][:4]) + (' + more' if len(p['models']) > 4 else '')
    return f'''<article class="hd-p" data-c="{e('|'.join(dict.fromkeys([p['category']] + p['shop_categories'])))}" data-b="{e(p['brand'])}" data-t="{e('|'.join(p['type']))}" data-m="{e('|'.join(p['material']))}" data-o="{e('|'.join(p['models']))}" data-h="{e('|'.join(p['machine']))}" data-i="{e('|'.join(p['industry']))}" data-g="{e(p['family'] or '')}" data-n="{e(p['name'].lower())}">
<span class="hd-p__badge">{e(p['category'])}</span>
<a class="hd-p__img" href="{e(p['url'])}" tabindex="-1" aria-hidden="true"><img src="{e(p['image'])}" alt="" loading="lazy" decoding="async"></a>
{'<small class="hd-p__rep">Representative photo</small>' if p['representative_photo'] else ''}<h3><a href="{e(p['url'])}">{f"<b>{e(p['brand'])}</b> " if p['brand'] else ''}{e(name)}</a></h3>
<p class="hd-p__sku">Model# {e(p['sku'])}</p>
<p class="hd-p__fit">{'<b>Fits:</b> ' + e(fits) if fits else ''}</p>
<a class="hd-btn hd-btn--shop" href="{e(p['url'])}" aria-label="Shop now: {e(p['name'])}">Shop Now</a>
{quote('Request a Quote', p['name'], 'hd-btn', p['sku'], prod)}
</article>'''

SHOP = json.loads((R/'src/shop-categories.json').read_text())       # category -> its page in the live shop
SHOP |= {'Folder Parts': LOCAL[1], 'Aerosol Sprays & Supplies': CAT + 'aerosol-sprays/', 'Cutting Sticks': LAG + '/?s=cutting+sticks&post_type=product'}
GROUPS = {'Categories': ('c', lambda p: {p['category'], *p['shop_categories']}), 'Part Family': ('g', lambda p: [p['family']]), 'Compatible Machine': ('h', lambda p: p['machine']),
          'Compatible Machine Models': ('o', lambda p: p['models']), 'Industry': ('i', lambda p: p['industry']), 'Brand': ('b', lambda p: [p['brand']]),
          'Product Type': ('t', lambda p: p['type']), 'Material': ('m', lambda p: p['material'])}
def side(ps, head, href, groups, shut):
    """Left rail, same look and order as the shop filter. The box filters this page; a category name opens it in the shop."""
    out = ''
    for g in groups:
        k, vals = GROUPS[g]
        c = collections.Counter(v for p in ps for v in set(vals(p)) if v)
        name = lambda v: f'<a href="{e(SHOP[v])}">{e(v)}</a>' if k == 'c' else e(v)
        key = lambda v: [int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)', v)]
        li = ''.join(f'<li><label><input type="checkbox" data-k="{k}" value="{e(v)}"{f' aria-label="Filter by {e(v)}"' if k == 'c' else ''}><span>{name(v)} <i>({c[v]})</i></span></label></li>' for v in sorted(c, key=key))
        out += f'<details{'' if g in shut else ' open'}><summary>{g}</summary><ul{' class="is-long"' if len(c) > 40 else ''}>{li}</ul></details>'
    return f'''<button class="hd-side__open" type="button" aria-controls="side" aria-expanded="false"><i class="fas fa-sliders-h" aria-hidden="true"></i> Categories &amp; Filters</button>
<aside class="hd-side" id="side" aria-label="Categories and filters"><button class="hd-side__close" type="button" aria-label="Close filters">×</button>
<p class="hd-side__head"><a href="{e(href)}">All {head}</a></p>{out}</aside>'''

def listing(ps, title):
    ps = featured(ps)
    return f'''<section class="hd-list" id="products" aria-labelledby="products-title">
<h2 id="products-title" class="hd-h">{title}</h2>
<div class="hd-bar"><p class="hd-count" role="status"><b>{len(ps)}</b> results</p>
<label class="hd-sort">Sort by <select><option value="">Featured</option><option value="az">Name A–Z</option><option value="za">Name Z–A</option></select></label></div>
<div class="hd-chips"></div>
<div class="hd-grid">{''.join(map(card, ps))}</div>
<p class="hd-none" hidden>No products match these filters. {quote('Request a Quote', 'Printing & Bindery', 'hd-link')} and we will find the part for you.</p>
<button class="hd-more" type="button" hidden>Show more products</button>
</section>'''

# the 28 part families of the original Baumfolder tab, in its order; a product's family is set in products.json
FAM = [
    'Blade Holders', 'Caliper Parts', 'Casters', 'Cross Carrier Bearings & Pins', 'Cross Carrier Gears', 'Deflectors', 'Drive Gears',
    'Eccentrics', 'Feeder Drive Parts', 'Feeder Suction Plates', 'Folder Drive Parts', 'Friction Feeder Parts', 'Hardware',
    'Marbles & Marble Bushings', 'Perf, Score & Tire Collars', 'Perma Lube Cartridge', 'Pile Feeder Drive', 'Pile Feeder Guides', 'Pulleys',
    'Pump Filters & Jars', 'Register Tapes', 'Register Tapes Parts', 'Replacement Oil Reservoir', 'Roller Gears', 'Rubber Tires', 'Sprockets',
    'Strippers & Guide Shoes', 'Timing & Drive Belts']
BAUM = [p for p in P if p['brand'] == 'Baumfolder']
assert all(p['family'] in FAM for p in BAUM), [p['sku'] for p in BAUM if p['family'] not in FAM]

def photo(test, prefer=''):
    """Image of the first product that passes the test, or of the one whose file name contains `prefer`."""
    ps = [p for p in P if test(p) and not p['representative_photo']]
    return next((p['image'] for p in ps if prefer and prefer in p['image']), ps[0]['image'] if ps else None)

# ---------------------------------------------------------------- shared blocks
def hero(title, bg, lead, desc, primary):
    return f'''<section class="tc-hero hd-hero" aria-labelledby="tc-hero-title"><div class="tc-hero__stage">
<img class="tc-hero__background" src="{bg}" alt="" fetchpriority="high" decoding="async"><div class="tc-hero__overlay" aria-hidden="true"></div>
<div class="tc-hero__container"><div class="tc-hero__content">
<div class="tc-hero__actions" aria-label="Customer actions">
<a class="tc-hero__action" {QUOTE}><span>Request</span><strong>Quote</strong></a>
<a class="tc-hero__action" {PICKUP}><span>Schedule</span><strong>Pickup</strong></a>
<a class="tc-hero__action" href="https://pci.jotform.com/form/261734971116661" target="_blank" rel="noopener noreferrer"><span>Have a card on file?</span><strong>Pay My Bill</strong></a>
<a class="tc-hero__action tc-hero__action--credit" href="https://form.jotform.com/240656874741465" target="_blank" rel="noopener noreferrer"><strong>Credit Application</strong></a></div>
<h1 class="tc-hero__title" id="tc-hero-title">{title}</h1><p class="tc-hero__lead">{lead}</p><p class="tc-hero__description">{desc}</p>
<div class="tc-hero__buttons"><a class="tc-hero__button tc-hero__button--primary" href="#products">{primary}</a><a class="tc-hero__button tc-hero__button--secondary" href="{LAG}/contact/">Contact Us</a></div>
</div></div></div></section>'''

EXPRESS = f'''<section class="hd-express" aria-label="Express delivery"><img src="/assets/home-banners/express-delivery/smart-drum.webp" alt="L.A. Grinding Smart Drum" width="110" height="180">
<div class="hd-express__text"><p class="hd-express__big"><span>Express Delivery</span><svg viewBox="0 0 24 40" aria-hidden="true"><path d="M16 0 1 23h9L7 40 23 15h-9z"/></svg><b>2-Day</b></p>
<p class="hd-express__where">In California, Nevada, and Arizona</p><p class="hd-express__fine">Subject to availability. <a href="{LAG}/terms-and-conditions/">Terms &amp; restrictions apply.</a></p></div>
<a class="hd-express__btn" href="#products">Shop Now</a></section>'''

def frame(img, alt=''):
    return f'<span class="hd-frame"><img src="{e(img)}" alt="{e(alt)}" loading="lazy" decoding="async"></span>'
def pager(cls, cards, label): return f'<div class="hd-car" data-car><div class="hd-row {cls}" tabindex="0" role="group" aria-label="{label}">{cards}</div><div class="hd-pager"><button type="button" aria-label="Previous">‹</button><span></span><button type="button" aria-label="Next">›</button></div></div>'

def oem(cells, title='<b>OEM</b> Compatible'):
    """Machine makers as bold text only: brand logos may not be used."""
    return f'<div class="hd-oem"><p>{title}</p>{"".join(cells)}</div>'
def off(pct, qty): return f'<li><b>{pct}% <br>OFF</b><span>When you buy <strong>{qty}</strong> or more</span></li>'
BOLTS = [p for k in ('b56', 'b60', 'b44', 'b62', 'b701', 'b43', 'b67', 'b705') for p in P if pathlib.Path(p['image']).stem == k and not p['representative_photo']]
assert len(BOLTS) == 8
def visit(img, bg, who, street, city, tel, phone=''):
    return f'''<article class="hd-deal hd-deal--visit" style="background:{bg}"><div class="hd-deal__text"><img src="/assets/icons-and-ui/support/flag-us.png" alt="" width="480" height="328"><h2>Visit us!</h2>
<p><b>{who}</b><br>{street}<br>{city}<br><a href="tel:+1{tel.replace('-', '')}">{tel}</a></p><a class="hd-cta" href="{LAG}/hours-and-directions/" aria-label="{who}: hours and directions">Hours &amp; Directions</a></div>
<picture>{phone and f'<source media="(max-width:500px)" srcset="{A}home-banners/promo-carousel/{phone}">'}<img class="hd-deal__photo" src="{A}home-banners/promo-carousel/{img}" alt="{who} building" loading="lazy"></picture></article>'''
PROMO = f'''<section class="hd-promo" aria-label="Delivery and bulk orders">{pager('hd-row--1', f'''<article class="hd-deal hd-deal--bulk"><div class="hd-deal__text"><img src="/assets/logos/la-grinding-and-arizona-grinding-white.webp" alt="L.A. Grinding and Arizona Grinding"><h2>Order in bulk.</h2><p>High-quality replacement parts for print shops, binderies &amp; finishing departments.</p><a class="hd-cta" href="#products">Shop All Parts</a></div>
<div class="hd-deal__bulk"><div class="hd-deal__bolts">{''.join(f'<img src="{A}home-banners/promo-carousel/bulk-orders-bolt-{pathlib.Path(p["image"]).stem}.webp" alt="{e(p["name"])}" loading="lazy">' for p in BOLTS)}</div>
<h3>Bulk Discounts Available</h3><ul>{off(5, 50)}{off(10, 100)}</ul></div></article>
<article class="hd-deal"><div class="hd-deal__text"><h2>Order now, get it faster</h2>
<p>Get 2-day express delivery on select printing and bindery parts in California, Nevada, and Arizona. Subject to availability. <a href="{LAG}/terms-and-conditions/">Terms &amp; restrictions apply.</a></p><a class="hd-cta" href="#products">Shop Now</a></div>
<img class="hd-deal__photo" src="/assets/home-banners/promo-carousel/express-delivery-paper-knives.webp" alt="Paper knives sharpened by L.A. Grinding"></article>{visit('visit-us-burbank-desktop.webp', '#02264a', 'L.A. Grinding', '305 N. Victory Blvd.', 'Burbank, CA 91502', '818-846-9134', 'visit-us-burbank-mobile.webp')}{visit('visit-us-phoenix-desktop.webp', '#01214d', 'Arizona Grinding', '319 W. Lone Cactus, Unit #D', 'Phoenix, AZ 85027', '623-780-9134', 'visit-us-phoenix-mobile.webp')}''', 'Offers')}
<div class="hd-ask"><div><h2>Not sure which part fits?</h2><p>Send us the part number or a photo and our product specialists will quote it.</p></div><a {QUOTE} data-item="Help finding a part">Request a Quote</a><img src="/assets/home-banners/help-banners/not-sure-which-part-fits.webp" alt="" loading="lazy"></div></section>'''

# Real Google reviews that mention printing, bindery or paper knives: 3 of the 34 on both profiles (read Dec 29, 2026; Arizona has none).
# shortcut: excerpts and dates are typed in, use the Trustindex widget filtered by keyword when this moves to lagrinding.com
GOOGLE = 'https://www.google.com/search?q=LA+Grinding+Co+California#lrd=0x80c2955ec7d6b935:0xba9ab8d6cb3a3330,1'
REVIEWS = [('Chris Barton', '7 years ago', 'As the owner of a commercial printing company, our paper cutter blades have to be sharp! …'),
           ('Josh F', '10 years ago', 'I contacted this company to make a paper guillotine cutter blade … LA Grinding (Bob) got right on it …'),
           ('Cesar Ortiz', 'a year ago', '… very informative in providing guidance towards the different gauges and types composites of stainless steel stitch wire they sell. …')]
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 1.8 3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.9l-6.4 3.5L7 14.3l-5.3-5 7.2-.9z"/></svg>'
def review(who, when, text):
    return f'''<article class="hd-rev"><img src="/assets/icons-and-ui/support/google-g.svg" alt="Google" width="20" height="20" loading="lazy"><b>{e(who)}</b><small>{when}</small>
<span class="hd-rev__stars" role="img" aria-label="5 out of 5 stars">{STAR * 5}</span><p>{e(text)}</p><a href="{GOOGLE}" target="_blank" rel="noopener noreferrer" aria-label="Read the full review by {e(who)} on Google">Read more</a></article>'''
def reviews():
    return f'''<section class="hd-panel hd-reviews"><h2 class="hd-h">Reviews from customers</h2><p>See what print shops and binderies are saying about L.A. Grinding.</p>{pager('hd-row--3', ''.join(review(*x) for x in REVIEWS), 'Customer reviews')}
<a class="hd-reviews__cta" href="{GOOGLE}" target="_blank" rel="noopener noreferrer">Leave a Google Review <span aria-hidden="true">→</span></a></section>'''

# changes with the files, so phones never keep an old design
VER = hashlib.md5(b''.join((R/'site/assets'/f).read_bytes() for f in ('css/printing-bindery.css', 'js/printing-bindery.js'))).hexdigest()[:8]

def page(slug, title, desc, body):
    font = 'https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,500;0,600;0,700;0,800;0,900;1,700;1,800&family=Barlow:wght@400;500;600;700;900&display=swap'
    vol = L['volume'].replace('href="#"', 'href="@"')
    for h in (QUOTE, f'href="{CAT}printing-bindery/"', 'href="https://form.jotform.com/240656874741465" target="_blank" rel="noopener noreferrer"'): vol = vol.replace('href="@"', h, 1)
    out = f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="icon" href="{A}icons-and-ui/flaticons/favicon-100x100.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{font}"><link rel="stylesheet" href="{THEME}css/child-theme.css"><link rel="stylesheet" href="{THEME}css/tree-care-landing.css"><link rel="stylesheet" href="{THEME}css/fontawesome.css"><link rel="stylesheet" href="{A}css/printing-bindery.css?v={VER}"></head>
<body class="wp-custom-logo tree-care-landing-body theme-understrap">{L['gear']}
{live(L['top'])}
<main id="content" tabindex="-1">{body}{live(vol)}{live(L['contact'])}{live(L['locations'])}{live(L['gallery'])}</div></div></div></div></main>
{live(L['bottom'])}
<script>window.wordpress_public_path="{A}reused/lagrinding-theme"</script>
<script src="{THEME}js/jquery.min.js"></script><script src="{THEME}js/child-theme.js"></script><script src="{THEME}js/lag-site-header.js"></script><script src="{A}js/printing-bindery.js?v={VER}"></script>
</body></html>'''
    d = R/'site'/slug; d.mkdir(parents=True, exist_ok=True); (d/'index.html').write_text(out)
    print(slug, len(out)//1024, 'KB')

# ---------------------------------------------------------------- page 1: Printing & Bindery
STRIP = ['Polar', 'Baumfolder', 'Wohlenberg', 'Challenge', 'Seybold', 'Lawson', 'Triumph', 'Prism']
assert all(any(p['brand'] == b for p in P) for b in STRIP)
strip = oem([f'<a href="#products" data-set="b:{b}">{b}</a>' for b in STRIP])
n = lambda t: sum(map(t, P))
brands = ''.join(f'<a class="hd-c" href="#products" data-set="b:{b}">{frame(photo(lambda p: p["brand"] == b, pre))}<strong>{b}</strong><small>{n(lambda p: p["brand"] == b)} products</small></a>'
    for b, pre in [('Polar', 'bb102'), ('Baumfolder', '6413'), ('Sprayway', 'as0911'), ('Challenge', ''), ('Lawson', 'k10')])

ORIG = [  # the seven categories of the original page, same names, same order
 ('Bindery Supplies & Accessories', LAG+'/bindery-supplies-accessories/', '/assets/products/category-cards/bindery-supplies.webp', 'Paper drill bits, drill accessories and shop supplies'),
 ('Folder Parts -Baumfolder, MBO and Stahl', LOCAL[1], photo(lambda p: p['brand'] == 'Baumfolder', 'la-grinding-drive-gears'), 'Baumfolder parts, rollers, slitters and Stahl folder parts'),
 ('Stitcher Heads & Parts', LAG+'/stitcher-heads-parts/', '/assets/products/category-cards/stitcher-heads.webp', 'DeLuxe, Bostitch and Hohner manuals and parts'),
 ('Stitching Wire', LAG+'/stitching-wire/', '/assets/products/category-cards/stitching-wire.webp', '5 lb spools all the way up to 1,000 lb spools'),
 ('Paper Knife Cutters & Accessories', LAG+'/paper-knife-cutters-accessories/', '/assets/products/paper-knives/paper-knives.webp', 'Paper knives, aerosol sprays, cutting sticks and jogger blocks'),
 ('Paper Cutter Parts', LAG+'/paper-knife-cutters-accessories/', photo(lambda p: 'Polar Cutter Parts' in p['shop_categories'], 'bb102'), 'Replacement parts for paper cutters'),
 ('Stitching Wire DeSpooling', LAG+'/stitching-wire-despooling/', '/assets/products/category-cards/stitching-wire-despooling.webp', 'Smart Drum Wire System')]
# only the pages that really hold technical data: manuals (PDF), wire tables, drill bit size tables, knife steels, drum system specs
TECH = {'Stitcher Heads & Parts': '#pills-tab', 'Stitching Wire': '#:~:text=Stitching%20Wire%20Data%20Table', 'Bindery Supplies & Accessories': '#pills-tab',
        'Paper Knife Cutters & Accessories': '#:~:text=Standard%20Inlay%20Paper%20Knives', 'Stitching Wire DeSpooling': '#:~:text=Smart%20Drum%20Wire%20System%20Highlights'}
# where the card itself goes: the shop, or the quote popup when the shop does not sell it. Never the data page.
GO = {'Bindery Supplies & Accessories': CAT + 'bindery-supplies-accessories/', 'Folder Parts -Baumfolder, MBO and Stahl': LOCAL[1],
      'Paper Knife Cutters & Accessories': CAT + 'paper-knife-cutters-accessories/', 'Paper Cutter Parts': SHOP['Miscellaneous Cutter Parts']}
# this photo is CC BY 4.0, so its author must stay named somewhere: here it is the tooltip
CREDIT = {'Stitcher Heads & Parts': 'Photo: Museums Victoria (collections.museumsvictoria.com.au/items/715245), CC BY 4.0, cropped'}
def main(t, body, prod): return f'<a href="{e(GO[t])}">{body}</a>' if t in GO else quote(body, t, 'hd-c__go', prod=prod)
def tech(t, u): return f'<a class="hd-tech" href="{u}{TECH[t]}" aria-label="{e(t)} technical data">Technical Data</a>' if t in TECH else ''
def ocard(t, u, i, d):
    prod = 'Stitching Wire' if 'Wire' in t else 'Other Products or Services'
    pic = frame(i).replace('<img ', f'<img title="{e(CREDIT[t])}" ') if t in CREDIT else frame(i)
    return f'<article class="hd-c hd-c--q">{main(t, f"{pic}<strong>{e(t)}</strong><small>{e(d)}</small>", prod)}{tech(t, u)}{quote("Request a Quote", t, prod=prod)}</article>'
orig = ''.join(ocard(*x) for x in ORIG)

kc = collections.Counter(p['category'] for p in P)
def kimg(k): return {'Paper Knives': '/assets/products/paper-knives/paper-knives.webp', 'Cutting Sticks': '/assets/products/category-cards/cutting-sticks.webp'}.get(k) or photo(lambda p: p['category'] == k)
kinds = ''.join(f'<a class="hd-c hd-c--s" href="#products" data-set="c:{e(k)}">{frame(kimg(k))}<strong>{e(k)}</strong><small>{c} products</small></a>' for k, c in kc.most_common())

MAKERS = 'Baumfolder|Challenge|Como|Dexter|Franklin Spaulding|Ideal|Kolbus|Prism|Reliance|Schneider|Sheridan|Triumph|P. Bourg|Chandler & Price|Consolidated International|EBA|Heidelberg|Imperial|Krause|Pro Cut|Rosback|Senator|Stahl|Wohlenberg|Brackett|Chicago Machinery|Craftsman|Embassy|Horizon|Itoh|Lawson|Regent|Schimanek|Seybold|Standard Multicut|Polar'.split('|')
assert len(MAKERS) == 36
# Only makers with products in the live shop get a link (the shop answers 404 for a brand it lacks); the rest open the quote form.
IN_SHOP = {'Polar': CAT + 'paper-knives/?swoof=1&pa_main-brand=polar', 'Baumfolder': LAG + '/shop/?swoof=1&pa_main-brand=baumfolder'}
IN_SHOP |= {m: f'{LAG}/?s={q}&post_type=product' for m, q in {'Challenge': 'challenge', 'Ideal': 'ideal', 'Prism': 'prism', 'Schneider': 'schneider', 'Triumph': 'triumph', 'Chandler & Price': 'chandler', 'Wohlenberg': 'wohlenberg', 'Itoh': 'itoh', 'Lawson': 'lawson', 'Seybold': 'seybold'}.items()}
IN_SHOP['Pro Cut'] = next(p['url'] for p in P if p['name'].startswith('Pro Cut 320 Knife Bolt'))
def maker(m):
    if m in IN_SHOP: return f'<li><a href="{e(IN_SHOP[m])}">{e(m)}<small>{"Shop Knives" if m == "Polar" else "Shop Parts"}</small></a></li>'
    return f'<li><a {QUOTE} data-item="{e(m)} Paper Knife" data-prod="Paper Knives">{e(m)}<small>Get a Quote</small></a></li>'
knives = f'''<section class="hd-knives" aria-labelledby="knives"><div class="hd-knives__in"><div><h2 class="tc-technical__title" id="knives">Paper Knives</h2>
<p>Our product specialist can supply you with the proper knife for specific cutting requirements and cutting conditions.</p>
<div class="tc-technical__links"><a class="tc-technical__link" {QUOTE} data-item="Paper Knives" data-prod="Paper Knives">Get A Quote <span class="tc-technical__link-arrow" aria-hidden="true">›</span></a>
<a class="tc-technical__link" href="{CAT}paper-knives/">See Paper Knives Catalog <span class="tc-technical__link-arrow" aria-hidden="true">›</span></a></div></div>
<ul>{''.join(map(maker, MAKERS))}</ul></div></section>'''

page('printing-and-bindery', 'Printing &amp; Bindery | L.A. Grinding', 'Bindery and bookbinding supplies, paper knives, folder parts, stitching wire and paper cutter parts from L.A. Grinding.',
 hero('Printing &amp; Bindery', '/assets/home-banners/hero/printing-and-bindery.jpg', 'L.A. Grinding is your one-stop source for all of your bindery and bookbinding supplies.',
  'Not only do we supply our customers with the most technologically advanced paper knives, paper drill bits, and slitter wheels, but we also sharpen all of these items to perfection.', 'Shop Now')
 + f'''<div class="hd-page"><div class="hd-wrap">{EXPRESS}{strip}<h2 class="hd-title">Shop Printing &amp; Bindery</h2><div class="hd-cols">{side(P, 'Bindery Supplies &amp; Accessories', CAT + 'bindery-supplies-accessories/?swoof=1&really_curr_tax=817-product_cat', ['Categories', 'Compatible Machine', 'Compatible Machine Models', 'Industry', 'Brand', 'Product Type', 'Material'], ['Compatible Machine Models', 'Product Type', 'Material'])}<div class="hd-main">{PROMO}<div class="hd-panel">
<h2 class="hd-h">Shop Parts by Brand</h2><div class="hd-row hd-row--5">{brands}</div>
<h2 class="hd-h">Bindery &amp; Bookbinding Supplies</h2>{pager('hd-row--4', orig, 'Bindery and bookbinding supplies')}
<h2 class="hd-h">Shop by Category</h2>{pager('hd-row--6', kinds, 'Shop by category')}</div>
{reviews()}
{listing(P, 'All Printing &amp; Bindery Products')}{knives}''')

# ---------------------------------------------------------------- page 2: Folder & printing press parts
fc = collections.Counter(p['family'] for p in BAUM)
def fam(f):
    i = photo(lambda p: p['family'] == f, '-600x600' if f == 'Rubber Tires' else 'baum-folder')  # the tires plate is a full-frame pile, nothing to cut out
    if not fc[f]: return f'<article class="hd-c hd-c--s hd-c--none"><strong>{e(f)}</strong><small>Not in the online shop. Ask us for it.</small>{quote("Request a Quote", "Baumfolder " + f)}</article>'
    return f'<a class="hd-c hd-c--s" href="#products" data-set="g:{e(f)}">{frame(i)}<strong>{e(f)}</strong><small>{fc[f]} product{"s" * (fc[f] > 1)}</small></a>'
def links(*xs): return '<div class="hd-links">' + ''.join(xs) + '</div>'
def ln(label, attrs): return f'<a class="tc-technical__link" {attrs}>{label} <span class="tc-technical__link-arrow" aria-hidden="true">›</span></a>'
makers = lambda *xs, **k: oem([f'<span>{x}</span>' for x in xs], **k)
ROLL = ['M.B.O.', 'Baumfolder', 'Heidelberg GTO 52Water Form Roller', 'GOSS c-500 Nip Roller', 'HARRIS M-110 Custom Made Pulley Wheel', 'HARRIS Pull Wheel', 'Heidelberg Harris Sunday 2000', 'Flexo', 'Rollem Trolley Wheel']
TABS = [('baum', 'Baumfolder Parts', f'''<div class="hd-row hd-row--6 hd-row--wrap">{''.join(map(fam, FAM))}</div>{makers('Baumfolder')}
{links(ln('Request a Quote', QUOTE + ' data-item="Baumfolder Parts"'), ln('See Baumfold Parts Catalog', 'href="#products"'))}'''),
 ('rollers', 'Rollers', f'''<div class="hd-split"><img src="/assets/reused/lagrinding-pages/printing-press-rollers.jpg" alt="Restored printing press roller"><div><p>It is important for printing press rollers to be properly maintained so that production quality is not impaired. L.A. Grinding specializes in recovering your old rollers for printing, mechanical, and other applications. Our specialized machinery will restore old rollers into new condition. L.A. Grinding’s expertise and capabilities allow for quick turnaround times, as well as the ability to meet each client’s unique needs.</p>
<p>Below are some printing press rollers that L.A. Grinding has previously restored:</p></div></div>
<div class="hd-row hd-row--5 hd-row--wrap">{''.join(f'<article class="hd-c hd-c--none"><strong>{r}</strong><small>Roller recovering</small>{quote("Request a Quote", r + " roller")}</article>' for r in ROLL)}</div>
{makers('Baumfolder', 'Harris', 'Heidelberg', title='<b>Rollers</b> We Restore')}{links(ln('Request a Quote', QUOTE + ' data-item="Rollers"'))}'''),
 ('slitters', 'Slitters', f'''<div class="hd-video"><iframe data-src="https://www.youtube.com/embed/9v1dOZHTrSY" title="Slitters video" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
{makers('MBO', 'H+H', 'Baumfolder', 'G&amp;K-Vijuk')}
{links(ln('Get a Quote', QUOTE + ' data-item="Slitters" data-prod="Slitters"'), ln('Custom Solutions', QUOTE + ' data-item="Custom slitter solution" data-prod="Slitters"'))}'''),
 ('stahl', 'Stahl – Folder Parts', f'''<p>Stahlfolder folding machines allow to fold signatures for book production, commercial prints for marketing purposes and special solutions for customized mailings highly-effectively. A proper selection of parts can significantly improve production, quality and extend the life of your machines.</p>{makers('Stahl', 'Heidelberg')}
{links(ln('Schedule Stahl Folder Service', QUOTE + ' data-item="Stahl folder service"'), ln('See Stahl Folder Catalog', QUOTE + ' data-item="Stahl folder parts catalog"'))}''')]
tabs = '<ul class="nav hd-tabs" role="tablist">' + ''.join(f'<li class="nav-item"><a class="nav-link{" active" * (i == 0)}" id="pills-{k}-tab" data-toggle="pill" href="#pills-{k}" role="tab" aria-controls="pills-{k}" aria-selected="{str(i == 0).lower()}">{t}</a></li>' for i, (k, t, _) in enumerate(TABS)) + '</ul>'
panes = '<div class="tab-content">' + ''.join(f'<div class="tab-pane fade{" show active" * (i == 0)}" id="pills-{k}" role="tabpanel" aria-labelledby="pills-{k}-tab"><h2 class="hd-h hd-h--bar">{t}</h2>{b}</div>' for i, (k, t, b) in enumerate(TABS)) + '</div>'

page('folder-and-printing-press-parts', 'Folder Parts -Baumfolder, MBO and Stahl | L.A. Grinding', 'Baumfolder replacement parts, printing press roller recovering, slitters and Stahl folder parts from L.A. Grinding.',
 hero('Folder Parts<small>Baumfolder, MBO and Stahl</small>', '/assets/home-banners/hero/folder-parts.jpg', 'Baumfolder parts, rollers, slitters and Stahl folder parts.', 'Find your part by family, SKU or part number, or request a quote and our product specialists will help you.', 'Shop Folder Parts')
 + f'''<div class="hd-page"><div class="hd-wrap">{EXPRESS}<nav class="hd-crumbs" aria-label="Breadcrumb"><a href="{LAG}/">Home</a> / <a href="{LOCAL[0]}">Printing &amp; Bindery</a> / <span aria-current="page">Folder Parts</span></nav>
<div class="hd-cols">{side(BAUM, 'Folder Parts -Baumfolder, MBO and Stahl', LAG + LOCAL[1], ['Part Family', 'Product Type', 'Material'], ['Product Type'])}<div class="hd-main">{tabs}<div class="hd-panel">{panes}</div>{listing(BAUM, 'All Baumfolder Parts')}''')
