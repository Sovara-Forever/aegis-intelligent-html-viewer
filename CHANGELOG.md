# Changelog

Changes to this repo, newest first. One entry per change set so Val and Sean can review them.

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
