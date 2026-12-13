# Review notes: J3 December blog 2 of 4 (shingle vs metal)

- Date: 2026-12-09 (draft) · Publish target: Wed 12/16/2026 8:00 AM ET
- Status: draft (Alpha-built, proposal for Jordan and Alejandro; not approved)
- Page: J3 Roofing & Contracting, Base44 BlogPost record at /BlogPost?slug=shingle-vs-metal-roofing-huntington-charleston-wv (blog hub not built yet)
- Tracker: Actions A-051 (tracker still shows the old date Dec 11; packet date is now Dec 16)

## Why this post
- Shingle vs. metal comparison for homeowners researching a replacement roof; links to Roofing and Financing.
- Byline: Jordan Anderson, Owner, J3 Roofing & Contracting LLC (WV #WV064662, BBB A+ Accredited)

## Checks
- No H1, no script, no style tag; inline styles only; mobile-first stacked cards (no table); navy and white (the packet names no J3 brand colors)
- Call (304) 397-0550 and /contact CTA; internal links to /roofing /gutters /siding /financing as relevant
- No hedging words (packet's "honest" rewritten); JSON-LD is not in the body: the useBlogSeoAndSchema hook injects it
- Gate (--cms base44): FAIL only on the open owner marks; PASS with the marks stripped

## Sources
- Packet (Google Doc, Section 5): https://docs.google.com/document/d/1Ssj1ipldP1HKHRAUz90gV4tk1XRua1b87x9hdZR49jI/edit
- Brand credentials as listed in the packet: WV #WV064662, BBB A+ (#0282-92032696), Owens Corning Preferred (#246313), 10-year labor warranty (confirmed Dec 11), open 24/7

## Changes
- Dec 11 (Nicky, via Sean): labor warranty is now 10 years in both places it appears in the page text, and its yellow mark is gone. The FAQ (meta.json) and the body carry no warranty text; JSON-LD is injected by the Base44 hook, not stored here. Still marked: 500+ projects (j3-experience), Owens Corning Preferred #246313 (owens-corning), and the "24-hour response guarantee" wording (j3-callback).

## Still open
- **Owner marks (yellow):** Jordan confirms every highlighted claim: 500+ projects (j3-experience), Owens Corning Preferred #246313 (owens-corning), Alison M. BBB quote (bbb-review), Synchrony terms 6-132 months and 0% (synchrony-terms). Confirmed Dec 11, no mark needed: leadership "over 15 years of experience", 10-year labor warranty, call back within 24 hours. Only the marks that appear in this post are in the body.
- Also confirm: the packet's free estimates, insurance claims support, and the j3roofingwv@gmail.com contact (not marked).
- The blog hub (/Blog, /BlogPost, BlogPost entity) is not built on Base44 yet; nothing is pasted until Jordan and Alejandro approve.
- Phase 1, 2 and 4 of the package (layout alignment, SEO hooks, indexing and directory fixes) are not in these reviews.

- Dec 13 (Jordan's 12/12 4:16 PM reply, confirmed in Gmail): "closer to 300+" projects, so 500+ is now 300+; Owens Corning Preferred Contractor confirmed. Both yellow marks removed. Still open: j3-callback (24-hour wording).
