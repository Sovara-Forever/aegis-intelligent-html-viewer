# Review check: run on a review folder before every commit that touches it.
# Usage: python3 tools/review_check.py reviews/<slug>/            -> PASS or FAIL list (exit 1 on FAIL)
#        python3 tools/review_check.py reviews/<slug>/ --fix-sha  -> also writes the correct sha256 into meta.json
# Checks: the four files exist; meta.json parses and its slug matches the folder; page.html has the
# paste-body markers, new style <!--PASTE-BODY-START/END--> or old style <!-- PAGE CONTENT BEGINS/ENDS -->;
# meta.sha256 = what review-kit/review.js verifies (text between new-style markers, else the whole page.html);
# the store is listed in cms-rules/<meta.cms_rules>.json "stores" (per-client CMS lock) and its json_ld policy is respected;
# reviews/index.json lists the slug; then runs tools/paste_gate.py on the paste body with the CMS from meta.cms_rules
# and the title from meta.paste.post_title (so the hero-repeats-title rule O-13 is checked too).
# Client standards (PS-17, Sean 12/17): every store names its read-first file (cms-rules stores.<store>.standards, a path in
# the project folder /mnt/project-files/, never copied into this public repo). meta.standards = {"file": ..., "read": "YYYY-MM-DD"}
# records that it was read; FAIL from 2026-12-18 (WARN before). If the project folder is mounted (or CLIENT_STANDARDS_DIR
# is set), the file must exist there.
# FAQ source (O-5): stores.<store>.faq_schema "pm-box" = FAQPage only from the PM box; "in-graph" = only our @graph, box empty.
# Meta pack (client standards, every package): focus keyphrase, meta title under 60, description 140-155, 10-15 comma keywords,
# OG title under 65, OG description 120-160, OG image (not on PixelMotion: images only in the HTML, Sean 12/17). Missing fields FAIL from 2026-12-18; lengths and counts WARN.
import sys, os, re, json, hashlib, subprocess, tempfile

args = sys.argv[1:]
fix = '--fix-sha' in args
args = [a for a in args if a != '--fix-sha']
if not args:
    print(__doc__ or 'usage: python3 tools/review_check.py reviews/<slug>/ [--fix-sha]'); sys.exit(2)
folder = args[0].rstrip('/')
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = os.path.basename(folder)
errs = []

for f in ['index.html', 'page.html', 'meta.json', 'notes.md']:
    if not os.path.exists(os.path.join(folder, f)): errs.append('missing ' + f)
if errs:
    print('FAIL: ' + '; '.join(errs)); sys.exit(1)

try:
    meta = json.load(open(os.path.join(folder, 'meta.json')))
except Exception as e:
    print('FAIL: meta.json does not parse (%s)' % e); sys.exit(1)
if meta.get('slug') != slug: errs.append('meta.slug "%s" is not the folder name "%s"' % (meta.get('slug'), slug))
if not re.match(r'^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*-[0-9a-f]{6}$', slug):
    errs.append('folder name must be <publish-date>-<store>-<topic>-<6 hex>, lower case')
for k in ['title', 'store', 'store_label', 'cms', 'cms_rules', 'status', 'created']:
    if not meta.get(k): errs.append('meta.%s is empty' % k)
if meta.get('status') not in ('draft', 'tested', 'approved'): errs.append('meta.status must be draft, tested or approved')

raw = open(os.path.join(folder, 'page.html'), encoding='utf-8', newline='').read()  # raw bytes, as review.js hashes them
# Two marker styles are accepted (Sean 12/13): new <!--PASTE-BODY-START/END--> and old <!-- PAGE CONTENT BEGINS/ENDS -->.
# The sha256 follows review-kit/review.js exactly: text between new-style markers, otherwise the whole page.html.
m = re.search(r'<!--PASTE-BODY-START-->([\s\S]*?)<!--PASTE-BODY-END-->', raw)
old = re.search(r'<!--\s*PAGE CONTENT BEGINS\s*-->([\s\S]*?)<!--\s*PAGE CONTENT ENDS\s*-->', raw)
if m:
    body, hashed = m.group(1), m.group(1)
elif old:
    body, hashed = old.group(1), raw
else:
    errs.append('page.html has no paste-body markers (<!--PASTE-BODY-START--> ... <!--PASTE-BODY-END-->, or old style <!-- PAGE CONTENT BEGINS --> ... <!-- PAGE CONTENT ENDS -->)')
    body, hashed = raw, raw
sha = hashlib.sha256(hashed.encode('utf-8')).hexdigest()
if (meta.get('sha256') or '').lower() != sha:
    if fix:
        meta['sha256'] = sha
        with open(os.path.join(folder, 'meta.json'), 'w', encoding='utf-8') as fh:
            json.dump(meta, fh, indent=1, ensure_ascii=False); fh.write('\n')
        print('sha256 updated in meta.json')
    else:
        errs.append('meta.sha256 does not match the paste body (run again with --fix-sha after a deliberate body change)')

