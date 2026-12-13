#!/usr/bin/env python3
# Restyle a review's paste body to the dealer's own brand, from cms-rules/<cms>.json stores.<store>.brand.
#   python3 tools/brand_restyle.py reviews/<slug>/            -> rewrites page.html, then run review_check --fix-sha
# What it does (only inside <!--PASTE-BODY-START--> ... <!--PASTE-BODY-END-->):
#   1. swaps every colour in brand.restyle_map (case-insensitive), so our old palette becomes the dealer's;
#   3. adds staff headshots (brand.headshots) to the byline, like the dealer's own posts;
#   2. adds the dealer's visible breadcrumb (brand.breadcrumb_html, {title} = meta.paste.post_title) at the
#      end of the body, before the JSON-LD, when the body has no aria-label="Breadcrumb" yet (excerpt-first:
#      run tools/excerpt_first.py too).
# It changes no words, prices, dates or links. Why (Sean 12/13): "In addition to the Per CMS rules, the
# dealer's own schema, colour and more are needed", and breadcrumbs must be visible for people and crawlers.
import html, json, os, re, sys

if len(sys.argv) < 2:
    sys.exit('usage: brand_restyle.py reviews/<slug>/')
folder = sys.argv[1].rstrip('/')
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta = json.load(open(os.path.join(folder, 'meta.json'), encoding='utf-8'))
cms = json.load(open(os.path.join(root, 'cms-rules', meta['cms_rules'] + '.json'), encoding='utf-8'))
brand = ((cms.get('stores') or {}).get(meta.get('store')) or {}).get('brand')
if not brand:
    sys.exit('no brand block for store "%s" in cms-rules/%s.json' % (meta.get('store'), meta['cms_rules']))

path = os.path.join(folder, 'page.html')
raw = open(path, encoding='utf-8').read()
m = re.search(r'(<!--PASTE-BODY-START-->)([\s\S]*?)(<!--PASTE-BODY-END-->)', raw)
if not m:
    sys.exit('page.html has no <!--PASTE-BODY-START/END--> markers')
body = m.group(2)
swaps = 0
for old, new in (brand.get('restyle_map') or {}).items():
    body, n = re.subn(re.escape(old), new, body, flags=re.I)
    swaps += n

added = False
if brand.get('breadcrumb_required') and 'aria-label="Breadcrumb"' not in body:
    title = html.escape((meta.get('paste') or {}).get('post_title') or meta.get('title') or '', quote=False)
    crumb = brand['breadcrumb_html'].replace('{title}', title)
    # DealerOn excerpt-first (Sean 12/13): the blog list shows the first body text, so the crumb goes at the
    # end of the body, just before the JSON-LD (DealerOn prints its own Blog / category crumb above the title)
    crumb = crumb.replace('margin:0 0 14px 0', 'margin:24px 0 0 0')
    j = body.find('<script type="application/ld+json">')
    j = j if j >= 0 else len(body)
    body = body[:j] + crumb + body[j:]
    added = True

# 3. staff headshots in the byline (the div that holds "Written by"), in the order the names appear there
faces = 0
heads = brand.get('headshots') or {}
if heads and brand.get('headshot_html') and 'loading="lazy"' not in body.split('Written by')[0][-2000:]:
    b = re.search(r'<div[^>]*>(?:(?!<div).)*?Written by[\s\S]*?</div>', body)
    if b:
        found = sorted((b.group(0).find(n), n) for n in heads if n in b.group(0))
        imgs = ''.join(brand['headshot_html'].format(src=heads[n], name=n,
                       ring=brand.get('ink', '#111111') if n == 'Jason Moses' else brand.get('primary', '#111111'))
                       for _, n in found)
        if imgs:
            o = re.match(r'<div[^>]*>', b.group(0)).end()
            body = body[:b.start() + o] + imgs + '<br>' + body[b.start() + o:]
            faces = len(found)

open(path, 'w', encoding='utf-8').write(raw[:m.start(2)] + body + raw[m.end(2):])
print('%s: %d colour swaps, breadcrumb %s, %d headshots' % (os.path.basename(folder), swaps, 'added' if added else 'already there', faces))
