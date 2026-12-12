# Review check: run on a review folder before every commit that touches it.
# Usage: python3 tools/review_check.py reviews/<slug>/            -> PASS or FAIL list (exit 1 on FAIL)
#        python3 tools/review_check.py reviews/<slug>/ --fix-sha  -> also writes the correct sha256 into meta.json
# Checks: the four files exist; meta.json parses and its slug matches the folder; page.html has the
# PASTE-BODY markers; meta.sha256 = SHA-256 of the text between the markers (what the review page verifies);
# reviews/index.json lists the slug; then runs tools/paste_gate.py on the paste body with the CMS from meta.cms_rules
# and the title from meta.paste.post_title (so the hero-repeats-title rule O-13 is checked too).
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

raw = open(os.path.join(folder, 'page.html'), encoding='utf-8').read()
m = re.search(r'<!--PASTE-BODY-START-->([\s\S]*?)<!--PASTE-BODY-END-->', raw)
if not m:
    errs.append('page.html has no <!--PASTE-BODY-START--> ... <!--PASTE-BODY-END--> markers')
    body = raw
else:
    body = m.group(1)
sha = hashlib.sha256(body.encode('utf-8')).hexdigest()
if (meta.get('sha256') or '').lower() != sha:
    if fix:
        meta['sha256'] = sha
        with open(os.path.join(folder, 'meta.json'), 'w', encoding='utf-8') as fh:
            json.dump(meta, fh, indent=1, ensure_ascii=False); fh.write('\n')
        print('sha256 updated in meta.json')
    else:
        errs.append('meta.sha256 does not match the paste body (run again with --fix-sha after a deliberate body change)')

try:
    idx = json.load(open(os.path.join(root, 'reviews', 'index.json')))
    if slug not in [r.get('slug') for r in idx.get('reviews', [])]: errs.append('reviews/index.json has no entry for ' + slug)
except Exception as e:
    errs.append('reviews/index.json does not parse (%s)' % e)

with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as tf:
    tf.write(body); tmp = tf.name
cmd = [sys.executable, os.path.join(root, 'tools', 'paste_gate.py'), tmp, '--cms', meta.get('cms_rules') or 'dealer-com']
title = (meta.get('paste') or {}).get('post_title')
if title: cmd += ['--title', title]
gate = subprocess.run(cmd, capture_output=True, text=True)
os.unlink(tmp)
gate_line = (gate.stdout or gate.stderr).strip()
if gate.returncode != 0: errs.append('paste gate: ' + gate_line)

print(('PASS' if not errs else 'FAIL: ' + '; '.join(errs)) + '  [' + slug + ']')
if not errs: print('paste gate: ' + gate_line)
sys.exit(1 if errs else 0)
