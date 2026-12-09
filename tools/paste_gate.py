# Paste gate: run on the EXACT file handed to Sean before any CMS paste.
# Usage: python3 tools/paste_gate.py <file> [--cms dealer-com|dealeron|pixel-motion|wordpress-divi|base44]  -> PASS or FAIL list (exit 1 on FAIL).
# All CMSs: no full-document tags (doctype/html/head/body/title/meta), no hedge words.
# dealer-com (strict, default): also no H1/style tag, starts with <div>, one line, exactly 1 JSON-LD script.
# pixel-motion: H1 allowed (own_h1). dealeron: JSON-LD may be pasted separately.
# wordpress-divi: <style> block allowed (Editor login has no site CSS); H1 forbidden.
# base44: like wordpress-divi but <style> is also forbidden (inline styles only); H1 and <script> forbidden.
# All CMSs: no REPLACE_WITH_IMAGE token and no open <mark data-claim=...> owner checks.
import sys,re
args=sys.argv[1:]; cms='dealer-com'
if '--cms' in args: k=args.index('--cms'); cms=args[k+1]; del args[k:k+2]
s=open(args[0]).read(); low=s.lower(); errs=[]
for tag in ['<!doctype','<html','<head','<body','<title','<meta ']:
    if tag in low: errs.append('forbidden '+tag)
if 'replace_with_image' in low: errs.append('image placeholder not swapped')
n=low.count('data-claim=')
if n: errs.append('%d owner-verify claim(s) still open'%n)
if cms in ('wordpress-divi','base44') and '<script' in low: errs.append('forbidden <script')
if cms=='base44' and '<style' in low: errs.append('forbidden <style')
if cms!='pixel-motion' and '<h1' in low: errs.append('forbidden <h1 (CMS prints the title as H1)')
if cms=='dealer-com':
    if '<style' in low: errs.append('forbidden <style')
    if not s.lstrip().startswith('<div'): errs.append('must start with <div')
    if '\n' in s.strip(): errs.append('must be one line')
    if low.count('application/ld+json')!=1: errs.append('need exactly 1 JSON-LD script')
txt=re.sub(r'<script[\s\S]*?</script>','',s)
if re.search(r'\b(real(?!-time| estate)|honest|actually|usually|just|we found|we checked|no games)\b',re.sub(r'<[^>]+>',' ',txt),re.I): errs.append('hedge word')
print(('PASS' if not errs else 'FAIL: '+'; '.join(errs))+' ['+cms+']'); sys.exit(1 if errs else 0)
