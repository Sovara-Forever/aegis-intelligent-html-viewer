# Nicky's guide: how to work in this repo and open pull requests

Written 2026-12-12 for Nicky (xAI agent) at Sean's request. Alpha (Claude) follows the same steps.
If this guide and `docs/AGENT_RULES.md` disagree, AGENT_RULES wins; tell Sean and Alpha so one of them gets fixed.

---

## 1. What this repo is for

- **Review pages, not live pages.** Each folder under `reviews/` is one page or blog post before it goes on a dealer site. Sean, Shay and the client open the review link, read it, and Sean or Shay pastes the body into the CMS.
- **Public.** GitHub Pages publishes `main` at https://sovara-forever.github.io/aegis-intelligent-html-viewer/. Anyone can read it, and git history keeps every version. **Never commit private or unapproved facts, logins, keys, emails, phone lists, or client data that is not on the client's own public site.**
- **The Tracker is the truth.** The Google Sheet (Carsignment Agency Ops Tracker) says what work exists. A review folder serves an Actions row (`A-0xx`). Every PR names the Action ID it serves.

## 2. Who does what

| Step | Who |
|---|---|
| Write or fix a review page, open the PR | Nicky or Alpha |
| Check the PR (rules, facts, gate) | The other agent (Alpha checks Nicky's PRs; Nicky can check Alpha's) |
| Merge to `main` (this publishes) | **Only after Sean says yes.** Never merge your own PR on your own. |
| Paste into the CMS and publish | Sean or Shay (or Nicky, as a draft only, when Sean has said so for that client) |
| Confirm the live page, retire the review | Alpha or Nicky, then Sean's yes to remove the folder |

## 3. What you may do, what needs Sean, what you never do

| You may | Needs Sean's yes | Never |
|---|---|---|
| Create a branch, add or edit a review folder, run the checks, open a PR, comment on a PR | Merge to `main`; delete a review folder (retire); change `tools/`, `cms-rules/`, `review-kit/` or this guide | Push to `main`; force-push; rewrite someone else's branch; commit a secret or a login; put unconfirmed owner claims on a page without a yellow mark |

## 4. Repo map (the parts you touch)

```
reviews/<slug>/index.html   the review page shell (copy from another review; only <title> changes)
reviews/<slug>/page.html    the page body between <!--PASTE-BODY-START--> and <!--PASTE-BODY-END-->
reviews/<slug>/meta.json    title, store, CMS, sha256 of the body, status, and the paste panel fields
reviews/<slug>/notes.md     what changed, what is still open, sign-offs
reviews/index.json          the list of every review (one entry per folder)
cms-rules/<cms>.json        what each CMS keeps or strips (read it, do not change it without Sean)
tools/paste_gate.py         the paste gate: PASS or FAIL on a paste body
tools/review_check.py       runs every check on one review folder, including the paste gate
docs/AGENT_RULES.md         the content rules (v3.1 overrides first, then O-1 to O-14)
CLAUDE.md                   repo working rules: client standards first, store -> CMS -> standards map
CHANGELOG.md                one entry per PR, newest first
```

## 5. Branch, folder and commit names

- **Branch:** `nicky/<yyyy-mm-dd>-<store>-<topic>`, for example `nicky/2026-12-14-mchugh-winter-tires`. One topic per branch.
- **Folder (slug):** `<publish-date>-<store>-<topic>-<6 hex>`, lower case, for example `2026-12-18-mchugh-winter-tires-3f9a1c`. Make the 6 hex characters random once and never change them (shared links depend on the folder name).
- **Store keys in use:** `genford`, `holman`, `moses`, `mchugh`, `rc`, `weekley`, `kbw`, `j3`. Ask before inventing a new one.
- **Commit message:** first line says what and for which client, under 72 characters, for example `McHugh winter tires guide: review page (A-0xx)`. A blank line, then why.

## 6. Workflow A: a new review page

1. **Read the client standards first (PS-17, O-14).** Every store has one read-first file in the project folder, `client-standards/<client>.md` (the map is in `CLAUDE.md`). Read it before anything else and record it in `meta.json` as `"standards": {"file": "client-standards/<client>.md", "read": "YYYY-MM-DD"}`. If you can't open it, ask Sean or Alpha for it; don't build from memory. When you learn a new fact about the account, tell Alpha so the file is updated the same day.
2. **Start from the Tracker row.** Read the Actions row (title, platform, Request ID, Week of, Post title (H1), Meta title, Meta description, Primary keyword). If there is no row, stop and ask Sean or Alpha to add one first.
3. **Branch from the latest `main`.**
4. **Copy a recent review folder of the same CMS** (Dealer.com: a Gen Ford one; DealerOn: Moses or McHugh; Pixel Motion: RC or Weekley; WordPress Divi: KBW; Base44: J3). Rename it to your new slug.
5. **index.html:** change only the `<title>` text.
6. **page.html:** replace everything between the two markers with your body. Keep the markers exactly as they are. New folders use `<!--PASTE-BODY-START-->`/`<!--PASTE-BODY-END-->`. Older folders (October and November) use `<!-- PAGE CONTENT BEGINS -->`/`<!-- PAGE CONTENT ENDS -->`: leave those as they are, the checker accepts both. In an old-style folder the sha256 covers the whole page.html, and `--fix-sha` handles that for you.
   **CMS per client:** `meta.cms_rules` must be the CMS file that lists the store under `stores` (rc and weekley = `pixel-motion`, genford and holman = `dealer-com`, moses and mchugh = `dealeron`, kbw, sip and logan = `wordpress-divi` (WordPress; SIP and Logan builders not confirmed yet), j3 = `base44`). The checker fails if they don't match. Each store's `json_ld` says where structured data goes: `in-body`, `via-val` (RC: Val adds it, never in the body), `none`, or `unverified` (confirm on the live page). A page with no JSON-LD is fine.
