# Review notes: RC Featured page, rebuilt as the model research hub (A-079)

- Live URL (unchanged): https://www.gorcauto.com/featured-vehicles-in-newell-wv/
- 12/10: first build (16 picks, new + used) pasted live. 12/13: rebuilt as the hub at Sean's request (project thread, 12/13 9:25 AM ET).
- Status: draft update. Nothing pasted. Paste steps are in the paste panel.

## What the page is now
1. Hero H1, then the breadcrumb Home › New › Featured Models.
2. A direct answer paragraph, then **At a Glance**: dealer and address, brands, guide count, in-stock picks with the price date, what prices include, phone, hours and links to the used pages.
3. **Which Model Fits Your Needs?**: a 2-column table that sends each need to one guide.
4. One section per brand (Jeep 6, Ram 6, Dodge 1, Chrysler 1). Each of the 14 guides gets a card with what it covers, a link to it, its in-stock pick or picks, and the brand's new inventory link.
5. 6 FAQs (H3 + P), authors, NAP, disclaimer.

## Why these choices (authority)
- **Same URL.** It has been live and in the sitemap since 12/10, so moving it would throw away what it has earned.
- **The hub does not repeat the guides.** Each card has one sentence about what the guide covers and nothing from its trim tables, so the hub never competes with a guide for that guide's model or trim searches. The hub targets the brand and model-choice searches ("new Jeep Newell WV", "which Jeep").
- **New only.** Used picks moved off this page. Dealer Select Pre-Owned is now the only used-picks page, so no unit shows on two pages with two prices (P297 and P311 did on 12/13).
- **Keywords.** "used trucks Newell WV" and other used terms were removed from this page's keywords.

## Live check, 12/13/2026 (WebFetch, $0)
| Unit | Result |
|---|---|
| J26113, R26049, J26068, R27003, J26036, J26105, J26163 | VDP loads, price unchanged from 12/10 |
| D26006 Durango | Gone: the VDP now shows D26010 and D26012. Removed. The live page still shows it until this update is pasted. |
| R26049 title | VDP lists Night Edition and Trailer Tow Group II, so the card title now says Big Horn Night Edition |
| J26105 Cherokee | Sold as new with 1,614 miles; the card shows the miles |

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
6. **Breadcrumb** Home › New › Featured Models › guide, so the guide points back to this hub.
7. **Links across guides** (Compass trims ↔ Latitude Altitude ↔ Trailhawk; RAM 1500 trims ↔ Big Horn ↔ Rebel ↔ Express) and back to the hub.
8. **Fix the wrong facts and widgets** first (Grand Cherokee trims, RAM 2500 widget, Rebel widget).
9. **JSON-LD through Val:** WebPage + BreadcrumbList + Vehicle (model) per guide.
10. **2027 model year:** the slugs say 2026 and 2027 units are arriving (R27003). Plan 2027 guides or a year-neutral update before the 2027s land.

## Still open
- Sean moves the menu item under New as "Shop by Model".
- Val swaps the JSON-LD on this URL (files/block-B.jsonld).
- og:image (paste step 4).
- Dealer Select: add Featured's 8 used units, refresh its 11/27 prices, fix its Get Pre-Approved link and the "Jeeps" promise in its intro.
- Dodge has no in-stock pick on this build (D26006 gone). Add D26010 or D26012 next refresh if Sean wants one.
- Claims to confirm with the dealer (carried over): none on this page.

## Refreshing the page later
Edit files/vehicles.json (include, price, miles) and files/models.json (which stock numbers sit under which guide), set prices_as_of and date_modified in files/page.json, run `python3 files/build.py`, then `python3 tools/review_check.py reviews/2026-12-10-rc-featured-vehicles-f241ef/ --fix-sha`.

## Pixel Motion page builder, as read in the Wrangler guide's editor 12/13 (page 37622, read-only)
| # | Section | Setting |
|---|---|---|
| 1 | Custom HTML | `[pm_programmatic_seo make="Jeep " model="Wrangler" location="Newell, WV" theme-color="#018bcb"]` (note the space after Jeep) |
| 2 | SEO Component | Hero Section with CTA: "WELCOME TO / RC Auto Group", stock photo, CTA "Search Inventory" |
| 3 | Widgets | Page Title |
| 4-9 | Content | The article (1 or 2 columns, TinyMCE). Pasted with chat-tool classes (`PDq2pG_selectionAnchorContainer`) |
| 10 | SEO Component | CTA with 2-Line Labels |
| 11 | Widgets | Google Maps - Standard |
| 12 | Custom HTML | `[pm_inventory_display external="true" filters="condition=new|year=2026|make=Jeep|model=Wrangler"]` |
Side panels: Meta SEO (noindex, meta title/description/keyword, Facebook and Twitter meta with images), Page Information (Page Type), Add CSS, Interior Banner, Modal Content, Personalization. No FAQ Schema box on this page. The Model SEO post type behind `pm_programmatic_seo` is locked to our login.

What this explains:
- The Wrangler widget shows only the 2-door because the filter says `model=Wrangler`; the 4-doors list as Wrangler Unlimited (see J26113's VDP URL). The same kind of filter mismatch is the likely cause on the Rebel, Express, 2500 and Trailhawk guides [UNVERIFIED until each editor is read].
- The hero on the guides is generic ("WELCOME TO RC Auto Group"); Line 1 and Line 2 should name the model.
- The hub keeps its body in one Custom HTML section and adds the built-in map, Meta SEO fields and Page Type (paste steps 3 to 7).
