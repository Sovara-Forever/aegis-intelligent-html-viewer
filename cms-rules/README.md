# CMS rules (editable)

One JSON file per CMS. Field names match the provider list compiled into the AEGIS app bundle
(`id`, `label`, `cms_notes`, `allowed_tags`, `forbidden_tags`, `h2_float_risk`, `json_ld_in_cms`, ...),
plus a new `render_rules` block used by `review-kit/review.js` to show a "CMS-saved" approximation.

`render_rules` keys:
- `wpautop` (bool): wrap blank-line-separated text in `<p>`, single newlines in text become `<br>`.
- `wptexturize` (list of `{pattern, replace}` regex swaps), e.g. `4x4` -> `4×4`.
- `strip_json_ld` (bool): remove `<script type="application/ld+json">`.
- `strip_css` (list): inline-style properties removed exactly by name (`list-style` does not remove `list-style-type`).
- `keep_css` (list): documentation of what survives.
- `flag_tags` (list): tags shown as warnings in the review.

`stores.<store>` lists every client on that CMS (the review checker fails a review whose store isn't listed in its `cms_rules` file). `stores.<store>.json_ld` = `in-body` | `via-val` | `none` | `unverified`. `stores.<store>.render_rules` overrides the CMS defaults for one store (e.g. RC on Pixel Motion).
Per store also: `standards` (the read-first client standards file in the project folder, PS-17; never copied here), `site`, `phone`, `faq_schema` (`pm-box` | `in-graph`, Pixel Motion), `paste_steps` (store-specific steps shown in the paste panel). Per CMS: `prints_title_h1` (the preview shows meta.paste.post_title as the H1 above the body) and `render_rules.preview_css` (theme defaults the body must override inline).
To add a rule: edit the JSON, commit to main; Pages redeploys. No build step.
The preview is an approximation of the CMS, not the CMS itself. Always confirm on the live page.
