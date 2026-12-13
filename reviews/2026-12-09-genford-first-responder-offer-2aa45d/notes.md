# Review notes: Gen Ford First Responder specials subpage

- Date: 2026-12-09 (draft) · Publish target: Wed 12/9/2026
- Status: draft (Alpha-built, waiting on Sean and Jim Rider)
- Page: Generations Ford, Dealer.com Composer, new Custom Page /promotions/new/first-responder-offer.htm
- Tracker: Intake R-010, Actions A-031 parent; new Actions rows to add when Sean approves (subpage + 2 blogs)

## Why this page
- Jim's dealer-funded year-end offer ($500 under Factory Invoice, through 12/31/2026) needs a home page that the two blogs and the Google Ads campaign can point to.
- Ford's own First Responder Recognition Program (PGM# 32898, ends 1/4/2027) is shown separately so the dealer offer and the OEM reward are never mixed up.

## Checks
- No H1 in body (Dealer.com prints the title), 4 H2, FAQs as 4 H3 + P, one line, one JSON-LD script at the end
- JSON-LD @graph: AutoDealer, WebPage, Offer, FAQPage, BreadcrumbList (one FAQPage)
- No unit prices or stock numbers; the only dollar figures are the $500 offer and the $575 dealer documentation fee
- No hedging words; blue and white only; phone (304) 562-3315
- Packet changes: phone 877 number replaced; "statutory cap" not used; meta title shortened from 66 to under 60; Escape no longer named; FAQ list matches JSON-LD (4 questions)
- Gate: FAIL only on the open owner marks; PASS with the marks stripped

## Sources
- Ford program terms: fordrecognizesu.com (PGM# 32898, through 1/4/2027)
- haleyford.com corroborates PGM# 32898 and the Jan 4, 2027 end date
- Packet: [Generations_Ford_First_Responder_SEO_Schema_Master.docx](https://drive.google.com/file/d/1cOD_lSKPNofOMYpMIaq9nu3DmUpmq8jh/view)

## Still open
- **Owner marks (yellow, 3 claims):** dealer offer terms and Dec 31 end date (dealer-offer-approved-by-Jim; includes "no mandatory dealer add-ons" and "proof of active eligibility"); Ford model exclusion list (ford-exclusions); eligible roles and ID.me documents (idme-eligibility). The gate stays FAIL until Jim confirms and the marks are removed.
- Confirm whether the dealer offer follows Ford's active-only credentials (retired, U.S. government and TSA IDs are excluded by Ford).
- Model pages for F-150, Explorer and Bronco: only the New Inventory and Super Duty (F-250) URLs are verified; add the others once confirmed.
- Google Ads campaign is a separate deliverable, not in this review.
- Confirm Co-Op rules with the Ford rep before any "below invoice" ads.
- The packet's phone (877) 403-3892 was not used; (304) 562-3315 was verified on earlier Gen Ford reviews.
- JSON-LD cannot carry the marks: when Jim edits a claim, change the Offer and FAQ text in the @graph to match.

## Dec 11 update: Jim's feedback (via Halsey, Dec 9)
- Wording changed to "$500 under Factory Invoice" everywhere, including meta, JSON-LD and the blog slug (not yet published, so no redirect needed).
- Dealer offer has no vehicle exceptions: in-stock Shelby and Roush vehicles are now named as included, in the visible FAQ, the JSON-LD FAQ and the disclaimer.
- New yellow mark `shelby-roush-package-pricing`: Jim wrote the offer is "$500 off the invoice as well as any other factory incentives, plus the price of the Shelby or Roush package". Our reading: invoice minus $500, minus factory incentives, plus the package price. Jim confirms this reading before paste.
- Ford's OEM exclusions (Raptor, Dark Horse, GTD, Stroppe) stay. They are Ford's program terms, not ours, and the copy says they only limit Ford's cash reward.
- Co-Op flag: "under invoice" in paid ads may conflict with Ford co-op (FDAF) ad rules. Check with the Ford rep before using this wording in Google Ads; the website copy is unaffected.

## Dec 11 sign-off
- Sean confirmed Jim approved every highlighted claim. All yellow marks removed; status approved; paste gate PASS on the body.
- 2026 Section 179 figures checked against IRS Rev. Proc. 2025-32, section 4.24 ($2,560,000 limit, $4,090,000 phase-out, $32,000 SUV cap).


- 2026-12-13: hero line rewritten for O-13 (no longer repeats the title). Was: "First Responder Special: $500 under Factory Invoice on new Ford inventory" Now: "$500 under Factory Invoice for the people who answer the call"
