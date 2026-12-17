# Changelog

Changes to this repo, newest first. One entry per change set so Val and Sean can review them.

## 2026-12-17: Client standards first, per-store CMS rules, sharper previews (PS-17, Sean 12/17)

- Rule (Sean 12/17): every account's read-first standards file (`/mnt/project-files/client-standards/<client>.md`) is read before any work and updated in the same turn when a fact is learned. New `CLAUDE.md` carries it into this repo with the store -> CMS -> standards map; `docs/AGENT_RULES.md` O-14 and `docs/NICKY_PR_GUIDE.md` step 1 say the same. The files stay in the project folder: the repo is public.
- `cms-rules/*.json`: every store names its `standards` file, plus `site` and `phone` where public. Each CMS says whether it `prints_title_h1` (SIP and Logan: unverified, labelled in the preview). O-4 now records DealerOn JSON-LD per store.
- PixelMotion: FAQ schema source is per store (`faq_schema`): RC = PM "FAQ Schema" box, Weekley = our @graph with the box EMPTY (settled 12/17; the old CMS-wide rule told Weekley the opposite). Store-specific `paste_steps` for RC and Weekley. The meta-box step now lists Twitter fields and both images, and the live check views source for them (12/17 Weekley boxes were crossed).
- DealerOn: Moses and Moses Cadillac previews keep JSON-LD (verified live 12/13); McHugh stays "unverified". Dealer.com: `img` noted as unverified.
- `tools/paste_gate.py`: PixelMotion now FAILs `<style>`, `<br>`, more than one line (WARN for reviews created before 2026-11-28, when O-9 started) and anything but exactly one H1. DealerOn FAILs a `<style>` block. All CMSs FAIL a non-JSON-LD `<script>` or more than one FAQPage (O-5). The hero rule is labelled O-13 only, here and in the 12/12 CHANGELOG heading (PS-17 now names the standards rule).
- `tools/review_check.py`: standards record in `meta.json` (`standards.file` + `standards.read`), FAQ source per store, and the meta pack from the standards files (focus keyphrase, meta title under 60, description 140-155, 10-15 keywords, OG title under 65, OG description 120-160, OG image). Missing items FAIL from 2026-12-18 and WARN before; lengths WARN.
- Preview (`review-kit/`): the CMS-saved view shows the CMS-printed H1 (Dealer.com, DealerOn, WordPress, Base44) so a repeated hero is visible, and applies the PM theme default (#333 14px) so missing inline styles show. The rules line names the JSON-LD policy, FAQ source and standards file. The paste panel adds focus keyphrase, OG image, Twitter title and description, keyword count and the standards' length ranges, and its FAQ note follows the store.
- PixelMotion images (Sean 12/17): every picture is an image URL in the HTML. Never use any "Upload image" box (featured, Facebook/OG, Twitter). Paste steps and the panel say so. The meta pack doesn't ask PixelMotion for an OG image, and an empty FB image box is expected, not a fault.
- No review changed status: the same 12 folders fail as before this change (all for pre-existing reasons).

## 2026-12-13: DealerOn image rule (Sean 12/13)

- Rule: every DealerOn blog needs at least one content picture (byline headshots don't count). Every `<img>` needs alt text plus whole-number `width` and `height`, and gets the responsive style `width:100%;max-width:<w>px;height:auto;aspect-ratio:<w>/<h>;object-fit:cover`. DealerOn Media inserts only src and alt (as seen on the live Pathfinder guide), so add the size in Source view.
- `cms-rules/dealeron.json` content_rules.images: hero standard 800x450 (`<slug>-800x450.jpg`); inventory photos 600x450 (width=600 photo URL, Sean 12/13).
- `tools/review_check.py`: FAILs reviews created on or after 2026-12-13 with no content image, or with an image that lacks alt or has a non-numeric width or height. Older reviews get a WARN.
- Cadillac series: premailer had turned the photo size into `width="100%" height="auto"`. It is now 600x450 with the responsive style. A-006 gets the 2026 GMC Sierra 2500 HD photo from the Moses Media library.
- Cadillac series (Sean 11:48 AM): no public "Part N of 4" labels or "Next in the Series" teasers. Links to parts that are not live yet go to live pages instead (vehicle protection, Cadillac inventory). Already-published parts stay linked as "Related".
- WARN only (no picture yet): A-007, A-008, A-065 and the two McHugh November posts.

## 2026-12-13: Moses links, images and authors stay on mosesmeansmore.com (Sean 12/13)

- Rule (Sean, 10:59 AM): Moses AutoMall is one group site for its Cadillac, GM and Nissan stores and their pre-owned cars. Every link, image, author headshot and schema URL lives on www.mosesmeansmore.com. Cadillac colours on Cadillac posts are fine.
- `cms-rules/dealeron.json`: `allowed_link_hosts` = www.mosesmeansmore.com on stores `moses` and `moses-cadillac`. The `moses-cadillac` breadcrumb and headshots now use the group site, and its JSON-LD policy is `in-body` (same DealerOn site as A-006).
- `tools/review_check.py`: FAIL when a store with `allowed_link_hosts` has any other URL host in the body, the JSON-LD or meta.paste.expected_url (schema.org allowed).
- Cadillac series (4 folders): rebuilt for www.mosesmeansmore.com/blog (category Huntington Cadillac Dealer). Links remapped (specials, Cadillac inventory, staff, vehicle-protection, blog). My GM Rewards and the Cadillac tax page have no group page: those links are plain text now, or point at finance.aspx. The package PNGs were never hosted, so each post shows an in-stock vehicle photo from mosesmeansmore.com/inventoryphotos, linked to its VDP (also the facecard and BlogPosting image). The Cadillac sales line 304-782-0993 is kept.
- A-006, A-065, Section 179: brand-site specials links now go to mosesmeansmore.com (inventory by make, or newspecials.html).
- All 8 Moses folders PASS review_check.

## 2026-12-13: Moses Cadillac year-end series, 4 posts (Sean's package, reviewed)

- 4 new review folders for moses-cadillac.com from Sean's Moses_Cadillac_YearEnd_Master_Package_2026 (Drive): `2026-12-13-moses-cadillac-year-end-offers-f19d17`, `2026-12-18-moses-cadillac-us-built-tax-0cc584`, `2026-12-23-moses-cadillac-ownership-value-0a15f7`, `2026-12-30-moses-cadillac-top-in-stock-33dc5c`.
- `cms-rules/dealeron.json`: new store `moses-cadillac` with its own brand (black #111111 and Cadillac red #E5002D from moses-cadillac.com, breadcrumb, headshots). JSON-LD unverified on this rooftop.
- Changes from the package: class CSS inlined (DealerOn keeps inline styles; a style block is not proven), black/gold swapped for the store colours, visible breadcrumb and headshots added, BreadcrumbList added to the JSON-LD. Part 2: "#1 in Luxury" became "4 U.S. plants", the lead now says "Cadillac says...", "real-world" removed (paste gate), and it now notes that some rival luxury SUVs are U.S.-built too.
- All 4 PASS review_check. Images still use UPLOAD_MEDIA_URL until they are uploaded to DealerOn Media.

## 2026-12-13: Moses pages in Moses colours, with visible breadcrumbs (Sean 12/13)

- `cms-rules/dealeron.json` stores.moses: new `brand` block (Moses house style from the live Pathfinder guide: red #C8102E, ink #111111, tints, breadcrumb HTML, staff headshot URLs, off-brand colours, restyle map). `json_ld` moses is now `in-body`: the live A-006 post kept our @graph after the paste (checked 12/13).
- `tools/brand_restyle.py` (new): swaps our old navy palette for the dealer's colours, adds the visible breadcrumb and byline headshots. Changes no words, prices, dates or links.
- `tools/review_check.py`: a store with a `brand` block now FAILS on off-brand colours, a missing primary colour or a missing visible breadcrumb.
- Restyled: `2026-12-14-moses-read-a-special-4c71e2` (A-006, already live: re-paste), `2026-12-01-moses-used-trade-tax-a8fa99` (A-007/A-008), `2026-12-01-moses-year-end-deals-dc0bb4` (A-065), `2026-12-01-moses-section-179-7e8a06`. All PASS review_check.

## 2026-12-13: Gen Ford Ford Final Days offer page (new review, draft)

- `reviews/2026-12-13-genford-final-days-offer-2e64b1/`: new Dealer.com custom specials page, publish target Dec 14, 2026. Four Ford Final Days F-150 cash programs ("up to", select VINs, never summed), links to the First Responder and Section 179 pages, 5 FAQs, one JSON-LD script (AutoDealer, WebPage, FAQPage, BreadcrumbList). Hero line differs from the post title (O-13). Paste panel includes a GBP post; notes.md has Google Ads RSA sets and Fullpath copy.
- `reviews/index.json`: new entry (draft).
- Why: Ford regional "C&I Enhancement - YESE Final Days!" email of 12/9, forwarded by Jim 12/10 (Intake R-044). Amounts verified on Gen Ford's live 2026 F-150 listings 12/13. No APR stated: 0% APR/60 not verified for this region. Co-op check with the Ford rep still open.

## 2026-12-13: Gen Ford First Responder blog 1 re-dated to Dec 13 (paste today)

- `reviews/2026-12-10-genford-first-responder-blog-b9cfea/`: publish date, URL (/december/13/), byline and JSON-LD dates moved from Dec 14 to Dec 13 because Sean wants to paste it today. No other copy changed.
- `reviews/2026-12-15-genford-first-responder-guide-25b833/page.html`: back link to blog 1 now points at the /december/13/ URL.
- Checks: `tools/review_check.py` PASS on both folders.

## 2026-12-13: Moses A-006 refresh, no expired offers

- New review `reviews/2026-12-14-moses-read-a-special-4c71e2/` for the LIVE post https://www.mosesmeansmore.com/blog/black-friday-year-end-nissan-gmc-offers-huntington-wv, which still showed offers that ended Nov 30. Sean chose "refresh in place" 12/13: same URL, new title and body.
- New angle: how to read a Moses special (price lines, $499 doc fee, offers you may qualify for, cash vs APR, end dates). No dated offers, rates or unit prices. Facts checked on newspecials.html 12/13.
- Checks: `tools/review_check.py` PASS (paste gate PASS, dealeron); 390px phone width, no sideways scroll.

## 2026-12-13: Holman year-end Sierra blowout specials page (new review, draft)

- `reviews/2026-12-13-holman-year-end-sierra-blowout-407f1a/`: new Dealer.com custom specials page for Holman Motors Inc. (Batavia, OH), publish target Dec 14, 2026. Hero line differs from the post title (O-13). Sierra 1500 and Sierra HD purchase offers, the $399 Sierra 1500 and $599 2027 Acadia lease specials with full disclaimers, 5 FAQs, one JSON-LD script. Paste panel includes a GBP post; notes.md has Google Ads RSA sets.
- `reviews/index.json`: new entry (draft).
- Why: Art Flores's offer copy of 12/12 (Intake R-048). Purchase-discount end date not given; palette assumed; "priced below GM Employee" co-op wording still open.

## 2026-12-13: Retire 1 review (live pages verified)

- `reviews/2026-12-01-genford-year-end-b61ec4/`: removed. Actions A-043, live at https://www.generationsford.com/blog/2026/december/1/ford-year-end-in-hurricane-wv-roush-trucks-super-duty-and-your-financing-plan.htm
- `reviews/index.json`: 1 entry removed.
- Why: Live URL verified on the Tracker (A-043 VERIFIED LIVE 12/6, title and H1 match). A-080 and A-081 wait until the Gen Ford desk decides on a hero re-paste (PR 26). Git history keeps the folders.

## 2026-12-13: Hero lines rewritten so no Gen Ford or Moses page repeats its title (O-13)

- 7 folders had a hero line that repeated the page title the CMS prints as the H1. Each hero now carries the hook or the offer in new words: `2026-12-01-genford-used-vs-new-1bdf2e`, `2026-12-09-genford-first-responder-offer-2aa45d`, `2026-12-11-genford-section-179-offer-dbc618`, `2026-12-14-genford-section-179-blog-6e8fee`, `2026-12-17-genford-section-179-trucks-00259b`, `2026-12-01-moses-used-trade-tax-a8fa99`, `2026-12-01-moses-year-end-deals-dc0bb4`.
- Only the hero line changed: no price, offer term, date or link changed. The First Responder hero reuses Jim's approved "$500 under Factory Invoice" wording. sha256 updated in each meta.json; old and new hero line recorded in each notes.md.
- Checks: `tools/review_check.py` PASS on all 12 Gen Ford and Moses folders (paste gate PASS, dealer-com / dealeron).
- Still open: pages already live in a CMS keep the old hero until they are re-pasted. CMS paste is not approved by this change.

## 2026-12-12: RC pre-owned P311 price (test PR)

- `reviews/2026-10-12-rc-37658-preowned-752bbb/page.html`: stock P311 (VIN 3GNAXWEG9PS164124, 2023 Chevrolet Equinox RS) RC Price $19,708 to $19,642. That card is the only place this unit's price appears. No JSON-LD offer for this VIN in the body.
- `reviews/2026-10-12-rc-37658-preowned-752bbb/meta.json`: sha256 updated so the review page matches. This folder has no PASTE-BODY markers, so the review page hashes the whole `page.html`.
- `reviews/2026-10-12-rc-37658-preowned-752bbb/notes.md`: dated line for 2026-12-12.
- Why: Sean approved 2026-12-12 as a test of the commit, PR, and GitHub Pages review-link loop. Price from the 12/11 VIN watch digest (VDP RC Price $19,642; Retail $26,850; Doc Fee +$575; Dealer Discount -$7,783; down $66 from $19,708 on 12/10). CMS paste is not approved. Actions row A-033 (Sean 12/13).

## 2026-12-13: Gen Ford First Responder blogs 1 and 2 rewritten for Dealer.com (Sean's yes 12/13)

- `reviews/2026-12-10-genford-first-responder-blog-b9cfea/`: re-dated to Dec 14, 2026 (URL, byline, JSON-LD). New hero line so it no longer repeats the title (O-13). Quick answer with Ends/Covers/Bring, "math on your VIN" box, new H2 on Shelby and Roush, FAQ 3 to 5. Excerpt is now a one-paragraph code paste. Forward link to blog 2 left unlinked until Dec 15 (back-fill step in the paste panel).
- `reviews/2026-12-15-genford-first-responder-guide-25b833/`: new hero (O-13), quick answer, "best for" H2s, model-page links, Shelby/Roush/Raptor section, back link to blog 1, FAQ 3 to 4, Excerpt as a code paste.
- Every offer claim reuses Jim's Dec 11-approved wording. All internal links checked live 12/13 with Firecrawl (200, index,follow). Both folders: review_check PASS, paste gate PASS. Status back to draft for Sean's review.
- Why: the blogs were not in Dealer.com yet, both failed O-13 after 12/12, and blog 1's Dec 12 date had passed. Sean asked for Title (H1) + Excerpt code paste + Body, AI-first, with internal links.

## 2026-12-13: J3 Dec 16 guide, 300+ projects

- `reviews/2026-12-16-j3-shingle-vs-metal-69284e/page.html`: "500+ completed projects" is now "300+" (Jordan, 12/12 4:16 PM: "closer to 300+"). Owens Corning Preferred Contractor confirmed in the same reply, so its two yellow marks are gone. sha256 updated. The j3-callback mark is still open.
## 2026-12-13: Checker accepts both marker styles + per-client CMS profile

- `tools/review_check.py`: accepts the old `<!-- PAGE CONTENT BEGINS/ENDS -->` markers as well as `<!--PASTE-BODY-START/END-->`, so October and November folders don't have to be rewritten. The sha256 rule matches `review-kit/review.js` (new markers: text between them; old markers: whole page.html). New check: the store must be listed in `cms-rules/<cms_rules>.json` `stores`, so a page can't be checked against another client's CMS. JSON-LD notes per store policy (never a fail when JSON-LD is missing).
- `cms-rules/*.json`: every active store listed under its CMS with a `json_ld` policy: genford/holman in-body (Dealer.com), moses/mchugh unverified (DealerOn), rc via-val and weekley in-body (Pixel Motion), kbw in-body, sip and logan unverified (WordPress), j3 none (Base44). Client-to-CMS map confirmed by Sean 12/13: Pixel Motion = RC, Weekley; DealerOn = McHugh, Moses; Dealer.com = Gen Ford, Holman; WordPress = SIP, Logan, KBW; Base44 = J3.
- `docs/NICKY_PR_GUIDE.md`: step 5 explains both marker styles and the store-to-CMS list.
- Why: Nicky's PR #22 failed only on the old markers. Sean 12/13: accept both; CMS rules must be per client.

## 2026-12-12: Nicky's PR guide + review checker

- `docs/NICKY_PR_GUIDE.md`: how Nicky (and Alpha) branch, build or fix a review folder, run the checks, write the PR, and hand off for Sean's merge. Roles, may/needs-Sean/never, names, templates, content rules.
- `tools/review_check.py`: one command per review folder. Checks the four files, meta.json, the folder name, the PASTE-BODY markers, that meta.sha256 matches the body (`--fix-sha` writes it), the reviews/index.json entry, and runs the paste gate with the post title (O-13).
- `docs/AGENT_RULES.md` connector table points to both.
- Existing reviews the checker flags (not changed here): sha256 mismatch on J3 freeze-thaw and shingle-vs-metal (body edited 12/11 without a new hash); 3 October reviews predate the markers; hero repeats on 10 reviews (O-13); open owner claims on J3 Dec 16/21/28.

## 2026-12-12: Hero must not repeat the page title (O-13)

- `tools/paste_gate.py`: new check on every CMS. The first big headline in the body (an `<h2>`, or a p/div/h2 styled 20px or larger) fails when it repeats the page title, in full (80%+ of its words) or up to its colon. Title comes from `--title "..."` or `meta.json` `paste.post_title` beside the file; without one the check is skipped and says so.
- `cms-rules/*.json`: `content_rules.first_headline_must_not_repeat_title: true`; the paste-gate step names the new check.
- `docs/AGENT_RULES.md`: O-13.
- Why: Sean saw the title twice on the live Gen Ford First Responder and Section 179 pages (12/12 Treg pulls): Dealer.com's H1, then our 24px hero line saying the same thing. No H2 copied the H1; the hero did.
- Existing reviews that now fail (copy not changed in this PR): genford used-vs-new, first-responder offer/blog/guide, section-179 offer/blog/trucks, moses used-trade-tax and year-end-deals, kbw part 3.

## 2026-12-11: J3 Dec 11 and Dec 16 guide wording (Alpha, Nicky's fixes via Sean)

Branch `claude/project-thread-fy1ftv`. Two J3 review folders (page.html, meta.json, notes.md).

- Dec 11 freeze-thaw: "our leadership team brings over 15 years of experience." and "we will call you back within 24 hours to schedule a free, no-obligation estimate." Both marks removed (confirmed J3 facts); gate --cms base44 PASS.
- Dec 16 shingle vs metal: labor warranty is 10 years in both places in the page text; warranty marks removed. FAQ and stored files carry no warranty text (JSON-LD is injected by the Base44 hook). Owens Corning, 500+ projects and the "24-hour response guarantee" wording keep their yellow marks.
- Dec 21 and Dec 28 untouched. New SHA-256 for both bodies; folder names keep their old hash prefix so shared links still work.

## 2026-12-12: Retired KBW Part 2 review (Alpha)

Part 2 verified live 12/12 at https://kitchensbywoodys.com/frameless-cabinets-custom-closets-new-year-storage/. Folder and index entry removed per the 12/9 retire rule (git history keeps them). Parts 1 and 3 stay until their bridge back-fills are done.

## 2026-12-10: KBW year-end series final pass (Alpha, Sean approved 12/10)

Branch `kbw-final-pass`. Six KBW review folders (page.html + meta.json), plus reviews/index.json.

- Removed all 18 owner-verify marks (words kept). Six claim types match kitchensbywoodys.com; the 3-6 week bathroom timeline (Parts 3 and 6) is kept and logged as owner-unconfirmed.
- Fixed stale wording: Part 1 "December arriving tomorrow", Part 2 "Coming Dec 4" (now "Also Published Today"), Part 3 Dec 11 to Dec 16, Part 4 Dec 18 to Dec 19, Part 5 "Last week" to "Earlier this week".
- Unlinked the forward bridge links in Parts 3, 4 and 5 (words kept); each meta.json status note holds the exact link to back-fill once the next part is live.
- Added a visible 3-question FAQ (H2 + H3/P, no schema) to each part, using only facts on the KBW site.
- Category is "kitchen remodeling" for all six; new SHA-256 for each body; all six pass tools/paste_gate.py --cms wordpress-divi. Folder names keep their old hash prefix so shared links still work.

## 2026-12-10: RC Featured Vehicles review page (Alpha, for Sean)

Branch `rc-featured-vehicles`. New folder `reviews/2026-12-10-rc-featured-vehicles-f241ef/` (page, paste panel, notes, and `files/` with the JSON-LD for Val and the data and build script for refreshes). Nicky built it 12/9; Alpha re-checked all 16 units live on 12/10 and fixed the used price display, the FAQ format, the FAQ schema placement and the photo claim.

## 2026-12-09: Preview-first layout on every review page (Alpha, for Sean)

Branch `alpha/2026-12-09-preview-first-layout`. Nothing deleted; no review folder changed.

| File | Change |
|---|---|
| `review-kit/review.js` | After load, moves the status, SHA, view switch, Leave notes link, rules note and Review notes into one closed drop-down, "Back-end details (for Sean)", placed below the previews. |
| `review-kit/paste.js` | The Paste panel now goes inside that drop-down (falls back to the old spot if it's missing). |
| `review-kit/review.css` | Desktop and phone previews take the full top of the page. Below 760px only the phone preview shows, full width. |

**Why:** clients open these links; Sean asked for the preview first and the back-end detail tucked away.
**Tested:** headless Chrome at 1440px and 600px on a Gen Ford and a J3 page: previews on top, drop-down closed, paste panel and notes inside it, SHA match, no kit errors.

## 2026-12-09: Gen Ford First Responder (3) and J3 December blogs (4) review pages (Alpha, for Sean)

Branch `alpha/2026-12-09-first-responder-j3`. Nothing deleted. All 7 reviews are status draft; each has one yellow-marked owner claim set, so the paste gate stays FAIL by design until the owners confirm.

| File | Change |
|---|---|
| `reviews/2026-12-09-genford-first-responder-offer-2aa45d/` | Gen Ford First Responder specials subpage (Dealer.com, publish 12/9). `page.html`, `meta.json` with `paste` block and Composer steps, `notes.md`, `index.html`. |
| `reviews/2026-12-10-genford-first-responder-blog-b9cfea/` | Gen Ford blog 1 (publish 12/10), with a Google Business Profile post in the paste block. |
| `reviews/2026-12-15-genford-first-responder-guide-25b833/` | Gen Ford blog 2 (publish 12/15). |
| `reviews/2026-12-11-j3-freeze-thaw-checklist-f7bfda/`, `2026-12-16-j3-shingle-vs-metal-69284e/`, `2026-12-21-j3-siding-winter-c3ab92/`, `2026-12-28-j3-storm-leak-financing-387f11/` | J3 Roofing December articles 1 to 4 (Base44 BlogPost records, proposal for Jordan and Alejandro). Actions A-050 to A-053 move to the packet dates 12/11, 12/16, 12/21, 12/28. |
| `cms-rules/base44.json` | New CMS rule set for Base44 (Vegas Solutions): no H1, script or style; JSON-LD comes from the useBlogSeoAndSchema hook. Not yet verified live. |
| `tools/paste_gate.py` | New `--cms base44`: same as `wordpress-divi` (H1 and `<script>` forbidden) plus `<style>` forbidden. Existing behavior unchanged. |
| `reviews/index.json` | 7 new entries. |

**Content rules met:** no H1 in body; Dealer.com bodies are one line with one JSON-LD @graph (subpage: AutoDealer, WebPage, Offer, FAQPage, BreadcrumbList; blogs: BlogPosting, AutoDealer, FAQPage, BreadcrumbList); FAQs as H3 + P; no unit prices or stock numbers; no hedging words; Gen Ford phone (304) 562-3315 (packet's 877 number not used); no "statutory cap"; J3 tables rebuilt as stacked cards; owner claims wrapped in `<mark data-claim>`.

**Retire rule (Sean, 12/9):** each review folder is removed after its live URL is verified.

**Tested:** paste gate on every body extracted from `page.html`: FAIL only on "N owner-verify claim(s) still open"; PASS with the marks stripped. Every JSON-LD block and `meta.json` parses; SHA-256 of the pasted body matches `meta.json`. Pages load over a local HTTP server (meta.json, page.html, notes.md, cms rules all 200).

## 2026-11-28: Gen Ford Year-End post review page (Alpha, for Sean) — PR #3

Branch `alpha/2026-11-28-genford-year-end`, built on PR #2 (merge #1, then #2, then this). Nothing deleted.

| File | Change |
|---|---|
| `reviews/2026-12-01-genford-year-end-b61ec4/` | New review: `page.html` (Dealer.com body, SHA-256 b61ec4…), `meta.json` with a full `paste` block, `notes.md` with sources and open items, `index.html`. Status: draft. |
| `reviews/index.json` | One new entry for the review above. |

**Content rules met:** no H1 in body (Dealer.com prints the title), FAQs as H3 + P, no unit prices or stock numbers, no hedging words, JSON-LD @graph (BlogPosting, AutoDealer, FAQPage, BreadcrumbList).
**Tested:** headless Chrome: SHA match, Paste panel with 21 copy buttons, no script errors, no sideways scroll at 390px or 900px.

## 2026-11-28: Paste panel on review pages (Alpha, for Sean) — PR #2

Branch `alpha/2026-11-28-paste-panel`, built on top of PR #1 (merge PR #1 first). Nothing deleted.

**Why:** the Drive "Paste Desk" had copy-ready fields but no preview; the repo review pages had preview, rules and feedback but no copy-ready fields. This puts both on one link per post.

| File | Change |
|---|---|
| `review-kit/paste.js` | New. Reads `meta.json` → `paste` and shows, in paste order, each field with a Copy button and a length check (meta title 60, meta description 160, OG 60/160, excerpt 300, image alt 125, GBP 1,500). Copies the body exactly as it sits between the PASTE-BODY markers. FAQ pairs get their own copy buttons. |
| `review-kit/review.js` | One line: loads `paste.js` only when `meta.json` has a `paste` block. Pages without it are unchanged. |
| `cms-rules/*.json` | New `paste_steps` list per CMS (Pixel Motion, DealerOn, Dealer.com). A store can override with `stores.<store>.paste_steps`. |
| `reviews/2026-11-18-mchugh-bf-guide-bd9a68/meta.json` | Example `paste` block (from the 11/18 draft) so the panel can be seen working. That post is still not approved. |

**`meta.json` → `paste` fields (all optional; empty ones are hidden):**
`post_title`, `slug`, `publish_date`, `expected_url`, `category`, `meta_title`, `meta_description`, `meta_keywords`, `og_title`, `og_description`, `excerpt`, `image_alt`, `gbp_post`, `faq` (list of `{q, a}`), `steps` (overrides the CMS steps), `status_note`.

**Tested:** headless Chrome on the McHugh example: panel renders, 9 copy buttons, length checks shown, no script errors.

## 2026-11-28: CMS rules updated to verified live behavior (Alpha, for Sean)

Branch `alpha/2026-11-28-verified-cms-rules`. Nothing here deletes files. Review pages are unchanged.

**Why:** the repo rules (March 2026) disagreed with what we saw on live dealer pages in November.
Evidence is logged in the Carsignment Agency Ops Tracker (Data Pulls P-001 to P-005, Run Log 11/26 to 11/28).

| File | Change | Evidence |
|---|---|---|
| `cms-rules/pixel-motion.json` | H1 now allowed: our content owns the one H1 + breadcrumb (`own_h1: true`). `<br>` flagged. Notes on one-line paste, inline pinning, the FAQ Schema box, cache clear. Added a `verified` block. | RC A-009 (11/27), Weekley A-001 and RC A-010 (P-004) |
| `cms-rules/dealeron.json` | `div` and `h2` no longer forbidden or flagged; H2 scroll bug marked `unverified`. Only `table` is flagged (untested). Added a `verified` block. | Moses post: 58 divs, 139 inline styles, 4 H2 (P-005) |
| `cms-rules/dealer-com.json` | `div` allowed; JSON-LD kept (`strip_json_ld: false`); SmartBlog extra Article schema noted (ticket A-041). Only `table` is flagged. Added a `verified` block. | Holman A-004, Gen Ford A-038 (11/27) |
| `docs/AGENT_RULES.md` | New v3.1 overrides section at the top (O-1 to O-11). v3.0 text kept below for history. | See table in the file |
| `CHANGELOG.md` | New file (this one). | |

**Not changed (on purpose):**
- `review-kit/review.js`: it already reads `render_rules.flag_tags`, `strip_json_ld` and store overrides, so the new values take effect with no code change.
- The compiled app bundle in `assets/` has its own provider list and does not read these JSON files.

**Still unverified (tracked, not assumed):** DealerOn JSON-LD in body, DealerOn tables, the DealerOn H2 scroll behavior, Dealer.com tables.

**Next (not in this change):** move the Paste Desk items (McHugh, Moses AutoMall, Generations Ford, plus GMB posts) into `reviews/`, and archive (not delete) a review once its live URL is on the tracker.

## 2026-11-29 · PR #4 (approved by Sean 11/29; Val reviews after)
- New review page reviews/2026-12-01-genford-used-vs-new-1bdf2e/: Gen Ford Memorial Day page refactored into an evergreen used-vs-new year-end guide (Dealer.com, existing URL kept).
- reviews/index.json entry added. No kit or rule changes.
- Paste gate (approved by Sean 11/29): tools/paste_gate.py; first step added to paste_steps in every cms-rules file; AGENT_RULES O-12. Reason: on 11/29 a full preview document (doctype, head, H1) was handed over in place of the body and Dealer.com's editor rejected it. Nothing was published.
- Gate run on all review pages 11/29: legacy October Pixel Motion pages and the unpasted McHugh tires draft (A-024: 'actually', 'just' x2) fail the hedge-word check. Not retrofitted; fix A-024 before any paste.
- Memorial Day review page: byline set to Jim Rider, Dealer Principal, per Sean 11/29 (matches the 11/23 BF post). SHA updated in meta.json.

## 2026-11-30 · PR #5 (KBW year-end series; for Val's review)
- New client Kitchens By Woody's (Matt Jaquint account, billed under Carsignment).
- cms-rules/wordpress-divi.json: rules checked live 11/30 in wp-admin (Editor login): Custom HTML block, <style> allowed, H1 printed by WordPress, Editor cannot add categories, Rank Math prints #organization sitewide.
- tools/paste_gate.py: new --cms wordpress-divi mode; all CMSs now fail on a REPLACE_WITH_IMAGE token or an open <mark data-claim> owner check; "real estate" no longer counts as a hedge word.
- 6 review pages (Parts 1-6) with Paste panels. Each stays gate-FAIL until the owner confirms the highlighted claims.

## 2026-11-30 · PR #6 (Moses year-end posts + client-tab Apps Script; for Val's review)
- 3 Moses AutoMall review pages (A-065 year-end deals, A-007 used cars + WV/KY/OH trade-in tax, A-008 Section 179 trucks). No offers (all Moses specials ended 11/30). Topics from Treg/Serpstat pulls 11/30. Sonnet fact cross-check + Haiku mechanical check; fixes applied.
- tools/apps-script/ClientTabRules.gs: Sheet rules Sean asked for (time stamps, cancelled clients, "call held" closes a request, client tabs from template, Halsey View client list, dropdown ranges). Installed by Sean in Extensions > Apps Script.
