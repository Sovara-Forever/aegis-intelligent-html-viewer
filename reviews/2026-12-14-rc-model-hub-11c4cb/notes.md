# Review notes: RC model research hub (new page)

- Expected URL: https://www.gorcauto.com/new-jeep-ram-dodge-chrysler-models-in-newell-wv/ (new page)
- Asked by Sean in the project thread, 12/13. Featured Vehicles (/featured-vehicles-in-newell-wv/) stays the VIN Driven picks page and is not changed by this folder.
- Status: draft. Nothing pasted.

## What the page is now
1. Hero H1, then the breadcrumb Home › New › Shop by Model.
2. A direct answer paragraph, then **At a Glance**: dealer and address, brands, guide count, a link to the Featured Vehicles manager picks, what prices include, phone, hours and links to the used pages.
3. **Which Model Fits Your Needs?**: each need goes to one guide.
4. One section per brand (Jeep 6, Ram 6, Dodge 1, Chrysler 1), one card per guide: what it covers, the guide link, the brand's new inventory link.
5. 6 FAQs (H3 + P), authors, NAP.

## Why these choices (authority)
- **New URL, Featured untouched.** Featured stays the VIN Driven page. No 301 is needed for the hub itself.
- **No unit cards here.** Units live on Featured (manager picks) and the inventory pages, so no stock number or price sits on two pages.
- **The hub does not repeat the guides.** One line per guide, nothing from its trim tables, so it never competes with a guide for that model's searches. It targets brand and "which model" searches.

## How shoppers reach the 14 guides today (12/13)
- **Main nav:** none of the 14 guides is in it (New, Used, Finance, Service & Parts, Specials, About).
- **HTML sitemap (/sitemap/):** all 14 appear under Pages, with no grouping.
- **XML sitemap (page-sitemap.xml):** all 14 plus this page are listed. Nothing to add.
- **Breadcrumbs:** none of the 14 guides has one.
- After this paste, the path is New › Shop by Model › guide (Sean moves the menu item; step 7).

## Model guide scorecard, 12/13 (10 checks, 1 point each)
Checks: direct answer or At a Glance; numeric specs (MSRP, engine, towing, mpg); dated prices; FAQ; byline, reviewer and date; breadcrumb; links to other guides; inventory widget matches the model; facts current and correct; page schema beyond the theme.

| Guide | Score | Biggest problem |
|---|---|---|
| Jeep lineup | 1/10 | Offers only, no specs |
| Ram lineup | 1/10 | Offers only, H1 not confirmed |
| Dodge lineup | 1/10 | Unsourced claims, empty sections |
| Chrysler lineup | 1/10 | Trims differ from the offers |
| Wrangler trims | 1/10 | Widget shows 1 trim of 7 |
| Grand Cherokee trims | 0/10 | Names SRT, Trackhawk: not on lot |
| Compass trims | 1/10 | No numbers, no FAQ |
| Compass Latitude Altitude | 1/10 | Widget says 0 results |
| Compass Trailhawk | 1/10 | Widget shows another trim |
| RAM 1500 trims | 2/10 | 6.2L 702 hp row needs a source |
| RAM 1500 Big Horn | 1/10 | Engines differ from the unit |
| RAM 1500 Rebel | 1/10 | Widget shows a Big Horn |
| RAM 1500 Express | 1/10 | Widget: 0 vehicles |
| RAM 2500 trims | 0/10 | Hedged wording, widget shows 1500s |

All 14 also miss: a byline and date, a breadcrumb, an FAQ and links to each other. None was changed in this PR. The hub links them as they are, which does not hurt them; each guide's fixes are the next wave.

## What every guide needs to be quoted by AI answers and the chatbot (next wave)
1. **At a Glance on top:** model, model year, trims, starting price with a date, engines, towing, mpg, each with its source (the OEM site).
2. **A first paragraph that answers the page's question** in 2 sentences.
3. **A numeric spec table** sourced from the OEM site and dated.
4. **4 to 6 FAQs** (H3 + P) with the real local questions, pasted into the FAQ Schema box too.
5. **Byline and reviewer** (Sean Broadbent, Roger Wood) with an updated date.
6. **Breadcrumb** Home › New › Shop by Model › guide, so the guide points back to this hub.
7. **Links across guides** (Compass trims ↔ Latitude Altitude ↔ Trailhawk; RAM 1500 trims ↔ Big Horn ↔ Rebel ↔ Express) and back to the hub.
8. **Fix the wrong facts and widgets** first (Grand Cherokee trims, RAM 2500 widget, Rebel widget).
9. **JSON-LD through Val:** WebPage + BreadcrumbList + Vehicle (model) per guide.
10. **2027 model year:** the slugs say 2026 and 2027 units are arriving (R27003). Plan 2027 guides or a year-neutral update before the 2027s land.

## Still open
- Sean adds the menu item under New as "Shop by Model".
- Val loads files/block-B.jsonld on the new URL.
- 301: none drafted. Featured stays live (VIN Driven), so a 301 from it would remove that page. Waiting on Sean for the source URL, if any.
- Next wave: the 14 guides (scorecard above), starting with the widget filters.
- Dealer Select refresh (11/27 prices, P297 price differs from Featured, Get Pre-Approved link, "Jeeps" in the intro).

## Refreshing the page later
Edit files/models.json or files/page.json, run `python3 files/build.py`, then `python3 tools/review_check.py reviews/2026-12-14-rc-model-hub-11c4cb/ --fix-sha`.