# Per-client CMS profile: the store must be listed in the CMS file its meta names, so an RC page can never be
# checked against DealerOn rules by mistake. json_ld policy per store: in-body | via-val | none | unverified.
notes = []
cms_file = os.path.join(root, 'cms-rules', (meta.get('cms_rules') or '') + '.json')
store = meta.get('store')
try:
    cms = json.load(open(cms_file, encoding='utf-8'))
    stores = cms.get('stores') or {}
    if store not in stores:
        home = []
        for fn in sorted(os.listdir(os.path.join(root, 'cms-rules'))):
            if fn.endswith('.json'):
                try:
                    if store in (json.load(open(os.path.join(root, 'cms-rules', fn), encoding='utf-8')).get('stores') or {}): home.append(fn[:-5])
                except Exception: pass
        errs.append('store "%s" is not listed in cms-rules/%s.json%s' % (store, meta.get('cms_rules'),
                    (' (it is listed under: %s, so meta.cms_rules is wrong)' % ', '.join(home)) if home else ' (add it to the right CMS file first)'))
    else:
        policy = stores[store].get('json_ld', 'unverified')
        has_ld = 'application/ld+json' in body.lower()
        if has_ld and policy in ('via-val', 'none'):
            notes.append('WARN: body has JSON-LD but %s is "%s": it will not survive the paste%s' % (store, policy, ' (send it to Val)' if policy == 'via-val' else ''))
        elif has_ld and policy == 'unverified':
            notes.append('NOTE: JSON-LD kept by this CMS is unverified for %s: confirm on the live page' % store)
        elif not has_ld:
            notes.append('NOTE: no JSON-LD in the body (fine; policy for %s: %s)' % (store, policy))
        # Client standards (PS-17): the store's read-first file must be named in cms-rules and recorded as read in meta.json.
        std = stores[store].get('standards')
        created = meta.get('created') or ''
        strict = created >= '2026-12-18'
        if not std:
            errs.append('standards: cms-rules/%s.json stores.%s has no "standards" file (add client-standards/<client>.md)' % (meta.get('cms_rules'), store))
        else:
            ms = meta.get('standards') or {}
            prob = None
            if not ms: prob = 'meta.standards is missing: read %s first, then record {"file": "%s", "read": "YYYY-MM-DD"}' % (std, std)
            elif ms.get('file') != std: prob = 'meta.standards.file is "%s" but this store\'s file is %s' % (ms.get('file'), std)
            elif not re.match(r'^\d{4}-\d{2}-\d{2}$', ms.get('read') or ''): prob = 'meta.standards.read must be the date the file was read (YYYY-MM-DD)'
            if prob: (errs if strict else notes).append(('standards: ' if strict else 'WARN (older review, standards rule from 2026-12-18): ') + prob)
            sd = os.environ.get('CLIENT_STANDARDS_DIR') or ('/mnt/project-files' if os.path.isdir('/mnt/project-files/client-standards') else '')
            if sd:
                fp = os.path.join(sd, std) if not os.environ.get('CLIENT_STANDARDS_DIR') else os.path.join(sd, os.path.basename(std))
                if not os.path.exists(fp): errs.append('standards: %s not found at %s' % (std, fp))
        # FAQ source (O-5): one FAQPage per page, from the place this store uses.
        faq_src = stores[store].get('faq_schema')
        n_faq = len(re.findall(r'"@type"\s*:\s*(?:\[[^\]]*)?"faqpage"', body.lower()))
        if faq_src == 'pm-box' and n_faq:
            if policy == 'in-body': errs.append('faq: %s takes FAQPage from the PM "FAQ Schema" box; remove FAQPage from the body JSON-LD' % store)
            else: notes.append('WARN: FAQPage in the body, but %s uses the PM "FAQ Schema" box (the body JSON-LD is stripped anyway)' % store)
        if faq_src == 'in-graph' and n_faq:
            notes.append('NOTE: FAQPage is in our @graph for %s: leave the PM "FAQ Schema" box EMPTY' % store)
        # Meta pack (client standards): every package ships all of it.
        pk = meta.get('paste')
        if pk is not None and created >= '2026-12-17':
            need = ['focus_keyphrase', 'meta_title', 'meta_description', 'meta_keywords', 'og_title', 'og_description', 'og_image']
            # PixelMotion (Sean 12/17): pictures live only in the HTML; no Upload image box, so no OG image to supply.
            if ((cms.get('content_rules') or {}).get('images') or {}).get('html_only'): need.remove('og_image')
            miss = [k for k in need if not (pk.get(k) or '').strip()]
            if miss: (errs if strict else notes).append(('meta pack: ' if strict else 'WARN (meta pack FAILs from 2026-12-18): ') + 'missing paste.' + ', paste.'.join(miss))
            lw = []
            L = lambda k: len((pk.get(k) or '').strip())
            if L('meta_title') >= 60: lw.append('meta_title %d, must be under 60' % L('meta_title'))
            if L('meta_description') and not 140 <= L('meta_description') <= 155: lw.append('meta_description %d not 140-155' % L('meta_description'))
            if L('og_title') >= 65: lw.append('og_title %d, must be under 65' % L('og_title'))
            if L('og_description') and not 120 <= L('og_description') <= 160: lw.append('og_description %d not 120-160' % L('og_description'))
            nk = len([k for k in (pk.get('meta_keywords') or '').split(',') if k.strip()])
            if nk and not 10 <= nk <= 15: lw.append('%d meta keywords, not 10-15' % nk)
            if lw: notes.append('WARN meta pack: ' + '; '.join(lw))
        # Dealer brand (Sean 12/13): the page must use the dealer's own colours and show a visible breadcrumb.
        brand = stores[store].get('brand')
        if brand:
            low = body.lower()
            off = sorted({c for c in brand.get('off_brand', []) if c.lower() in low})
            if off:
                errs.append('brand: off-brand colours for %s: %s (run tools/brand_restyle.py)' % (store, ', '.join(off)))
            if brand.get('primary') and brand['primary'].lower() not in low:
                errs.append('brand: %s primary colour %s is not used' % (store, brand['primary']))
            if brand.get('breadcrumb_required') and 'aria-label="breadcrumb"' not in low:
                errs.append('brand: no visible breadcrumb (aria-label="Breadcrumb") for %s' % store)
        # Link hosts (Sean 12/13, Moses): every link, image, author and schema URL must live on the store's own site.
        allowed = stores[store].get('allowed_link_hosts')
        if allowed:
            ok = {h.lower() for h in allowed} | {'schema.org', 'www.schema.org'}
            urls = re.findall(r'https?://[^\s"\'<>)\\]+', body) + [(meta.get('paste') or {}).get('expected_url') or '']
            bad = {}
            for u in urls:
                h = re.sub(r'^https?://', '', u).split('/')[0].split('?')[0].split('#')[0].lower()
                if h and h not in ok:
                    bad.setdefault(h, 0); bad[h] += 1
            if bad:
                errs.append('hosts: %s allows only %s; found %s' % (store, ', '.join(allowed),
                            ', '.join('%s (%d)' % kv for kv in sorted(bad.items()))))
        # Images (Sean 12/13, DealerOn): at least one picture, and every <img> has alt plus whole-number width and height.
        img_rule = (cms.get('content_rules') or {}).get('images')
        if img_rule:
            probs = []
            imgs = re.findall(r'<img\b[^>]*>', body, re.I)
            attr = lambda tag, a: (re.search(r'\s%s\s*=\s*"([^"]*)"' % a, tag, re.I) or [None, None])[1]
            content = [t for t in imgs if attr(t, 'width') != '52']
            if len(content) < img_rule.get('min_content_images', 0):
                probs.append('no content image (byline headshots do not count)')
            for t in imgs:
                name = (attr(t, 'src') or '?').split('?')[0].rsplit('/', 1)[-1]
                if not (attr(t, 'alt') or '').strip():
                    probs.append('%s has no alt text' % name)
                for a in ('width', 'height'):
                    v = attr(t, a)
                    if not (v or '').isdigit():
                        probs.append('%s %s is "%s", not a pixel number' % (name, a, v if v is not None else 'missing'))
            if probs:
                msg = 'images: ' + '; '.join(probs)
                if (meta.get('created') or '') >= img_rule.get('enforced_from', ''):
                    errs.append(msg)
                else:
                    notes.append('WARN (older review, rule from %s): %s' % (img_rule.get('enforced_from'), msg))
