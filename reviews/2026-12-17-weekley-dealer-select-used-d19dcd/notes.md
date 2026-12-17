# Review notes: Weekley Dealer Select used (Butler OH), 8-pick rebuild

- Date: 2026-12-17 (SEO fields from Treg keyword volumes added 12/17)
- Status: draft
- Page: Weekley CDJR, page 4440 (live): https://www.weekleychryslerdodgejeep.com/dealer-select-used-butler-oh/
- Built from: Stage 1 review (Claude Doc "Weekley Dealer Select used page review") and Stage 2 structure (Claude Doc "Weekley Dealer Select used page structure"), plus the live paste Sean sent 12/17.

## What changed
- 3 picks became 8, grouped by job: three-row family (4374, 4267), winter commuter (4469, 4445), work and towing (4446, 4461), trail (4441, 4467). Every price, mileage, colour, engine and package comes from the vehicle's live detail page (scraped 12/16-17).
- Cards: 16:9 photo, chip row (stock, certified, 4WD, miles), Final Price block (price + $398 doc fee), five equipment facts, two questions per vehicle (H4 + P), full-width 48px button.
- Fixed from the live page: trade-in tax answer (Ohio's credit is new-vehicle only; used is taxed on the full price); "not certified" claim (5 of 8 are certified, including 4374); US-30 route (Mansfield goes OH-13 S + OH-97 E); stale 4374 photo; doc fee no longer worded as "the 2026 Ohio maximum" (the cap rises to $412 on Jan 1, 2027).
- Dropped: "since 1921" quote (no source on the site), red #c8102e and Open Sans. Now Inter, navy #00349A, black #161515, charcoal #494A4C. Theme wrappers (div.row/div.col-sm-12) removed.
- Added the "up to $115 negotiable administration fee" line to the disclaimer, copied from the site's own inventory terms.

## Structured data
One @graph: AutoDealer (theme @id #organization, GBP main phone (419) 883-2461, sales/service/parts departments as before), WebSite (#website), Person Erik Schneeg and Matt Weekley with **no email properties**, CollectionPage (datePublished 2026-09-06, dateModified 2026-12-17 = visible "Updated" date), BreadcrumbList matching the visible breadcrumb, ItemList of 8 Car nodes (VIN, stock, mileage, 4WD, engine, colours, used condition, no price or Offer), FAQPage with only the 5 visible quick questions + 16 visible vehicle questions.

FAQPage stays in our @graph (Sean's pick on the 12/17 decision card). The PixelMotion "FAQ Schema" box must stay empty or Google sees two FAQPage blocks.

## Before paste
- Re-check the 8 stock numbers are still live the day you paste. If one sold, move its two questions to "Answered before" and swap in a bench unit (4471 GC Overland CPO, 4317 RAM 1500, 4462 Gladiator Rubicon X CPO, 4439 Wagoneer, 4449 RAM 2500 6.4).
- Open dealer questions (not blocking): sales line 567-430-2908 vs GBP main (419) 883-2461 (both shown); whether the $115 admin fee is charged; Certified GO terms on 4461 (page tells buyers to ask for the written sheet).
