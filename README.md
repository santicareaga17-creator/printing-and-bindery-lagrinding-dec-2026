# Printing & Bindery page

One page for **L.A. Grinding + Arizona Grinding**. It replaces [lagrinding.com/printing-and-bindery](https://lagrinding.com/printing-and-bindery/) and shows all 496 Printing & Bindery products of the shop.

### 👉 [See the page](https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/)

<img src="docs/screenshots/printing-and-bindery-desktop.jpg" height="420" alt="The page on a computer"> <img src="docs/screenshots/printing-and-bindery-mobile.jpg" height="420" alt="The page on a phone">

## Where is...

| Links | |
|---|---|
| Where each **button** goes | [buttons](docs/links/buttons.md) |
| Where each **product** goes | [products](docs/links/products.md) |
| Where each **left menu** option goes | [left menu](docs/links/left-menu.md) |
| Header, footer and pop-ups | [header and footer](docs/links/header-and-footer.md) |

| Images | |
|---|---|
| Home banners | [home-banners](site/assets/home-banners/) |
| Product photos, by category | [products](site/assets/products/) |
| The two logos | [logos](site/assets/logos/) |
| Icons, support graphics and buttons | [icons-and-ui](site/assets/icons-and-ui/) |
| Taken from lagrinding.com, unchanged | [reused](site/assets/reused/) |

| Code | |
|---|---|
| Find the code of any section | [page sections](docs/page-sections.md) |
| Page content | [build.py](build.py) |
| Product list | [src/products.json](src/products.json) |
| Styles | [printing-bindery.css](site/assets/css/printing-bindery.css) |
| Filters, carousels, quote pop-up | [printing-bindery.js](site/assets/js/printing-bindery.js) |

## Change something

**1. Edit**

| To change | Edit |
|---|---|
| A product | `src/products.json` |
| A banner photo | Replace the file in `site/assets/home-banners/`, same name |
| Where a card goes | `GO` in `build.py` |
| Where a Technical Data button goes | `TECH` in `build.py` |
| A category link in the left menu | `src/shop-categories.json` |
| The 5% and 10% discounts | `PROMO` in `build.py` |
| Colors | First line of `printing-bindery.css` |

Never edit `index.html`. Step 2 writes it again.

**2. Build** (Python 3.12 or later, nothing to install)

```bash
python3 build.py && python3 tools/make_docs.py
```

**3. Publish** (needs access to the Vercel project)

```bash
vercel --prod
```

Pushing to GitHub does not update the page. Do both.

## Design rules

- Navy and gray. Orange only on hover or tap, and on a few highlights such as 5% / 10% OFF.
- Machine brands are text only. Never their logos.
- Technical Data opens only from its own button.
- A product that is not in the shop gets Request a Quote.

## Before moving it to lagrinding.com

- [ ] Connect the two forms. Here they send nothing. On the live site they are Contact Form 7 forms 579 and 580.
- [ ] Remove `noindex` in `build.py`. It hides the page from Google.
- [ ] Load the products from WooCommerce. `products.json` is a copy from December 29, 2026.
- [ ] Connect the Google reviews. These three are typed in.
- [ ] Get real photos for the 68 products marked `representative_photo`, and for the cutting sticks (3D images).
- [ ] Do not upload `reused/lagrinding-theme/`. The site already has it.

<sub>The page also opens one inner page, [Folder Parts](https://la-grinding-printing-bindery.vercel.app/folder-and-printing-press-parts/), built with the same code. · [Credits](CREDITS.md) · [License](LICENSE): all rights reserved, L.A. Grinding Company.</sub>
