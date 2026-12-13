#!/usr/bin/env python3
"""RC CDJR model research hub (new page, Sean 12/13/2026): /new-jeep-ram-dodge-chrysler-models-in-newell-wv/
Order: hero H1 > breadcrumb > direct answer > At a Glance > need finder > brand sections (one card per model guide) > FAQ > authors > NAP.
No unit cards: vehicles our managers pick live on the Featured Vehicles page (VIN Driven), so no stock number sits on two pages.
Data: page.json (page settings), models.json (the 14 model/trim guides on gorcauto.com). No network.
Run:  python3 build.py   Outputs: ../page.html (body between the paste markers), block-B.jsonld (for Val), block-C.md (fields), faq-box.json."""
import json, html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open('page.json')); MODELS=json.load(open('models.json'))
SITE=C['site']; SLUG=C['slug']; PAGE=SITE+SLUG; ASOF=C['content_as_of']; DOC=C['doc_fee_usd']
PHONE_DISPLAY=C['phone_display']; PHONE_TEL=C['phone_tel']
RED="#e21d25"; CHAR="#1f2325"
BRANDS=["Jeep","Ram","Dodge","Chrysler"]
BY_KEY={m['key']:m for m in MODELS}
E=lambda s: html.escape(s, quote=True)
def plural(n,w): return f"{n} {w}" + ("" if n==1 else "s")
N=len(MODELS); COUNT={b:sum(1 for m in MODELS if m['brand']==b) for b in BRANDS}
assert sum(COUNT.values())==N, "every guide needs one of the 4 brands"
FEAT=SITE+C['featured_url']; DS=SITE+C['dealer_select_url']

FONT="font-family:inherit;"
BTN=("display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:12px 16px;border-radius:10px;font-weight:700;font-size:15px;line-height:1.2;text-decoration:none;text-align:center;")
H2=f'margin:0 0 16px;padding-bottom:8px;border-bottom:2px solid {RED};color:#111111;font-size:clamp(22px,5.5vw,28px);line-height:1.2'
H3S='margin:0 0 8px;color:#111111;font-size:18px;line-height:1.3'
P='margin:0 0 14px;font-size:16px;color:#333333;line-height:1.6'
LINK=f'color:{RED};font-weight:600;text-decoration:underline'
GRID='display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:18px;margin:0 0 28px'
CHIP='display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:6px 8px;border-radius:999px;font-weight:700;font-size:14px;line-height:1.2;text-align:center;text-decoration:none;'

def guide_card(m):
    inv=SITE+C['brand_inventory'][m['brand']]
    return (f'<article id="{m["key"]}" style="scroll-margin-top:90px;background:#ffffff;border:1px solid #e0e0e0;border-radius:12px;box-shadow:0 1px 2px rgba(16,24,40,.06);padding:16px;display:flex;flex-direction:column;gap:12px;min-width:0">'
      f'<h3 style="margin:0;color:#111111;font-size:clamp(18px,4.6vw,20px);line-height:1.25">{E(m["name"])}</h3>'
      f'<p style="margin:0;font-size:15px;color:#333333;line-height:1.55">{E(m["covers"])}</p>'
      f'<a href="{E(m["url"])}" style="{BTN}margin-top:auto;background:{RED};color:#ffffff">Read the {E(m["name"])} guide</a>'
      f'<a href="{inv}" style="{LINK};font-size:15px;display:flex;align-items:center;min-height:48px">Shop all new {E(m["brand"])} inventory</a>'
      f'</article>')
def brand_section(b):
    ms=[m for m in MODELS if m['brand']==b]
    return (f'<section id="{b.lower()}" style="scroll-margin-top:90px;margin:0 0 8px"><h2 style="{H2}">{E(b)} Model Guides ({len(ms)})</h2>'
            f'<div style="{GRID}">'+''.join(guide_card(m) for m in ms)+'</div></section>')

ANSWER=("RC Chrysler Dodge Jeep Ram in Newell, WV sells new Chrysler, Dodge, Jeep and Ram vehicles.",
        f"This page puts our {N} model and trim guides in one place, grouped by brand, so you can compare models, then shop the ones on our lot.")
