# Solstice Skateboarding

Next.js / TypeScript storefront and editorial rebuild. Includes 284 catalog products, 693 locally stored product images, shop filters, dedicated product pages, a saved bag, board builder, team, archives, and store information.

## Run

Use Node.js 22 or newer. Run `npm install --package-lock=false`, then `npm run dev`. Run `npm run build` and `npm start` for a production server. Vercel detects Next.js automatically. No merchant credentials are required for the current review build.

## Commerce

The bag is a local saved shopping list. It does not transfer items to Squarespace checkout. Product links open the original merchant website for purchasing. No payment or order is simulated. Live inventory is a catalog snapshot, not a real-time feed. Merchant-supported cart integration and credentials are required before accepting purchases on this application.

## Content and operations

See `docs/catalog-audit.md`, `docs/asset-inventory.json`, `docs/editorial-inventory.md`, and `docs/creative-research.md`. Import scripts are in `scripts/`; original source snapshots are in `data/source/`. Public accessibility does not establish asset licensing; obtain merchant approval for ongoing reuse. Missing rider portraits, storefront photography, inaccessible social content and unverified biographical details have not been invented.

Contact form opens an email draft in the visitor's mail application. It has no server-side delivery service. Search indexing remains disabled for review, including when hosted as a Vercel production deployment. Enable indexing and update canonical URLs only when the merchant approves a public launch.

## Review status

The application passed an earlier production build and TypeScript check. Browser review covered major mobile pages, navigation, search, product selection, and bag quantity/removal. Further testing was stopped at the owner's request before upload. The complete five-viewport QA matrix and end-to-end commerce review are not complete. This release is for owner review; do not infer comprehensive QA certification.

## Deployment

Connected repository: https://github.com/caliphsafe/solstise . Deploy with the Next.js preset, default build command, and no custom output directory. The existing merchant domain and website are not changed. This project adds no paid API or subscription requirements; hosting usage is subject to the account's existing plan.

## Current homepage

The opening is an interactive shop wall with real deck artwork and a product counter, followed by zine spreads, a workbench, new goods, footage and a New Bedford map. It replaces the original split hero. The former static site's `.html` routes redirect into the application. See `docs/QA-STATUS.md` for the review limits requested by the owner.
