#!/usr/bin/env python3
"""DealerOn excerpt-first layout (Sean 12/13): DealerOn has no excerpt field, so the blog list
shows the first text of the body. This puts the lead paragraph first.

For each reviews/<slug>/ given:
  1. moves the visible breadcrumb (aria-label="Breadcrumb") to the end of the body, just before
     the JSON-LD (DealerOn prints its own Blog / category crumb above the title);
  2. if a short kicker line (byline/date line) comes right before the lead paragraph, swaps them,
     so the lead (first <p> of 60+ characters that ends a sentence) is the first text on the page.
Idempotent. Changes no words. Run tools/review_check.py --fix-sha afterwards.
"""
import html, re, sys
from pathlib import Path

START, END = '<!--PASTE-BODY-START-->', '<!--PASTE-BODY-END-->'
CRUMB = re.compile(r'<div[^>]*aria-label="Breadcrumb"[^>]*>[\s\S]*?</div>', re.I)
P = re.compile(r'<p\b[^>]*>([\s\S]*?)</p>', re.I)
text = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
is_lead = lambda h: len(text(h)) >= 60 and text(h)[-1:] in '.?!'


def first_text(body):
    b = re.sub(r'<script[\s\S]*?</script>', '', body)
    m = re.search(r'<(p|div|h[1-6]|li|span|a|strong)\b[^>]*>\s*([^<\s][^<]*)', b)
    return m


def fix(body):
    notes = []
    m = CRUMB.search(body)
    if m:
        tail = body[m.end():]
        if text(re.sub(r'<script[\s\S]*?</script>', '', tail)):  # something visible after it: move it
            crumb = m.group(0).replace('margin:0 0 14px 0', 'margin:24px 0 0 0')
            body = body[:m.start()] + body[m.end():]
            j = body.find('<script type="application/ld+json">')
            j = j if j >= 0 else len(body)
            body = body[:j] + crumb + body[j:]
            notes.append('breadcrumb moved to the end')
    ps = list(P.finditer(body))
    for i, pm in enumerate(ps[:-1]):
        if is_lead(pm.group(1)):
            break
        nxt = ps[i + 1]
        between = body[pm.end():nxt.start()]
        if not between.strip() and is_lead(nxt.group(1)):
            body = body[:pm.start()] + nxt.group(0) + between + pm.group(0) + body[nxt.end():]
            notes.append('lead moved above the kicker line')
            break
    return body, notes


for d in sys.argv[1:]:
    p = Path(d) / 'page.html'
    t = p.read_text(encoding='utf-8')
    a, b = t.index(START) + len(START), t.index(END)
    body, notes = fix(t[a:b])
    p.write_text(t[:a] + body + t[b:], encoding='utf-8')
    print('%s: %s' % (Path(d).name, ', '.join(notes) or 'already excerpt-first'))