glance_rows=[
 ("Dealer",f'RC Chrysler Dodge Jeep Ram, {E(C["address"])}'),
 ("New brands","Chrysler, Dodge, Jeep, Ram"),
 ("Model guides",f'{N}: '+", ".join(f'{COUNT[b]} {b}' for b in BRANDS)),
 ("Manager picks",f'<a href="{FEAT}" style="{LINK}">Featured Vehicles</a>, each with its stock number, VIN and dated price'),
 ("What prices include",f'RC Price includes the ${DOC} doc fee; tax, title and license are extra'),
 ("Sales phone",f'<a href="tel:{PHONE_TEL}" style="{LINK}">{E(PHONE_DISPLAY)}</a>'),
 ("Sales hours","Mon to Fri 9 AM to 8 PM, Sat 9 AM to 5 PM, closed Sun"),
 ("Used vehicles",f'<a href="{DS}" style="{LINK}">Dealer Select Pre-Owned</a> &#183; <a href="{SITE}/inventory/used/" style="{LINK}">All used inventory</a>'),
]
GLANCE=(f'<section id="at-a-glance" style="background:#f8f8f8;border:1px solid #e0e0e0;border-left:6px solid {RED};border-radius:12px;padding:16px;margin:0 0 24px;box-sizing:border-box">'
  f'<h2 style="margin:0 0 12px;color:#111111;font-size:20px;line-height:1.25">At a Glance</h2>'
  f'<table style="width:100%;border-collapse:collapse;font-size:15px;line-height:1.45">'
  +''.join(f'<tr><th scope="row" style="text-align:left;vertical-align:top;padding:8px 10px 8px 0;border-top:1px solid #e0e0e0;color:#555555;font-weight:600;width:38%">{k}</th><td style="padding:8px 0;border-top:1px solid #e0e0e0;color:#111111">{v}</td></tr>' for k,v in glance_rows)+
  '</table></section>')
NEED=(f'<section id="which-model" style="margin:0 0 28px"><h2 style="{H2}">Which Model Fits Your Needs?</h2>'
  f'<table style="width:100%;border-collapse:collapse;font-size:15px;line-height:1.45"><tr><th scope="col" style="text-align:left;padding:8px 10px 8px 0;border-bottom:2px solid {CHAR};color:#111111">If you need</th><th scope="col" style="text-align:left;padding:8px 0;border-bottom:2px solid {CHAR};color:#111111">Start with</th></tr>'
  +''.join(f'<tr><td style="padding:8px 10px 8px 0;border-top:1px solid #e0e0e0;color:#333333">{E(need)}</td><td style="padding:8px 0;border-top:1px solid #e0e0e0"><a href="{E(BY_KEY[k]["url"])}" style="{LINK}">{E(BY_KEY[k]["name"])}</a></td></tr>' for need,k in C['need_finder'])+
  '</table></section>')

trim=[m['name'].replace(' trims','') for m in MODELS if m['name'].endswith(' trims')]
GENERAL_FAQ=[
("Which new vehicles does RC Chrysler Dodge Jeep Ram sell?",f"We sell new Chrysler, Dodge, Jeep and Ram vehicles at 845 Washington St in Newell, WV. This page links {N} guides: {COUNT['Jeep']} Jeep, {COUNT['Ram']} Ram, {COUNT['Dodge']} Dodge and {COUNT['Chrysler']} Chrysler."),
("Where can I compare trims?",f"Our trim guides compare every trim of the {', '.join(trim[:-1])} and {trim[-1]}. Each guide is linked in its brand section above."),
("Which vehicles do your managers recommend right now?","Our Featured Vehicles page lists the new and used vehicles our managers picked, each with its stock number, VIN and dated price."),
("Do you have used vehicles?","Yes. Our Dealer Select Pre-Owned page lists used picks, and our used inventory page shows every used vehicle on the lot."),
("Can I trade in my vehicle or get pre-approved online?","Yes. Start on our Value Your Trade page for an appraisal, and our Get Pre-Approved page lets you apply for financing before you visit."),
("What does an RC Price include?",f"An RC Price includes the ${DOC} doc fee. Tax, title and license are extra, and each vehicle's detail page shows today's price."),
]
FAQ_LINKS={0:f'<a href="{SITE}/inventory/new/" style="{LINK}">All new inventory</a>',
 2:f'<a href="{FEAT}" style="{LINK}">Featured Vehicles</a>',
 3:f'<a href="{DS}" style="{LINK}">Dealer Select Pre-Owned</a> &#183; <a href="{SITE}/inventory/used/" style="{LINK}">Used inventory</a>',
 4:f'<a href="{SITE}/value-your-trade/" style="{LINK}">Value Your Trade</a> &#183; <a href="{SITE}/get-pre-approved/" style="{LINK}">Get Pre-Approved</a>'}
