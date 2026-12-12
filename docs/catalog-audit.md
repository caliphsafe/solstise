# Catalog and asset audit

Extracted at 2026-12-11T12:56:14.483943+00:00. Source: https://www.solsticeskateboarding.com. Public read-only Squarespace JSON endpoints.

## Completeness

- 284 products extracted from all four published collections.
- 284 product URLs found in the official XML sitemap.
- Missing sitemap products: 0.
- Extra collection products absent from sitemap: 0.
- 693 gallery images downloaded; 0 download failures.
- 0 products have no usable local image.
- 570 variants; 280 products with an available variant.
- Individual product page JSON audit: not run.

| Source collection | Products |
| --- | ---: |
| skateboards-1 | 86 |
| clothing-1 | 104 |
| shoes-1 | 30 |
| trucks-wheels-1 | 64 |

| Shopping category | Products |
| --- | ---: |
| Skateboards | 82 |
| Accessories | 14 |
| Grip Tape | 2 |
| Clothing | 92 |
| Wheels | 41 |
| Shoes | 30 |
| Trucks | 17 |
| Hardware | 4 |
| Bearings | 2 |

## Accuracy and limitations

- Prices use each variant’s USD priceMoney and salePriceMoney values. Sale prices apply only where onSale is true. Collection-level zero prices are not used for multi-variant products.
- Availability is a timestamped source snapshot, not live inventory. Variants are available only when unlimited is true or qtyInStock is greater than zero. Merchant checkout must revalidate stock and totals.
- All original product titles, descriptions, options and variant identifiers are retained. Categories are normalized using collection, title and tags because the source contains inconsistent categories (for example shoes tagged Skateboards). Brand inference uses named title/tag evidence, never sponsorship assumptions.
- Only explicit deck width options or quoted dimensions in product names are extracted as widths. Shipping package dimensions are not treated as board specifications.
- Gallery assets are locally stored WebP images resized proportionally to at most 1500 pixels, quality 88. No merchandise artwork, background, color or composition is redesigned. Source URL and resulting dimensions are recorded in asset-inventory.json.
- Images are publicly available official merchant assets used for this authorized redesign; public availability alone is not a separate copyright license. Confirm merchant permission before independent redistribution.
- Collection endpoints returned the complete sitemap-matching set in one response; no pagination cursor was present.
- Full source snapshots and individual product snapshots are retained for reproducibility.
