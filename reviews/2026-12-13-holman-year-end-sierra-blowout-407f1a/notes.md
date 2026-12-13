# Review notes: Holman Year-End Sierra Blowout (specials page)

- Date: 2026-12-13 (draft) · Publish target: 2026-12-14
- Status: draft (waiting on Sean; offer copy from Art Flores)
- Page: Holman Motors Inc., Dealer.com Composer, new Custom Page /promotions/new/year-end-sierra-blowout.htm (category Specials)
- Source ask: Art Flores (Holman Motors) to Matt, 12/12 7:34 AM; Matt to Halsey; Halsey to seo@ 12/12 8:26 AM. Tracker Intake R-048.

## Facts and sources
- Offer copy is Art's, used verbatim where quoted (purchase offers, both lease disclaimers). Stock 55434 verified 12/13 as a 2026 GMC Sierra 1500 Elevation, MSRP $62,889. Stock 55442 verified 12/13 as a 2027 GMC Acadia Elevation, MSRP $51,849.
- No end date was given for the purchase discounts: the page says year-end and see dealer for details. No vehicle sale price is stated.
- Internal links are the verified URLs from the brief (Sierra 1500 / 2500 HD / 3500 HD SRPs, all new, finance app, trade appraisal, Sierra 1500 vs Silverado, 11/27 HD blog, 10/15 trims blog, directions).

## Checks
- No H1; hero line differs from the post title (O-13); 5 H2 sections, FAQ as 5 H3 + P matching the JSON-LD exactly; one line; one JSON-LD script (AutoDealer, WebPage, 2 Offers, FAQPage, BreadcrumbList).
- Run: python3 -I tools/review_check.py reviews/2026-12-13-holman-year-end-sierra-blowout-407f1a (see PR for the output).

## Still open
1. GM co-op / ad rules on the phrase "priced below GM Employee": confirm with Art before paid ads use it. The page copy is Art's wording.
2. Purchase-discount end date was not given. Confirm with Art whether there is one.
3. Palette assumed: charcoal #1a1a1a and GMC red #c8102e on white. Not taken from Holman's site.
4. Ask Art whether he wants a companion blog.

## Google Ads RSA (Holman year-end Sierra)
Set 1 headlines (30 characters or fewer):
- Year-End Sierra 1500 Blowout
- Up to $16,000 Off MSRP
- Holman GMC in Batavia, OH

Set 2 headlines:
- Sierra HD Over $10k Off MSRP
- 2026 Sierra HD In Stock
- Shop Holman Motors Batavia

Set 3 headlines:
- Sierra 1500 Lease $399/mo
- Acadia Lease $599/mo
- Leases Valid Until 1/4/27

Descriptions (90 characters or fewer):
- Up to $16,000 off MSRP on select 2026 Sierra 1500 trucks. Holman Motors, Batavia, OH.
- 2026 Sierra HD trucks with over $10k off MSRP. Select models. Call (513) 752-3123.

Hold the "priced below GM Employee" line out of all ad copy until open item 1 is answered. Final URL: https://www.holmangmc.com/promotions/new/year-end-sierra-blowout.htm?utm_source=google&utm_medium=cpc&utm_campaign=holman_sierra_ye2026
