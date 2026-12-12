# Editorial content and asset inventory

Source: https://www.solsticeskateboarding.com/ and its public Squarespace JSON pages, retrieved December 10, 2026 (America/New_York). Assets are preserved as official imagery with only size/format optimization; no product art was redesigned. Source URL, dimensions, and local filename are recorded in `editorial-assets.json`.

## Downloaded and visually inspected

| Local asset under `public/assets/editorial` | Verified subject and intended use |
| --- | --- |
| `logo-black.webp` | Official black Solstice script wordmark with transparency, 1000 × 346. Use on a light background or CSS invert on dark; preserve proportions. |
| `solstice-mark.webp` | Official circular Solstice Forever Snake mark, yellow snake and black type, 516 × 522. |
| `mindflowers-deck.webp` | Solstice × Mind Flowers deck photographed on grass, 1080 × 1440. Authentic product/lifestyle image; do not label as a skate action photograph. |
| `nbma-harpoon.webp` | Front/back black NBMA harpoon hoodies, 678 × 535. |
| `paul-revere.webp` | Black Paul Revere hoodie product image, 1350 × 1800. |
| `floral-hats.webp` | Floral Solstice hats arranged in a display, 1000 × 1076. |
| `shoe-wall.webp` | Despite the existing site's image alt text, this is a single New Balance skate shoe product photograph, not a shoe wall. Use accurate alt text. |
| `parts-wall.webp` | Despite the existing site's image alt text, this is a single skateboard truck product photograph, not a hardware wall. Use accurate alt text. |
| `shop-graphic.webp` | Close photograph of two black NBMA harpoon hoodies, not a storefront. |
| `25-years-video.webp` | Official YouTube video thumbnail from https://i.ytimg.com/vi/RS9bsG5VbD4/hqdefault.jpg. Depicts harbor boats, 480 × 360. Use only as a cover linking to or loading the official anniversary video, with its title. |

Original files remain publicly hosted by the official shop or YouTube. The user authorized gathering official assets for this redesign, but that instruction is not proof of third-party licensing. Preserve source attribution and have the merchant confirm rights for public launch; avoid distributing source photos as a separate stock library. No third-party historical photographs were imported without clear rights.

## Authentic content gaps

- The current official Team page contains this roster only: Jarrod Pimental, Anthony Shetler, Dicky J, Jay Vasconcellos, Tom Garafalo, Christian Kenney, Pat Nunes, Kaelyn Walsh. It contains no rider portraits, biographies, social profile URLs, interviews, or individual footage. Do not invent profiles or use generic faces. Page: https://www.solsticeskateboarding.com/team .
- The source page statement is “SKATEBOARDING IS NOT A SPORT.”
- The current homepage exposes product imagery and a hats display, not a verified storefront or skating action photograph.
- `/new-page-1` currently duplicates the homepage content. It is not a surviving archival article.
- Contact information confirmed by official site: 801 Purchase Street, New Bedford, MA 02740; (508) 994-8675; daily 12 PM–7 PM; solsticeskateboarding@yahoo.com.
- Official YouTube channel and anniversary video are linked from https://linktr.ee/solsticeskateboarding : https://www.youtube.com/c/solsticeskateboarding and https://www.youtube.com/watch?v=RS9bsG5VbD4 . Use controlled click-to-play embedding; do not download/rehost footage or invent frame dates/identities.
- Official Instagram: https://www.instagram.com/solsticeskateboarding/ . No gated media was extracted.

## Geographically accurate custom map

Two original SVG renderings are included:

- `new-bedford-map-desktop.svg`, 1000 × 800.
- `new-bedford-map-mobile.svg`, 640 × 800, with a narrower viewport so Purchase Street stays large.

Road and building geometry comes from OpenStreetMap's public map API, preserved at `data/source/map-osm.xml`. The full request was https://api.openstreetmap.org/api/0.6/map?bbox=-70.932,41.630,-70.918,41.640 . Road paths are actual geometry, not a fictional illustrated grid. North is up. The shop marker uses the official website's published coordinates, latitude 41.6351593, longitude -70.9261391, between William and Union Streets on Purchase Street. Label anchors were visually checked against the downloaded road geometry. No skate spot or park has been invented or added. The street map is a stylized locator, not turn-by-turn directions.

Both SVGs include visible attribution “Map data © OpenStreetMap contributors” and the copyright URL. Add a clickable https://www.openstreetmap.org/copyright link beside the image in the website. The underlying OSM data is available under the Open Database License. Official attribution guidance: https://www.openstreetmap.org/copyright . Link navigation to https://maps.google.com/?q=Solstice+Skateboarding,+801+Purchase+Street,+New+Bedford,+MA+02740 .

The Overpass endpoint returned a service ban response. The independent official OSM map endpoint succeeded; no authentication or access controls were bypassed. `scripts/generate-map.py` reproducibly renders both maps from the saved XML. `scripts/import-editorial.py` reproducibly imports the editorial image set. Both maps were rendered to PNG and visually inspected internally.
