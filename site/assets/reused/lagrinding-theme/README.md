# lagrinding.com WordPress theme files

Copied from the live `jm-understrap-child` theme and used **unchanged** (only the background image addresses in the two main stylesheets were made absolute), so header, hero, pop-ups and footer look exactly like lagrinding.com. The `assets/dist/` layout is the live one because `child-theme.js` loads `fontawesome.css` from it.

| File | What it is |
|---|---|
| `css/child-theme.css` | Main stylesheet of lagrinding.com, Bootstrap included |
| `css/tree-care-landing.css` | Styles of the [Tree Care page](https://lagrinding.com/Tree-Care-industry/): header, hero (`tc-hero`), link rows (`tc-technical`) |
| `css/fontawesome.css`, `fonts/` | Font Awesome 5 Free |
| `js/child-theme.js`, `js/jquery.min.js` | Menus, pop-ups and tabs |
| `js/lag-site-header.js` | Header mega menus and search |
| `js/contact-form-7.js` | Not loaded in this preview. The live forms need it |

**When the pages move to lagrinding.com, do not upload this folder:** the site already has these files.

Two background photos are still loaded from lagrinding.com by these stylesheets: `lag-bottom04.webp` and `granulators-slide-bg02v2.jpg`.