except FileNotFoundError:
    errs.append('cms-rules/%s.json does not exist (meta.cms_rules)' % meta.get('cms_rules'))
except Exception as e:
    errs.append('cms-rules file does not parse (%s)' % e)

try:
    idx = json.load(open(os.path.join(root, 'reviews', 'index.json')))
    if slug not in [r.get('slug') for r in idx.get('reviews', [])]: errs.append('reviews/index.json has no entry for ' + slug)
except Exception as e:
    errs.append('reviews/index.json does not parse (%s)' % e)

with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as tf:
    tf.write(body); tmp = tf.name
cmd = [sys.executable, os.path.join(root, 'tools', 'paste_gate.py'), tmp, '--cms', meta.get('cms_rules') or 'dealer-com']
if meta.get('created'): cmd += ['--created', meta['created']]
title = (meta.get('paste') or {}).get('post_title')
if title: cmd += ['--title', title]
gate = subprocess.run(cmd, capture_output=True, text=True)
os.unlink(tmp)
gate_line = (gate.stdout or gate.stderr).strip()
if gate.returncode != 0: errs.append('paste gate: ' + gate_line)

print(('PASS' if not errs else 'FAIL: ' + '; '.join(errs)) + '  [' + slug + ']')
if not errs: print('paste gate: ' + gate_line)
for n in notes: print(n)
sys.exit(1 if errs else 0)
