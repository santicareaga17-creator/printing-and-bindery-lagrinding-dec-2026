# Page sections

The [page](https://la-grinding-printing-bindery.vercel.app/printing-and-bindery/) from top to bottom. Search the name in [`build.py`](../build.py), or the class in [`printing-bindery.css`](../site/assets/css/printing-bindery.css).

| Section | In `build.py` | CSS class | Images |
|---|---|---|---|
| Header and slide-out menu | `src/lagrinding-shell.json` | lagrinding.com theme | [logos](../site/assets/logos/), [flaticons](../site/assets/icons-and-ui/flaticons/) |
| Hero banner | `hero()` | `.hd-hero` | [hero](../site/assets/home-banners/hero/) |
| Express Delivery 2-Day | `EXPRESS` | `.hd-express` | [express-delivery](../site/assets/home-banners/express-delivery/) |
| OEM Compatible | `STRIP`, `oem()` | `.hd-oem` | [support](../site/assets/icons-and-ui/support/) |
| Left menu | `side()`, `GROUPS` | `.hd-side` | - |
| Offers carousel | `PROMO`, `off()`, `visit()` | `.hd-promo` | [promo-carousel](../site/assets/home-banners/promo-carousel/) |
| Not sure which part fits? | end of `PROMO` | `.hd-ask` | [help-banners](../site/assets/home-banners/help-banners/) |
| Shop Parts by Brand | `brands` | `.hd-c` | [products](../site/assets/products/) |
| Bindery & Bookbinding Supplies | `ORIG`, `GO`, `TECH` | `.hd-c--q`, `.hd-tech` | [category-cards](../site/assets/products/category-cards/) |
| Shop by Category | `kinds`, `kimg()` | `.hd-c--s` | [products](../site/assets/products/) |
| Reviews | `REVIEWS`, `review()` | `.hd-rev` | [support](../site/assets/icons-and-ui/support/) |
| All products | `listing()`, `card()` | `.hd-list`, `.hd-p` | [products](../site/assets/products/) |
| Paper Knives by maker | `MAKERS`, `maker()` | `.hd-knives` | - |
| Footer and pop-ups | `src/lagrinding-shell.json` | lagrinding.com theme | [lagrinding-pages](../site/assets/reused/lagrinding-pages/) |

Inner page Folder Parts: tabs are `TABS` (`.hd-tabs`), part family cards are `FAM` and `fam()`.

## How the filters work

Each product card has these attributes. The left menu compares them.

| Left menu group | Attribute | In `products.json` |
|---|---|---|
| Categories | `data-c` | `category`, `shop_categories` |
| Part Family | `data-g` | `family` |
| Compatible Machine | `data-h` | `machine` |
| Compatible Machine Models | `data-o` | `models` |
| Industry | `data-i` | `industry` |
| Brand | `data-b` | `brand` |
| Product Type | `data-t` | `type` |
| Material | `data-m` | `material` |

To link to a filtered list, add the attribute and value: `data-set="b:Polar"`.
