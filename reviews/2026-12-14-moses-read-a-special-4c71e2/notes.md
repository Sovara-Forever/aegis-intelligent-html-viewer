# Review notes: Moses A-006 refresh

- What: the live Black Friday post (https://www.mosesmeansmore.com/blog/black-friday-year-end-nissan-gmc-offers-huntington-wv) still showed offers that ended Nov 30 (live check 12/13). Sean chose "Refresh it in place" 12/13.
- New angle: how to read a Moses special (price lines, $499 doc fee, offers you may qualify for, cash vs APR, end dates). No dated offers, rates or unit prices, so it does not go stale. Does not compete with A-065 (year-end plan).
- Facts checked live 12/13 on mosesmeansmore.com/newspecials.html: every special shows MSRP, Moses Discount/Savings, factory cash or Purchase Allowance, Documentation Fee +$499, Final/Internet Price, "Add. Offers you may Qualify For" (GM Military Offer, Nissan Military Cash, Nissan College Grad, NMAC bonus/lease cash, GM Financial / Cadillac Financial APR for well-qualified buyers) and "Offer Expires".
- Authors kept from the live post: Trent Thompson, Eric Bodmer; reviewed by Jason Moses.
- Internal links: only pages live 12/13 (A-007/A-008/A-065 are not linked because they are not live yet).
- Tracker: Actions A-006

- 2026-12-13: Restyled to the Moses house style (Sean 12/13: "Notice the red and proper colors of other pages"). Colours from the live Pathfinder guide (#C8102E red, #111111 ink), visible Home > Blog > title breadcrumb added at the top, staff headshots in the byline. Words, prices, dates and links unchanged. tools/brand_restyle.py; sha256 updated.
- 2026-12-13 (Sean 10:59 AM, links stay on mosesmeansmore.com): brand-site specials links (moses-nissan.com, moseshuntingtongm.com, moses-cadillac.com) now point at mosesmeansmore.com (searchnew.aspx?Make=Nissan/GMC/Cadillac or newspecials.html). review_check now fails any other host.
- 2026-12-13 (Sean 11:33 AM, DealerOn image rule): added the 2026 GMC Sierra 2500 HD photo already in the Moses Media library (static/dealer-6200/2026GMCSIERRA2500HD.png) before the first H2, 600x450 with the responsive style, linked to new GMC inventory.
- 2026-12-13 (Sean 11:58 AM): Sierra photo now 600x450.
- 2026-12-13 (Sean 12:10 PM, DealerOn excerpt): lead sentence now opens the body (DealerOn's blog list shows the first body text; there is no excerpt field). Byline/date line follows it; the visible breadcrumb moved to the end of the body (tools/excerpt_first.py).