def faq_block():
    out=[]
    for i,(q,a) in enumerate(GENERAL_FAQ):
        first,rest=a.split(". ",1) if ". " in a else (a,"")
        first=first if first.endswith(".") else first+"."
        body=f'<strong>{E(first)}</strong>'+(" "+E(rest) if rest else "")
        out.append(f'<div style="border-top:1px solid #e0e0e0;padding:14px 0"><h3 style="{H3S}">{E(q)}</h3><p style="margin:0;font-size:15px;color:#333333;line-height:1.6">{body}</p>'+(f'<p style="margin:8px 0 0;font-size:15px">{FAQ_LINKS[i]}</p>' if i in FAQ_LINKS else '')+'</div>')
    return "".join(out)

stat=lambda big,small: f'<div style="flex:1 1 0;min-width:0;background:rgba(255,255,255,.12);border-radius:10px;padding:8px 10px"><span style="display:block;font-size:clamp(15px,4.4vw,20px);font-weight:800;color:#ffffff;line-height:1.15">{big}</span><span style="display:block;font-size:12px;color:#f1f1f1;line-height:1.3">{small}</span></div>'
author=lambda name,role,img,label: f'<div style="display:flex;align-items:center;gap:12px;flex:1 1 240px;min-width:0"><img src="{img}" alt="{E(name)}, {E(role)} at RC Chrysler Dodge Jeep Ram" width="64" height="64" loading="lazy" style="width:64px;height:64px;border-radius:50%;object-fit:cover;flex:0 0 64px"><div style="min-width:0"><span style="display:block;font-size:12px;color:#555555;text-transform:uppercase;letter-spacing:.05em">{label}</span><a href="{SITE}/meet-the-staff/" style="{LINK};font-size:16px;display:flex;align-items:center;min-height:48px">{E(name)}</a><span style="display:block;font-size:14px;color:#333333">{E(role)}</span></div></div>'
W=C['authors']['writer']; R=C['authors']['reviewer']
crumbs=" &#8250; ".join((f'<a href="{SITE}{u}" style="display:inline-flex;align-items:center;min-height:48px;color:{RED};text-decoration:none;font-weight:600">{E(n)}</a>' if u else f'<span aria-current="page">{E(n)}</span>') for n,u in C['breadcrumb'])
chips="".join(f'<a href="#{b.lower()}" style="{CHIP}background:{RED if i%2==0 else CHAR};color:#ffffff">{b} ({COUNT[b]})</a>' for i,b in enumerate(BRANDS))
A=[
f'<div style="{FONT}color:#333333;max-width:1200px;margin:0 auto;box-sizing:border-box">',
f'<div style="background:linear-gradient(135deg,{CHAR} 0%,#3a1214 100%);border-left:6px solid {RED};border-radius:12px;padding:clamp(14px,4vw,24px);margin:0 0 14px;box-sizing:border-box"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#ffd5d6">RC Chrysler Dodge Jeep Ram &#183; Newell, WV</p><h1 style="margin:0 0 8px;color:#ffffff;font-size:clamp(24px,6.4vw,34px);line-height:1.15">{E(C["h1"])}</h1><p style="margin:0 0 12px;font-size:15px;color:#f1f1f1;line-height:1.45">Pick a model, read its guide, then shop the ones on our lot.</p><div style="display:flex;flex-wrap:wrap;gap:8px">{stat(plural(N,"guide"),"Models and trims")}{stat("4 brands","Chrysler, Dodge, Jeep, Ram")}{stat("Newell, WV","845 Washington St")}</div></div>',
f'<nav aria-label="Breadcrumb" style="font-size:14px;color:#555555;margin:0 0 8px">{crumbs}</nav>',
f'<p style="margin:0 0 16px;font-size:16px;color:#333333;line-height:1.55"><strong>{E(ANSWER[0])}</strong> {E(ANSWER[1])}</p>',
GLANCE,
f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,120px),1fr));gap:8px;margin:0 0 24px">{chips}</div>',
NEED,
*[brand_section(b) for b in BRANDS],
f'<section style="margin:0 0 28px"><h2 style="{H2}">Common Questions from Local Shoppers</h2>{faq_block()}</section>',
f'<section style="background:#f8f8f8;border-radius:12px;padding:16px;margin:0 0 20px;box-sizing:border-box"><div style="display:flex;flex-wrap:wrap;gap:16px">{author(W["name"],W["role"],SITE+W["image"],"Written by")}{author(R["name"],R["role"],SITE+R["image"],"Reviewed by")}</div><p style="margin:12px 0 0;font-size:13px;color:#555555">Updated {ASOF}.</p></section>',
f'<p style="{P}"><strong>RC Chrysler Dodge Jeep Ram</strong>, {E(C["address"])}. Phone: <a href="tel:{PHONE_TEL}" style="{LINK}">{E(PHONE_DISPLAY)}</a>. {E(C["hours_line"])} We serve Newell, Chester, Weirton, East Liverpool, Steubenville, Hancock County and the Tri-State area. <a href="{SITE}/location-directions/" style="{LINK}">Get directions</a>.</p>',
'</div>']
blockA="".join(A)
assert "\n" not in blockA, "Pixel Motion needs one line"
open('../page.html','w').write('<!--PASTE-BODY-START-->'+blockA+'<!--PASTE-BODY-END-->\n')

