# SOLSTICE / THE STREETS ARE OURS
43DOU-inspired independent rebuild. This is a new static implementation, not a recovery of the previous Work project.

## Upload
Extract the ZIP. Upload the files and folders at its root to `caliphsafe/solstise`, on `main`. Keep the assets and products directory structure intact. On Vercel choose Framework Preset **Other**, no build command, output directory `.` (or leave default for static HTML). The included vercel.json enables clean URLs. To review locally, open index.html or run `python -m http.server 8000` from the extracted directory.

## Scope and limitations
- Ten individually verified products with separate detail pages, selected sizes, prices and source links. The full inventory remains on the official website, linked from each catalog. Not a 284-product import.
- Product and apparel photographs reference the official Squarespace CDN. Network access in the build environment blocked downloading the files; the ZIP does not contain those photographs. Browser internet access is required to load them. The original editorial SVG graphics are local. The wordmark and SVG mark are new typographic treatments, not the recovered official logo. Confirm reuse permissions before public release.
- The saved list is local to the browser, not a shopping cart. The actual purchases and variant availability are handled by the original online store; no payment gateway, inventory synchronization, order processing or fake checkout is provided. Do not replace the original commerce domain without connecting checkout and changing those links to a functioning separate store.
- The culture page links to the shop's official link page for its anniversary video. The map is deliberately schematic, not a navigational map; directions link to Google Maps.
- Canonical and sitemap URLs use the existing brand domain as the intended eventual domain. If publishing to another permanent domain, change those URLs. The new product detail paths do not preserve the original store's product URLs; migration redirects require a separate commerce plan.
- Source: https://www.solsticeskateboarding.com/ and its category, team, contact and individual product pages. Each product source and image URL is recorded in assets/products.json. The asset rights remain with their respective owners.
- No external JS or paid dependency. No staging/production deployment performed. No package-lock.json or node_modules included.
