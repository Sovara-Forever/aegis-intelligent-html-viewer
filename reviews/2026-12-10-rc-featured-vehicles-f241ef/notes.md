# Review notes: RC Featured Vehicles (permanent page)

- Date: 2026-12-10 · Status: draft (nothing pasted)
- Built by Nicky 12/9; reviewed, re-checked live and finished by Alpha 12/10
- Live URL once pasted: https://www.gorcauto.com/featured-vehicles-in-newell-wv/
- Tracker: Actions A-036 (price display) and the VIN Driven request (Roger Wood via Halsey, 11/18)

## Live check, 12/10/2026 6 to 7 AM ET (Firecrawl, one call at a time)
| Check | Result |
|---|---|
| 16 units (8 new, 8 used) | All InStock, not sale pending, not in transit; price and miles unchanged |
| The 3 units held on 12/9 (R26049, J26163, P407) | Loaded today, on the lot, same price: back on the page |
| Slug /featured-vehicles-in-newell-wv/ | Free (redirects to home) |
| Writer and reviewer | Sean Broadbent (Sales Manager) and Roger Wood (General Sales Manager) on Meet the Staff, photos match |
| CTA pages | /contact-us/, /get-pre-approved/, /value-your-trade/, /location-directions/ all load |
| GBP phone | (304) 387-3100 (Nicky's DataForSEO pull P-038, 12/9) |

## What Alpha changed from Nicky's build
1. **Used price display (A-036, FTC):** the big number on a used card is now Retail + $575 doc, the price any buyer pays. The RC Price sits under it with its condition (in-house financing, trade-in, loyalty or affiliate). Nicky's build showed the conditional RC Price as the big number.
2. **Card questions are visible headings (h4 + p),** not drop-downs. Sean's rule: FAQs are never collapsible.
3. **No FAQPage in the JSON-LD.** Pixel Motion rule: FAQ schema comes only from the "FAQ Schema" box (6 pairs in the paste panel).
4. **One line, breadcrumb under the H1:** Pixel Motion turns line breaks into gaps; the rule is H1 then breadcrumb.
5. **Removed "Photos are of the actual vehicles":** the detail pages themselves say images may not show the exact vehicle.
6. **New-vehicle discounts:** the detail-page script carries the same RC Assistance wording for new units, so the disclaimer now says some dealer discounts may need qualifying conditions.
7. **Hero box:** "From $11,301" was a conditional used price; it now reads "Prices checked December 10".

## Decisions (Alpha's defaults are built in; say the word to change)
- Phone on the page: GBP (304) 387-3100. The header keeps the 714 numbers (site chrome).
- Nav: top-level "Featured", right after Used. Fallback: first child under Specials.
- JSON-LD (Block B): RC strips it from page content, so Val hosts it on this URL.
- Used price display: Retail + doc as the big number (A-036). If RC wants the RC Price as the big number, Alpha flips one line and rebuilds.

## Separate request for Pixel Motion (not this page)
Site-wide JSON-LD on every page: two AutoDealer nodes with different @ids, the 714 phone instead of the GBP phone, a Maps cid that is not the GBP's, two different hour sets, and a generic Home › New › Used breadcrumb.

## Refreshing the page later
Edit files/vehicles.json (include true or false, price, miles), set prices_as_of and date_modified in files/page.json, rebuild with files/build.py, and run the paste gate.