ORG={"@id":SITE+"#organization"}; WEB={"@id":SITE+"#website"}
AUTH=PAGE+"#author-sean-broadbent"; REV=PAGE+"#reviewer-roger-wood"
guides=[{"@type":"ListItem","position":i+1,"item":{"@type":"WebPage","@id":m['url']+"#webpage","url":m['url'],"name":m['name']+" at RC Chrysler Dodge Jeep Ram","description":m['covers']}} for i,m in enumerate(MODELS)]
bl=[{"@type":"ListItem","position":i+1,"name":n,"item":(SITE+u) if u else PAGE} for i,(n,u) in enumerate(C['breadcrumb'])]
graph=[
 {"@type":"CollectionPage","@id":PAGE+"#webpage","url":PAGE,"name":C['h1'],"description":ANSWER[0]+" "+ANSWER[1],
  "inLanguage":"en-US","isPartOf":WEB,"about":ORG,"publisher":ORG,"author":{"@id":AUTH},"reviewedBy":{"@id":REV},
  "datePublished":C['date_published'],"dateModified":C['date_modified'],"breadcrumb":{"@id":PAGE+"#breadcrumb"},
  "mainEntity":{"@id":PAGE+"#model-guides"},"significantLink":[m['url'] for m in MODELS]+[FEAT,DS]},
 {"@type":"Person","@id":AUTH,"name":W['name'],"jobTitle":W['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+W['image']},
 {"@type":"Person","@id":REV,"name":R['name'],"jobTitle":R['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+R['image']},
 {"@type":"BreadcrumbList","@id":PAGE+"#breadcrumb","itemListElement":bl},
 {"@type":"ItemList","@id":PAGE+"#model-guides","name":"New Jeep, Ram, Dodge and Chrysler model guides at RC Chrysler Dodge Jeep Ram","numberOfItems":N,"itemListOrder":"https://schema.org/ItemListOrderAscending","itemListElement":guides},
]
ld={"@context":"https://schema.org","@graph":graph}
open('block-B.jsonld','w').write('<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=1)+'\n</script>\n')
json.dump([{'q':q,'a':a} for q,a in GENERAL_FAQ],open('faq-box.json','w'),indent=1,ensure_ascii=False)
bc=f"""# Block C: page fields (RC Chrysler Dodge Jeep Ram · model research hub, new page)

| Field | Value | Length |
|---|---|---|
| Page title | `{C['h1']}` | {len(C['h1'])} |
| Slug | `{SLUG}` | new |
| Canonical | `{PAGE}` | |
| Meta Title | `{C['meta_title']}` | {len(C['meta_title'])} / 60 |
| Meta Description | `{C['meta_description']}` | {len(C['meta_description'])} / 160 |
| Nav | Under New as `{C['nav_label']}` | Sean places it |
| Breadcrumb | `{' › '.join(n for n,u in C['breadcrumb'])}` | {len(C['breadcrumb'])} levels |

## Model guides linked ({N})
""" + "\n".join(f"- {m['brand']} · {m['name']} · {m['url']}" for m in MODELS) + "\n"
open('block-C.md','w').write(bc)
print("built", len(blockA), "chars;", N, "guides")
