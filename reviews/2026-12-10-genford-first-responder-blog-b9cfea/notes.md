# Review notes: Gen Ford First Responder blog 1

- Date: 2026-12-09 (draft) · Publish target: Thu 12/10/2026
- Status: draft (Alpha-built, waiting on Sean and Jim Rider)
- Page: Generations Ford, Dealer.com SmartBlog, new post (https://www.generationsford.com/blog/2026/december/10/wv-first-responder-500-under-factory-invoice.htm)
- Tracker: Intake R-010, Actions A-031 parent; new Actions rows to add when Sean approves (subpage + 2 blogs)

## Why this post
- Explains the dealer-funded offer and how Ford's separate OEM program stacks; the Specials page is the conversion target.
- A Google Business Profile post is in the paste panel (under 1,500 characters, ends with the specials URL).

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
- Google Business Profile post: post on the publish date; it names only "$500 under Factory Invoice".

## Dec 11 update: Jim's feedback (via Halsey, Dec 9)
- Wording changed to "$500 under Factory Invoice" everywhere, including meta, JSON-LD and the blog slug (not yet published, so no redirect needed).
- Dealer offer has no vehicle exceptions: in-stock Shelby and Roush vehicles are now named as included, in the visible FAQ, the JSON-LD FAQ and the disclaimer.
- New yellow mark `shelby-roush-package-pricing`: Jim wrote the offer is "$500 off the invoice as well as any other factory incentives, plus the price of the Shelby or Roush package". Our reading: invoice minus $500, minus factory incentives, plus the package price. Jim confirms this reading before paste.
- Ford's OEM exclusions (Raptor, Dark Horse, GTD, Stroppe) stay. They are Ford's program terms, not ours, and the copy says they only limit Ford's cash reward.
- Co-Op flag: "under invoice" in paid ads may conflict with Ford co-op (FDAF) ad rules. Check with the Ford rep before using this wording in Google Ads; the website copy is unaffected.

## Dec 11 sign-off
- Sean confirmed Jim approved every highlighted claim. All yellow marks removed; status approved; paste gate PASS on the body.
- 2026 Section 179 figures checked against IRS Rev. Proc. 2025-32, section 4.24 ($2,560,000 limit, $4,090,000 phase-out, $32,000 SUV cap).

## Dec 11: re-dated
- Publish moved to Sat Dec 12, 2026 (URL /2026/december/12/, byline and JSON-LD dates updated).

## Dec 13 rewrite (Alpha, Sean's yes 12/13)
- Re-dated to Mon Dec 14, 2026 [ASSUMED publish day]: URL /2026/december/14/, byline, disclaimer and JSON-LD dates match.
- O-13 fix: hero line is now "You answer the call. We put the invoice on the table." (no longer repeats the title).
- AI-first structure: question H2s, a 'quick answer' paragraph with Ends/Covers/Bring, a 'math on your VIN' box, new H2 'Are Shelby and Roush vehicles included?'. Every offer claim reuses Jim's Dec 11-approved wording.
- FAQ 3 to 5 (visible H3 + P and FAQPage match): added end date and ID.me questions, built only from approved facts.
- Internal links checked live 12/13 (Firecrawl, 200, index,follow): offer page, new inventory, F-150, Super Duty, Explorer, Bronco, Bronco Sport, Roush dealer page, Oct 14 Roush vs Shelby vs Raptor post.
- Forward link to blog 2 left unlinked until Dec 15 (back-fill step in the paste panel).
- Excerpt is now a one-paragraph code paste (<p>) for the Dealer.com Excerpt field.
- Buttons 16px with 13px padding for thumb taps; cards wrap at 240px for the 390px phone view.
- Related reading block for the live offer page (paste at the bottom of its content after Dec 15): <div style="border-top:1px solid #dfe3ea;margin:24px 0 0;padding:14px 0 0;"><p style="margin:0 0 8px;font-weight:800;color:#003478;">Related reading</p><p style="margin:0 0 6px;"><a href="https://www.generationsford.com/blog/2026/december/13/wv-first-responder-500-under-factory-invoice.htm" style="color:#003478;font-weight:700;text-decoration:underline;">How West Virginia First Responders Can Save $500 Under Factory Invoice Before Year-End</a></p><p style="margin:0;"><a href="https://www.generationsford.com/blog/2026/december/15/best-new-ford-trucks-suvs-wv-first-responders.htm" style="color:#003478;font-weight:700;text-decoration:underline;">Top New Ford Trucks &amp; SUVs for WV First Responders</a></p></div>
