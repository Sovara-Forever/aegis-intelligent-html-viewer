# Review notes: Gen Ford First Responder blog 2

- Date: 2026-12-09 (draft) · Publish target: Tue 12/15/2026
- Status: draft (Alpha-built, waiting on Sean and Jim Rider)
- Page: Generations Ford, Dealer.com SmartBlog, new post (https://www.generationsford.com/blog/2026/december/15/best-new-ford-trucks-suvs-wv-first-responders.htm)
- Tracker: Intake R-010, Actions A-031 parent; new Actions rows to add when Sean approves (subpage + 2 blogs)

## Why this post
- Model-focused year-end guide (F-150, Super Duty, Explorer, Bronco) that routes shoppers to the specials page.

## Checks
- No H1 in body (Dealer.com prints the title), H2 sections, 3 FAQs as H3 + P, one line, one JSON-LD script at the end
- JSON-LD @graph: BlogPosting, AutoDealer, FAQPage, BreadcrumbList (one FAQPage); author Jim Rider, Dealer Principal; publisher = AutoDealer @id
- Dealer.com blog URLs include the day segment; the packet left it out, so the URL and every @id use the day
- No unit prices or stock numbers; the only dollar figures are the $500 offer and the $575 dealer documentation fee
- No hedging words; blue and white only; phone (304) 562-3315 (the packet's 877 number is not used); "statutory cap" not used
- Gate: FAIL only on the open owner marks; PASS with the marks stripped

## Sources
- Ford program terms: fordrecognizesu.com (PGM# 32898, through 1/4/2027)
- haleyford.com corroborates PGM# 32898 and the Jan 4, 2027 end date
- Packet: [Generations_Ford_First_Responder_SEO_Schema_Master.docx](https://drive.google.com/file/d/1cOD_lSKPNofOMYpMIaq9nu3DmUpmq8jh/view)

## Still open
- **Owner marks (yellow, 3 claims):** dealer offer terms and Dec 31 end date (dealer-offer-approved-by-Jim); Ford model exclusion list (ford-exclusions); eligible roles and ID.me documents (idme-eligibility). The gate stays FAIL until Jim confirms and the marks are removed.
- Google Ads campaign is a separate deliverable, not in this review.
- Confirm Co-Op rules with the Ford rep before any "below invoice" ads.
- The packet's phone (877) 403-3892 was not used; (304) 562-3315 was verified on earlier Gen Ford reviews.
- Link target: the First Responder Offer page (Dec 9) must be live before this post publishes. Model pages for F-150, Explorer and Bronco are not linked yet (only New Inventory and Super Duty URLs are verified).
- Packet changes: Bronco Sport described with standard AWD (packet said standard 4x4 for both); Escape not named (confirm it is still in stock before adding); the line about MSRP vs invoice spread was cut as an unsupported claim.

## Dec 11 update: Jim's feedback (via Halsey, Dec 9)
- Wording changed to "$500 under Factory Invoice" everywhere, including meta, JSON-LD and the blog slug (not yet published, so no redirect needed).
- Dealer offer has no vehicle exceptions: in-stock Shelby and Roush vehicles are now named as included, in the visible FAQ, the JSON-LD FAQ and the disclaimer.
- New yellow mark `shelby-roush-package-pricing`: Jim wrote the offer is "$500 off the invoice as well as any other factory incentives, plus the price of the Shelby or Roush package". Our reading: invoice minus $500, minus factory incentives, plus the package price. Jim confirms this reading before paste.
- Ford's OEM exclusions (Raptor, Dark Horse, GTD, Stroppe) stay. They are Ford's program terms, not ours, and the copy says they only limit Ford's cash reward.
- Co-Op flag: "under invoice" in paid ads may conflict with Ford co-op (FDAF) ad rules. Check with the Ford rep before using this wording in Google Ads; the website copy is unaffected.

## Dec 11 sign-off
- Sean confirmed Jim approved every highlighted claim. All yellow marks removed; status approved; paste gate PASS on the body.
- 2026 Section 179 figures checked against IRS Rev. Proc. 2025-32, section 4.24 ($2,560,000 limit, $4,090,000 phase-out, $32,000 SUV cap).

## Dec 13 rewrite (Alpha, Sean's yes 12/13)
- O-13 fix: hero line is now "Four Fords built for shift work, snow, and gear".
- AI-first structure: 'quick answer' paragraph plus three tick lines, 'best for' H2s, new H2s on Shelby/Roush/Raptor and on how the savings work.
- Links checked live 12/13: F-150, Super Duty, trucks, Explorer, SUVs, Bronco, Bronco Sport model pages; Oct 14 Roush vs Shelby vs Raptor post; back link to blog 1 (Dec 14 URL).
- FAQ 3 to 4: added 'Can I combine the dealer offer with Ford's reward?' from approved stacking wording.
- Excerpt is now a one-paragraph code paste (<p>).