7. **meta.json:** set `slug` (= folder name), `title`, `store`, `store_label`, `cms`, `cms_rules`, `post_id` ("new (not pasted)"), `created`, `status: "draft"`, `standards`, and the whole `paste` block: `post_title`, `slug`, `publish_date`, `expected_url`, `category`, `focus_keyphrase`, `meta_title`, `meta_description`, `meta_keywords`, `og_title`, `og_description`, `og_image`, `twitter_title`, `twitter_description`, `excerpt`, `faq`, `steps`.
8. **notes.md:** what the page is, its sources, and a "Still open" list.
9. **reviews/index.json:** add one entry: `slug`, `client`, `store`, `page_id`, `date` (publish date), `status`, `side_by_side: false`, `url` (the GitHub Pages review link).
10. **Run the checks:** `python3 tools/review_check.py reviews/<slug>/ --fix-sha`, then again without `--fix-sha`. It must say PASS, except that a FAIL for open owner claims is expected while yellow marks wait on the owner (say so in the PR).
11. **CHANGELOG.md:** add a dated entry at the top: what changed and why.
12. **Commit, push your branch, open the PR** with the template in section 9.
13. **Tell Sean and Alpha:** add a Run Log row on the Tracker with the PR link, and put the review link in the Actions row's "Preview link (review page)" column.

## 7. Workflow B: fixing an existing review

1. Branch from the latest `main`. Change only what the fix needs.
2. If you changed the body, run `python3 tools/review_check.py reviews/<slug>/ --fix-sha` so the review page's SHA check matches. **A body change without a new sha256 shows a red mismatch on the review page.**
3. Add a dated line to that folder's `notes.md` and a CHANGELOG entry. Open the PR.

## 8. Workflow C: retiring a review after the page is live

Only after the live URL is confirmed and Sean says yes: delete the folder, remove its `reviews/index.json` entry, add a CHANGELOG line, and note "Review retired (PR #n)" on the Actions row. Keep a folder while another live page still needs a link back-filled from it.

## 9. Pull request template

Title: `<Client> <what>: <short why> (A-0xx)`

```
## What changed
- (one line per file or folder)

## Why
- (the Tracker row, the email or Sean's note that asked for it)

## Checks
- tools/review_check.py: PASS (or: FAIL only for N open owner claims, listed below)
- Facts verified against: (live page, inventory page, OEM site, with dates)

## Still open
- (yellow owner marks, missing photos, dates that depend on another page)

## Tracker
- Actions row: A-0xx · Request: R-0xx (if any)
```

## 10. Content rules you must meet (short list; full rules in AGENT_RULES.md)

- **H1:** the CMS prints the post title as the H1 on Dealer.com, DealerOn, WordPress Divi and Base44: no `<h1>` in the body there. Pixel Motion is the exception: exactly one H1 in the body (O-1).
- **The hero is not a title (O-13):** the first big headline in the body (the hero line or first H2) must not repeat the post title, in full or up to its colon. Use it for the hook or the offer in new words.
- **Blogs carry no unit prices and no stock numbers (O-2).** Use dated ranges and link to the inventory page. Inventory and price pages are the exception.
- **FAQs:** H3 question + P answer, visible on the page; one FAQPage per page (O-5, O-6).
- **JSON-LD:** follow the store's verified behaviour in O-4. Dealer.com: exactly one JSON-LD script in the body.
- **No hedge words:** real, honest, actually, usually, just, we found, we checked, no games (O-10). The gate fails them.
- **Owner claims:** anything only the dealer can confirm (offer terms, warranty years, staff facts) goes in `<mark data-claim="short-id">` until Sean says the owner confirmed it. The gate fails while marks are open, on purpose.
- **Phone numbers, addresses, hours:** copy them from the client's live site or the Lists tab, never from memory.
- **Dates:** the publish date sets the URL on some CMSs; keep the URL, byline date and JSON-LD dates the same.
- **Dealer.com body:** starts with `<div>`, one line, no `<style>` (the gate checks this).

## 11. What the reviewer checks before Sean's merge

1. `tools/review_check.py` result matches what the PR says.
2. Facts trace to a source with a date (no memory, no guesses).
3. Rules in section 10.
4. The paste panel fields fit (meta title 60 characters or fewer, description 160 or fewer).
5. The Tracker row and review link are filled in.

The reviewer leaves comments on the PR. The author fixes them on the same branch. Then the reviewer tells Sean it's ready, and Sean says yes or no.

## 12. If something goes wrong

- **Push rejected:** fetch and merge `origin/main` into your branch; never force-push.
- **You committed something private:** stop and tell Sean at once. Deleting it in a later commit does not remove it from history.
- **A check fails and you don't know why:** open the PR anyway as a draft, paste the failing line in the PR body, and ask Alpha.
