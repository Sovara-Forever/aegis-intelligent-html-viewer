# Paste gate: run on the EXACT file handed to Sean before any CMS paste.
# Usage: python3 tools/paste_gate.py <file> [--cms dealer-com|dealeron|pixel-motion|wordpress-divi|base44] [--title "..."] [--created YYYY-MM-DD]  -> PASS or FAIL list (exit 1 on FAIL).
# All CMSs: no full-document tags (doctype/html/head/body/title/meta), no hedge words.
# dealer-com (strict, default): also no H1/style tag, starts with <div>, one line, exactly 1 JSON-LD script.
# pixel-motion: H1 allowed (own_h1). dealeron: JSON-LD may be pasted separately.
# wordpress-divi: <style> block allowed (Editor login has no site CSS); H1 forbidden.
# base44: like wordpress-divi but <style> is also forbidden (inline styles only); H1 and <script> forbidden.
# All CMSs: no REPLACE_WITH_IMAGE token and no open <mark data-claim=...> owner checks.
# All CMSs: no <script> except JSON-LD; at most one FAQPage in the JSON-LD (O-5).
# pixel-motion (cms-rules forbidden_tags, O-9): one line, no <br>, no <style>, exactly one H1.
# dealeron (cms-rules forbidden_tags): no <style> block (inline styles are kept; a style block is not proven).
# All CMSs (O-13, Sean 12/12): the first big headline in the body (an <h2>, or any p/div/h2 styled 20px+) must not repeat
#   the page title the CMS prints as the H1, in full or up to its colon. Title: --title "..." or meta.json beside the file
#   (paste.post_title). No title found = check skipped and noted.
import sys,re,os,json
args=sys.argv[1:]; cms='dealer-com'; title=''
if '--cms' in args: k=args.index('--cms'); cms=args[k+1]; del args[k:k+2]
if '--title' in args: k=args.index('--title'); title=args[k+1]; del args[k:k+2]
created=''
if '--created' in args: k=args.index('--created'); created=args[k+1]; del args[k:k+2]
warns=[]
if not title:
    mp=os.path.join(os.path.dirname(os.path.abspath(args[0])),'meta.json')
    if os.path.exists(mp):
        try:
            m=json.load(open(mp)); title=(m.get('paste') or {}).get('post_title') or ''
        except Exception: title=''
s=open(args[0]).read(); low=s.lower(); errs=[]
for tag in ['<!doctype','<html','<head','<body','<title','<meta ']:
    if tag in low: errs.append('forbidden '+tag)
if 'replace_with_image' in low: errs.append('image placeholder not swapped')
n=low.count('data-claim=')
if n: errs.append('%d owner-verify claim(s) still open'%n)
if cms in ('wordpress-divi','base44') and '<script' in low: errs.append('forbidden <script')
if cms=='base44' and '<style' in low: errs.append('forbidden <style')
if cms!='pixel-motion' and '<h1' in low: errs.append('forbidden <h1 (CMS prints the title as H1)')
for sc in re.findall(r'<script\b[^>]*>',low):
    if 'application/ld+json' not in sc: errs.append('forbidden <script> (only JSON-LD scripts may be pasted)'); break
if len(re.findall(r'"@type"\s*:\s*(?:\[[^\]]*)?"faqpage"',low))>1: errs.append('more than one FAQPage in the JSON-LD (O-5: one per page)')
if cms=='pixel-motion':
    if '<style' in low: errs.append('forbidden <style (PM: inline styles only)')
    # O-9 one-line rule dates from 2026-11-28: older reviews (--created before it) get a WARN, not a FAIL.
    o9=warns if (created and created<'2026-11-28') else errs
    if re.search(r'<br\b',low): o9.append('forbidden <br (PM wpautop: use blocks, not breaks)')
    if '\n' in s.strip(): o9.append('must be one line (PM wpautop turns newlines into <br>)')
    if low.count('<h1')!=1: errs.append('need exactly one <h1 (PM prints no title; found %d)'%low.count('<h1'))
if cms=='dealeron' and '<style' in low: errs.append('forbidden <style (DealerOn: inline styles only; a style block is not proven)')
if cms=='dealer-com':
    if '<style' in low: errs.append('forbidden <style')
    if not s.lstrip().startswith('<div'): errs.append('must start with <div')
    if '\n' in s.strip(): errs.append('must be one line')
    if low.count('application/ld+json')!=1: errs.append('need exactly 1 JSON-LD script')
txt=re.sub(r'<script[\s\S]*?</script>','',s)
def _words(t): return [w for w in re.sub(r'[^a-z0-9$ ]+',' ',re.sub(r'<[^>]+>',' ',t).lower()).split() if len(w)>=3]
def _similar(a,b):
    A,B=_words(a),_words(b)
    if not A or not B: return 0
    sm,bg=(A,B) if len(A)<=len(B) else (B,A)
    return sum(1 for w in sm if w in bg)/len(sm)
note=''
if title:
    body=txt
    if cms=='pixel-motion': body=re.sub(r'^[\s\S]*?</h1>','',body,count=1,flags=re.I)
    for m in re.finditer(r'<(h2|p|div)\b([^>]*)>',body,re.I):
        fs=re.search(r'font-size\s*:\s*(\d+)px',m.group(2) or '',re.I)
        if m.group(1).lower()!='h2' and not (fs and int(fs.group(1))>=20): continue
        end=body.find('</'+m.group(1),m.end()); head=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',body[m.end():end if end>0 else m.end()+400])).replace('&amp;','&').replace('&nbsp;',' ').strip()
        if len(head)<12: continue
        same_lead=':' in head and head.split(':')[0].strip().lower()==title.split(':')[0].strip().lower()
        if _similar(head,title)>=0.8 or same_lead: errs.append('first headline repeats the page title/H1: "'+head[:70]+'"')
        break
else: note=' (title check skipped: no --title and no meta.json paste.post_title)'
if re.search(r'\b(real(?!-time| estate)|honest|actually|usually|just|we found|we checked|no games)\b',re.sub(r'<[^>]+>',' ',txt),re.I): errs.append('hedge word')
if warns: note+=' WARN (review older than the rule): '+'; '.join(warns)
print(('PASS' if not errs else 'FAIL: '+'; '.join(errs))+' ['+cms+']'+note); sys.exit(1 if errs else 0)
