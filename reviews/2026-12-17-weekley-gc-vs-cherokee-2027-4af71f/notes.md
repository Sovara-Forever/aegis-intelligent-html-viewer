# Review notes: Weekley 2027 Grand Cherokee vs Cherokee hub

- Date: 2026-12-17 (rebuild on the 2027 slug)
- Status: tested (Playwright at 344, 390, 673, 1280: no sideways scroll, 1 H1, 0 gray theme text, JSON-LD parses)
- Live: https://www.weekleychryslerdodgejeep.com/2027-jeep-grand-cherokee-vs-cherokee-comparison/

## What changed since the first paste
- Schema @ids, WebPage url and breadcrumb now point to the 2027 slug Sean set on 12/17.
- SEO fields v2 from Treg keyword data (see meta.json).

## Live check 12/17
- Passing: our section renders, 1 H1, 0 stray br, JSON-LD parses, canonical = 2027 URL.
- Not yet: SEO title, meta description and og:title still show the 2026 text; no og:image.
- Old /2026-jeep-grand-cherokee-vs-cherokee-comparison/ redirects to the homepage (soft 404). Needs a 301 to the 2027 URL; request drafted to PixelMotion support for Sean to send.

## Open
- Point the June 2026/06/30 comparison blog at this hub.
- Refresh the 2026 Grand Cherokee and Cherokee model pages to 2027.
