# Changelog

Changes to this repo, newest first. One entry per change set so Val and Sean can review them.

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
