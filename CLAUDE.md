# CLAUDE.md: how agents work in this repo

Read this before any change here. Order of authority: Sean in the thread > this file > `docs/AGENT_RULES.md` (v3.1 overrides first) > `docs/NICKY_PR_GUIDE.md`.
This repo is **public** (GitHub Pages publishes `main`). Never commit logins, private contacts, email addresses, unapproved copy, or anything that is not already on the client's own public site.

## 1. Client standards come first (PS-17, Sean 12/17)

Every account has ONE read-first standards file in the project folder (not in this repo):
`/mnt/project-files/client-standards/<client>.md`, index `client-standards/README.md`.

1. **Before any work for a store** (new review, fix, rebuild, live check): read that store's standards file and review it. It wins over generic CMS rules where they differ; gaps in it stay `[UNVERIFIED]`, never guessed.
2. **Record the read:** every review's `meta.json` carries `"standards": {"file": "client-standards/<client>.md", "read": "YYYY-MM-DD"}`. `tools/review_check.py` FAILs a review created on or after 2026-12-18 without it (WARN before).
3. **Update in the same turn:** whenever a fact about the account is learned, pulled or cached while working here (live check, Treg pull, dealer answer, CMS behaviour), write it into the standards file in the same turn. If the fact is a CMS behaviour for that store (what it keeps or strips, FAQ source, JSON-LD), also update `cms-rules/<cms>.json` in this repo, in the same PR.
4. **Never copy the standards file into this repo.** It holds private contacts and logins. Point to it by path only (`stores.<store>.standards` in `cms-rules/`).
5. No access to the project folder (for example an outside agent)? Ask Sean or Alpha for that account's standards before starting. Don't build from memory.

## 2. Store -> CMS -> standards map

| Store key | Client | CMS rules file | Standards file |
|---|---|---|---|
| `weekley` | Weekley CDJR | `pixel-motion` | `weekley-cdjr.md` |
| `rc` | RC CDJR | `pixel-motion` | `rc-cdjr.md` |
| `genford` | Generations Ford | `dealer-com` | `generations-ford.md` |
| `holman` | Holman GMC | `dealer-com` | `holman-gmc.md` |
| `moses`, `moses-cadillac` | Moses AutoMall | `dealeron` | `moses-automall.md` |
| `mchugh` | McHugh CDJR | `dealeron` | `mchugh-cdjr.md` |
| `kbw` | Kitchens By Woody's | `wordpress-divi` | `kitchens-by-woodys.md` |
| `sip` | SIP Downtown Brasserie | `wordpress-divi` (builder unconfirmed) | `sip.md` |
| `logan` | Logan Corp | `wordpress-divi` (builder unconfirmed) | `logan-corp.md` |
| `j3` | J3 Roofing | `base44` | `j3-roofing.md` |

J Turner (ads only) and Northside (prospect) have no site work here. A new store gets its standards file first, then a `stores.<key>` entry with `standards`, then reviews.

## 3. What each CMS needs (short; the JSON files are the source)

- **PixelMotion** (`pixel-motion.json`): our body owns exactly one H1 + visible breadcrumb; ONE line, no `<br>`, no `<style>`; inline color/size/weight/line-height on every text element (theme forces div/p/li to #333 14px); publish date sets `/YYYY/MM/DD/`; pictures go ONLY in the HTML, never in any "Upload image" box (featured, Facebook, Twitter; Sean 12/17); PM Clear Cache. FAQ schema source is per store: RC = PM "FAQ Schema" box (our JSON-LD is stripped, Val adds schema); Weekley = FAQPage in our @graph, box EMPTY.
- **Dealer.com** (`dealer-com.json`): the CMS prints the title as H1, body starts at H2; one `<div>`, one line, exactly one JSON-LD script; paste into Desktop AND Mobile fields; SmartBlog adds its own Article schema (A-041).
- **DealerOn** (`dealeron.json`): title prints as H1, body starts at H2; inline styles only (no `<style>` block); HTML/source view; every blog has a content image with alt + pixel width/height; Moses: links, images and schema only on www.mosesmeansmore.com, house colours + breadcrumb; McHugh JSON-LD survival unverified.
- **WordPress / Divi** (`wordpress-divi.json`): title prints as H1; one Custom HTML block; `<style>` block allowed for KBW (Editor has no site CSS); Rank Math snippet for meta. SIP and Logan: confirm the builder on the first job.
- **Base44** (`base44.json`, J3): no H1, no script, no style tag; Vegas builds from the preview HTML.

## 4. Checks before every commit that touches a review

```
python3 tools/review_check.py reviews/<slug>/ --fix-sha   # after a deliberate body change
python3 tools/review_check.py reviews/<slug>/              # must say PASS
```
It runs `tools/paste_gate.py` with the store's CMS, the store's JSON-LD and FAQ policy, brand and link-host rules, the standards record and the meta pack (focus keyphrase, meta title under 60, description 140-155, 10-15 keywords, OG title under 65, OG description 120-160, OG image except on PixelMotion).
The review page (`review-kit/`) shows the CMS-saved approximation: CMS-printed H1, theme defaults, stripped JSON-LD or CSS per store, and the paste panel with every meta box. It is an approximation: confirm on the live page, then log the result in the standards file.

## 5. Workflow and PRs

Branch, add or fix the review folder, run the checks, add a CHANGELOG entry, open a PR. Merge only after Sean's yes. Changes to `tools/`, `cms-rules/`, `review-kit/` or this file need Sean's review. Step gates (discovery, structure, verification, creation, placement) stop for Sean's go at each step.
