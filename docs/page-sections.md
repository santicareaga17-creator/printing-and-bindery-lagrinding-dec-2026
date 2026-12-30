# Page sections: where is the code for...

Look up what you see on the page, then go to the function in [`build.py`](../build.py), the classes in [`printing-bindery.css`](../site/assets/css/printing-bindery.css) and the images folder.

## Both pages

| Section | `build.py` | CSS classes | Images |
|---|---|---|---|
| Header, slide-out menu, footer, pop-ups | `page()`, markup in `src/lagrinding-shell.json` | live theme | `logos/`, `icons-and-ui/flaticons/` |
| Hero banner | `hero()` | `tc-hero`, `.hd-hero` | `home-banners/hero/` |
| Express Delivery 2-Day bar | `EXPRESS` | `.hd-express` | `home-banners/express-delivery/` |
| Left menu | `side()`, groups in `GROUPS` | `.hd-side` | none |
| Product list, sort, Show more | `listing()`, order in `featured()` | `.hd-list`, `.hd-grid` | none |
| Product card | `card()` | `.hd-p` | `products/<category>/` |
| Quote button anywhere | `quote()` | `.hd-btn` | none |

## Printing & Bindery

| Section | `build.py` | CSS classes | Images |
|---|---|---|---|
| OEM Compatible strip (text only, no maker logos) | `STRIP`, `oem()` | `.hd-oem` | `icons-and-ui/support/` |
| Offers carousel: bulk, express, Visit us x2 | `PROMO`, `off()`, `visit()` | `.hd-promo`, `.hd-deal` | `home-banners/promo-carousel/` |
| Not sure which part fits? | end of `PROMO` | `.hd-ask` | `home-banners/help-banners/` |
| Shop Parts by Brand | `brands` | `.hd-c` | `products/` |
| Bindery & Bookbinding Supplies | `ORIG` cards, `GO` card link, `TECH` Technical Data link | `.hd-c--q`, `.hd-tech` | `products/category-cards/` |
| Shop by Category | `kinds`, `kimg()` | `.hd-c--s` | `products/` |
| Reviews from customers | `REVIEWS`, `review()`, `reviews()` | `.hd-rev` | `icons-and-ui/support/google-g.svg` |
| Paper Knives by maker | `MAKERS`, `IN_SHOP`, `maker()` | `.hd-knives` | none |

## Folder Parts

| Section | `build.py` | CSS classes | Images |
|---|---|---|---|
| Tabs: Baumfolder, Rollers, Slitters, Stahl | `TABS` | `.hd-tabs` | `reused/lagrinding-pages/` |
| Part family cards | `FAM`, `fam()` | `.hd-c--s` | `products/folder-parts/<family>/` |

## Behavior: [`printing-bindery.js`](../site/assets/js/printing-bindery.js)

One file, no framework: filters and sorting, phone drawer, carousels, the Slitters video (loads when its tab opens) and the quote pop-up pre-fill.

Filters read `data-*` attributes on each product card:

| Attribute | `products.json` field | Left menu group |
|---|---|---|
| `data-c` | `category` + `shop_categories` | Categories |
| `data-g` | `family` | Part Family |
| `data-h` | `machine` | Compatible Machine |
| `data-o` | `models` | Compatible Machine Models |
| `data-i` | `industry` | Industry |
| `data-b` | `brand` | Brand |
| `data-t` | `type` | Product Type |
| `data-m` | `material` | Material |

Any link with `data-set="b:Polar"` scrolls to the list and applies that filter.
