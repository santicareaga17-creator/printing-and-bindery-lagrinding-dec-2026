# Printing & Bindery - L.A. Grinding + Arizona Grinding - December 2026

New version of [lagrinding.com/printing-and-bindery](https://lagrinding.com/printing-and-bindery/) for **L.A. Grinding** and **Arizona Grinding**: a shop-style page with every Printing & Bindery product, filters, offers and quote buttons, in the lagrinding.com look.

**Live preview: <https://la-grinding-printing-bindery.vercel.app>**

| Printing & Bindery | Folder Parts | Phones |
|---|---|---|
| <img src="docs/screenshots/printing-and-bindery-desktop.jpg" width="330" alt="Printing & Bindery page on desktop"> | <img src="docs/screenshots/folder-parts-desktop.jpg" width="330" alt="Folder Parts page on desktop"> | <img src="docs/screenshots/printing-and-bindery-mobile.jpg" width="110" alt="Printing & Bindery page on a phone"> <img src="docs/screenshots/folder-parts-mobile.jpg" width="110" alt="Folder Parts page on a phone"> |

## Find it fast

| I need... | Go to |
|---|---|
| **Where each button goes** | [docs/links/buttons.md](docs/links/buttons.md) |
| **Where each product goes** (496) | [docs/links/products.md](docs/links/products.md) |
| **Where each left menu option goes** | [docs/links/left-menu.md](docs/links/left-menu.md) |
| Header, footer and pop-up links | [docs/links/header-and-footer.md](docs/links/header-and-footer.md) |
| The code of a section I see on the page | [docs/page-sections.md](docs/page-sections.md) |
| **Home banners** | [site/assets/home-banners/](site/assets/home-banners/) |
| **Product photos by category** | [site/assets/products/](site/assets/products/) |
| **The two logos** | [site/assets/logos/](site/assets/logos/) |
| **Flat icons, support graphics, buttons** | [site/assets/icons-and-ui/](site/assets/icons-and-ui/) |
| **Files reused from existing pages** | [site/assets/reused/](site/assets/reused/) |

Every link directory is also a `.csv` that opens in Excel or Google Sheets. Every asset folder has a table with a preview, where the file is used and where it came from.

## Pages

| Page | Address | Replaces |
|---|---|---|
| Printing & Bindery | [`/printing-and-bindery/`](https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/) | [live page](https://lagrinding.com/printing-and-bindery/) |
| Folder Parts: Baumfolder, MBO and Stahl | [`/folder-and-printing-press-parts/`](https://la-grinding-printing-bindery.vercel.app/folder-and-printing-press-parts/) | [live page](https://lagrinding.com/folder-and-printing-press-parts/) |

Products that already have a page in the shop link to it. No product page was duplicated.

## Folders

```
.
├── build.py                    builds the two pages
├── src/                        the data
│   ├── products.json             496 products: name, SKU, shop page, category, photo, filters
│   ├── shop-categories.json      category -> its page in the shop
│   ├── lagrinding-shell.json     live header, footer and pop-up forms
│   └── asset-sources.json        where each image came from
├── site/                       what gets published
│   ├── printing-and-bindery/index.html               built, do not edit
│   ├── folder-and-printing-press-parts/index.html    built, do not edit
│   └── assets/
│       ├── css/printing-bindery.css    all our styles
│       ├── js/printing-bindery.js      filters, carousels, quote pop-up
│       ├── home-banners/               hero, express delivery, offers carousel, help banners
│       ├── products/                   photos, one folder per category
│       ├── logos/                      L.A. Grinding, Arizona Grinding
│       ├── icons-and-ui/               flaticons, support, buttons
│       └── reused/                     theme files and images from lagrinding.com, unchanged
├── docs/                       link directories, section guide, screenshots
└── tools/                      make_docs.py, check_links.py
```

## Run it

Needs Python 3.12 or later. Nothing to install.

```bash
python3 build.py
```

```bash
python3 tools/make_docs.py
```

```bash
npx serve site
```

Then open <http://localhost:3000/printing-and-bindery/>. `build.py` writes the pages, `make_docs.py` refreshes the link directories and stops if an image is missing.

Vercel publishes `site/` as it is (see `vercel.json`), so commit the built pages.

## Common changes

| To... | Edit | Then |
|---|---|---|
| Add or change a product | `src/products.json`, photo in `site/assets/products/<category>/` | build, make_docs |
| Change where a card or Technical Data button goes | `GO` and `TECH` in `build.py` | build, make_docs |
| Change a category link of the left menu | `src/shop-categories.json` | build, make_docs |
| Change a banner photo | replace the file in `site/assets/home-banners/`, same name | nothing |
| Change bulk discounts | `off(5, 50)` and `off(10, 100)` in `PROMO`, `build.py` | build |
| Change colors | first line of `printing-bindery.css` (`--navy`, `--or`, `--gray`) | build |

Product photos: `.webp` files are cut-outs with a transparent background and get a soft shadow; `.jpg` and `.png` are the shop photos as they are.

## Rules of the design

- **Navy and gray at rest, orange only on hover or tap.** Exceptions: OEM Compatible tag, "Order in bulk", 2-Day, 5% / 10% OFF, menu titles and whatever is identical to lagrinding.com.
- **No maker logos.** Polar, Baumfolder, MBO and the rest are always text, with "OEM Compatible".
- **Technical Data opens only from its button.** The rest of the card goes to the shop, or to the quote pop-up when the shop does not sell it.
- **Products without a shop page always have Request a Quote.**

## Before it goes live on lagrinding.com

- [ ] **Connect the forms.** Request a Quote and Schedule Pickup check the fields but send nothing here. Live they are Contact Form 7 forms 579 and 580, with reCAPTCHA.
- [ ] **Remove `noindex`** from `page()` in `build.py`. The preview is hidden from search engines on purpose.
- [ ] **Load products from WooCommerce.** `products.json` is a copy taken on December 29, 2026. `id` is the WooCommerce product id, and the filters are the shop attributes.
- [ ] **Reviews are typed in**, three Google reviews about printing, bindery and paper knives. Use the Trustindex widget to keep them current.
- [ ] **Skip `site/assets/reused/lagrinding-theme/`**: the live site already has those files.
- [ ] **Replace the look-alike photos.** Products marked `representative_photo` have no photo of their own in the shop. The page labels them "Representative photo".

## Related

[Arizona Grinding homepage, December 2026](https://github.com/santicareaga17-creator/arizona-grinding-dec-2026-santiago-careaga)

Code and artwork belong to L.A. Grinding Company, see [LICENSE](LICENSE). Third-party material: [CREDITS.md](CREDITS.md).
