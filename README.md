# Printing & Bindery page

> [!IMPORTANT]
> **The navbar and the footer are exactly the same as on the [lagrinding.com](https://lagrinding.com/) homepage.** Don't rebuild them, just copy and paste them from there.

This page replaces [lagrinding.com/printing-and-bindery](https://lagrinding.com/printing-and-bindery/) and shows all 496 Printing & Bindery products of the shop. **Once this one is live, delete the old page.**

### 👉 [See the page](https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/)

# Vercel URL: [la-grinding-printing-bindery.vercel.app](https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/)

<a href="https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/"><img src="docs/screenshots/first-screen-desktop.jpg" height="400" alt="Top of the page on a computer"> <img src="docs/screenshots/first-screen-mobile.jpg" height="400" alt="Top of the page on a phone"></a>

Full page: [computer](docs/screenshots/printing-and-bindery-desktop.jpg) · [phone](docs/screenshots/printing-and-bindery-mobile.jpg)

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
| Colors and fonts | [Brand](#brand) |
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
| Colors | First line of `printing-bindery.css`, see [Brand](#brand) |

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

## Brand

### Colors

| | Color | Hex | CSS name | Used for |
|---|---|---|---|---|
| <img src="docs/brand/navy.svg" width="72" alt="Navy"> | Navy | `#0B2A4A` | `--navy` | Titles, Shop Now and Technical Data buttons |
| <img src="docs/brand/dark-navy.svg" width="72" alt="Dark navy"> | Dark navy | `#071F36` | `--deep` | Express Shop Now button, text on gray buttons |
| <img src="docs/brand/orange.svg" width="72" alt="Orange"> | Orange | `#F04E32` | `--or` | Highlights, lines under titles, border of a card on hover |
| <img src="docs/brand/button-orange.svg" width="72" alt="Button orange"> | Button orange | `#D9421F` | - | Any button on hover or tap, 5% / 10% OFF tags |
| <img src="docs/brand/menu-orange.svg" width="72" alt="Menu orange"> | Menu orange | `#EC5238` | - | Left menu titles and checked boxes |
| <img src="docs/brand/link-orange.svg" width="72" alt="Link orange"> | Link orange | `#C93A20` | - | Text links, and product names on hover |
| <img src="docs/brand/gray-gradient.svg" width="72" alt="Gray gradient"> | Gray gradient | `#C0C0C0` → `#D9D9D9` | `--gray` | Express Delivery bar, offer and Show More buttons |
| <img src="docs/brand/button-gray.svg" width="72" alt="Button gray"> | Button gray | `#E1E4E8` | - | Request a Quote button |
| <img src="docs/brand/border-gray.svg" width="72" alt="Border gray"> | Border gray | `#CFD3D8` | `--line` | Card borders |
| <img src="docs/brand/page-gray.svg" width="72" alt="Page gray"> | Page gray | `#F2F2F3` | `--page` | Page background |
| <img src="docs/brand/text.svg" width="72" alt="Text"> | Text | `#1D1F20` | `--ink` | Main text |
| <img src="docs/brand/soft-text.svg" width="72" alt="Soft text"> | Soft text | `#5A6470` | `--mut` | Small text: model number, notes |
| <img src="docs/brand/charcoal.svg" width="72" alt="Charcoal"> | Charcoal | `#232323` | - | Paper Knives section |
| <img src="docs/brand/white.svg" width="72" alt="White"> | White | `#FFFFFF` | - | Cards, text on dark |

The ones with a CSS name are in the first line of [printing-bindery.css](site/assets/css/printing-bindery.css): change it there and it changes everywhere that name is used.

### Fonts

<img src="docs/brand/fonts.png" width="760" alt="Barlow Condensed and Barlow samples">

| Font | Used for | Weights |
|---|---|---|
| [Barlow Condensed](https://fonts.google.com/specimen/Barlow+Condensed) | Titles, card names, banners. Almost always in capitals | 600, 700, 800, 900, and 800 italic for Express Delivery |
| [Barlow](https://fonts.google.com/specimen/Barlow) | Text, product names, card buttons, left menu | 400, 500, 600, 700, 900 |

Both are free and load from Google Fonts. If they fail, the page uses Arial.

### Rules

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
- [ ] Last step: once this page is live, delete the old Printing & Bindery page.

<sub>The page also opens one inner page, [Folder Parts](https://la-grinding-printing-bindery.vercel.app/folder-and-printing-press-parts/), built with the same code. · [Credits](CREDITS.md) · [License](LICENSE): all rights reserved, L.A. Grinding Company.</sub>
