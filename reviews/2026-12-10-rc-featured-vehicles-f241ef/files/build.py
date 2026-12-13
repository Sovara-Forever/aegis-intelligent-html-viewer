#!/usr/bin/env python3
"""RC CDJR Featured page, rebuilt 12/13/2026 as the model research hub.
Order: hero H1 > breadcrumb > direct answer > At a Glance > need finder > brand sections (model guide cards,
each with its in-stock pick) > FAQ > authors > NAP > disclaimer.
Data: page.json (page settings), models.json (the 14 model/trim guides on gorcauto.com and which stock numbers they show),
vehicles.json (units; include=true and condition New are built). No network.
Run from this folder:  python3 build.py   Outputs: ../blocks/ (block-A body, block-B JSON-LD for Val, block-C fields, faq-box.json)
and ../page.html (body between the paste markers)."""
import json, html, os
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
os.makedirs('../blocks', exist_ok=True)
C=json.load(open('page.json')); MODELS=json.load(open('models.json'))
SITE=C['site']; SLUG=C['slug']; PAGE=SITE+SLUG; ASOF=C['prices_as_of']; DOC=C['doc_fee_usd']
PHONE_DISPLAY=C['phone_display']; PHONE_TEL=C['phone_tel']
RED="#e21d25"; DRED="#b8141b"; CHAR="#1f2325"
ALL=json.load(open('vehicles.json'))
V={v['stock']:v for v in ALL if v.get('include') and v['condition']=="New"}
for m in MODELS:
    m['picks']=[s for s in m['picks'] if s in V]
used_stocks={s for m in MODELS for s in m['picks']}
assert used_stocks==set(V), ("every included unit must sit under one guide", set(V)-used_stocks)
for v in V.values():
    for k in ('vin','stock','title','make','model','engine_line','exterior','rc_price_usd','odometer_mi','image','vdp_url'):
        assert v.get(k) not in (None,''), (v.get('stock'),k)
    assert len(v['vin'])==17, v['stock']
BRANDS=["Jeep","Ram","Dodge","Chrysler"]
BY_KEY={m['key']:m for m in MODELS}
E=lambda s: html.escape(s, quote=True)
def money(n): return "${:,}".format(n)
def plural(n,w): return f"{n} {w}" + ("" if n==1 else "s")
N_GUIDES=len(MODELS); N_PICKS=len(V)
COUNT={b:sum(1 for m in MODELS if m['brand']==b) for b in BRANDS}

FONT="font-family:inherit;"
BTN=("display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:12px 16px;border-radius:10px;font-weight:700;font-size:15px;line-height:1.2;text-decoration:none;text-align:center;")
H2=f'margin:0 0 16px;padding-bottom:8px;border-bottom:2px solid {RED};color:#111111;font-size:clamp(22px,5.5vw,28px);line-height:1.2'
H3S='margin:0 0 8px;color:#111111;font-size:18px;line-height:1.3'
P='margin:0 0 14px;font-size:16px;color:#333333;line-height:1.6'
LINK=f'color:{RED};font-weight:600;text-decoration:underline'
GRID='display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px;margin:0 0 28px'
CHIP='display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:6px 8px;border-radius:999px;font-weight:700;font-size:14px;line-height:1.2;text-align:center;text-decoration:none;'

def pick(v,first):
    alt=f"New {v['title']} in {v['exterior']}, stock {v['stock']}, at RC Chrysler Dodge Jeep Ram in Newell WV"
    return (f'<div style="border:1px solid #e0e0e0;border-radius:10px;overflow:hidden;background:#f8f8f8">'
      f'<a href="{E(v["vdp_url"])}" style="display:block"><img src="{E(v["image"])}" alt="{E(alt)}" width="800" height="600" loading="{"eager" if first else "lazy"}" style="display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border:0"></a>'
      f'<div style="padding:12px;display:flex;flex-direction:column;gap:6px">'
      f'<p style="margin:0;font-size:12px;font-weight:700;color:{DRED};text-transform:uppercase;letter-spacing:.05em">In stock now</p>'
      f'<h4 style="margin:0;font-size:16px;font-weight:700;color:#111111;line-height:1.3">{E(v["title"])}</h4>'
      f'<p style="margin:0;font-size:13px;color:#555555;overflow-wrap:anywhere">Stock {E(v["stock"])} &#183; VIN {E(v["vin"])} &#183; {v["odometer_mi"]:,} miles</p>'
      f'<p style="margin:0;font-size:24px;font-weight:800;color:#111111;line-height:1.1">{money(v["rc_price_usd"])}</p>'
      f'<p style="margin:0;font-size:12px;color:#555555;line-height:1.4">RC Price as of {ASOF} &#183; includes ${DOC} doc fee &#183; plus tax, title and license</p>'
      f'<a href="{E(v["vdp_url"])}" style="{BTN}background:#ffffff;color:#111111;border:2px solid {CHAR}">See Today&#39;s Price &amp; Photos</a>'
      f'</div></div>')

first_pick=[True]
def guide_card(m):
    picks=''
    for s in m['picks']:
        picks+=pick(V[s],first_pick[0]); first_pick[0]=False
    inv=SITE+C['brand_inventory'][m['brand']]
    return (f'<article id="{m["key"]}" style="scroll-margin-top:90px;background:#ffffff;border:1px solid #e0e0e0;border-radius:12px;box-shadow:0 1px 2px rgba(16,24,40,.06);padding:16px;display:flex;flex-direction:column;gap:12px;min-width:0">'
      f'<h3 style="margin:0;color:#111111;font-size:clamp(18px,4.6vw,20px);line-height:1.25">{E(m["name"])}</h3>'
      f'<p style="margin:0;font-size:15px;color:#333333;line-height:1.55">{E(m["covers"])}</p>'
      f'<a href="{E(m["url"])}" style="{BTN}background:{RED};color:#ffffff">Read the {E(m["name"])} guide</a>'
      +(f'<div style="display:grid;gap:12px">{picks}</div>' if picks else '')+
      f'<a href="{inv}" style="{LINK};font-size:15px;display:flex;align-items:center;min-height:48px">Shop all new {E(m["brand"])} inventory</a>'
      f'</article>')

def brand_section(b):
    ms=[m for m in MODELS if m['brand']==b]
    return (f'<section id="{b.lower()}" style="scroll-margin-top:90px;margin:0 0 8px"><h2 style="{H2}">{E(b)} Model Guides ({len(ms)})</h2>'
            f'<div style="{GRID}">'+''.join(guide_card(m) for m in ms)+'</div></section>')

ANSWER=(f"RC Chrysler Dodge Jeep Ram in Newell, WV sells new Chrysler, Dodge, Jeep and Ram vehicles.",
        f"This page links our {N_GUIDES} model and trim guides in one place and shows {plural(N_PICKS,'new vehicle')} on our lot today, each with its stock number, VIN and price as of {ASOF}.")

glance_rows=[
 ("Dealer",f'RC Chrysler Dodge Jeep Ram, {E(C["address"])}'),
 ("New brands","Chrysler, Dodge, Jeep, Ram"),
 ("Model guides",f'{N_GUIDES}: '+", ".join(f'{COUNT[b]} {b}' for b in BRANDS)),
 ("In-stock picks",f'{plural(N_PICKS,"new vehicle")}, prices checked {ASOF}'),
 ("What prices include",f'RC Price includes the ${DOC} doc fee; tax, title and license are extra'),
 ("Sales phone",f'<a href="tel:{PHONE_TEL}" style="{LINK}">{E(PHONE_DISPLAY)}</a>'),
 ("Sales hours","Mon to Fri 9 AM to 8 PM, Sat 9 AM to 5 PM, closed Sun"),
 ("Used vehicles",f'<a href="{SITE}{C["dealer_select_url"]}" style="{LINK}">Dealer Select Pre-Owned</a> &#183; <a href="{SITE}/inventory/used/" style="{LINK}">All used inventory</a>'),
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

trim_guides=[m['name'].replace(' trims','') for m in MODELS if m['name'].endswith(' trims')]
GENERAL_FAQ=[
("Which new vehicles does RC Chrysler Dodge Jeep Ram sell?",f"We sell new Chrysler, Dodge, Jeep and Ram vehicles at 845 Washington St in Newell, WV. This page links {N_GUIDES} guides: {COUNT['Jeep']} Jeep, {COUNT['Ram']} Ram, {COUNT['Dodge']} Dodge and {COUNT['Chrysler']} Chrysler."),
("Where can I compare trims?",f"Our trim guides compare every trim of the {', '.join(trim_guides[:-1])} and {trim_guides[-1]}. Each guide is linked in its brand section above."),
("Are the prices on this page current?",f"Each price was checked on {ASOF}. Prices and incentives change, so each vehicle's detail page always shows today's price."),
("Do you have used vehicles?","Yes. Our Dealer Select Pre-Owned page lists the used vehicles our managers picked, and our used inventory page shows every used vehicle on the lot."),
("Can I trade in my vehicle or get pre-approved online?","Yes. Start on our Value Your Trade page for an appraisal, and our Get Pre-Approved page lets you apply for financing before you visit."),
("How do I check a VIN for open recalls?","Enter the 17-character VIN at nhtsa.gov/recalls. Every VIN on this page is printed on its card and in the disclaimer below."),
]
FAQ_LINKS={0:f'<a href="{SITE}/inventory/new/" style="{LINK}">All new inventory</a>',
 3:f'<a href="{SITE}{C["dealer_select_url"]}" style="{LINK}">Dealer Select Pre-Owned</a> &#183; <a href="{SITE}/inventory/used/" style="{LINK}">Used inventory</a>',
 4:f'<a href="{SITE}/value-your-trade/" style="{LINK}">Value Your Trade</a> &#183; <a href="{SITE}/get-pre-approved/" style="{LINK}">Get Pre-Approved</a>',
 5:f'<a href="https://www.nhtsa.gov/recalls" style="{LINK}" rel="noopener">nhtsa.gov/recalls</a>'}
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
disc_list="; ".join(f"New {v['title']}, stock {v['stock']}, VIN {v['vin']}" for v in V.values())
A=[
f'<div style="{FONT}color:#333333;max-width:1200px;margin:0 auto;box-sizing:border-box">',
f'<div style="background:linear-gradient(135deg,{CHAR} 0%,#3a1214 100%);border-left:6px solid {RED};border-radius:12px;padding:clamp(14px,4vw,24px);margin:0 0 14px;box-sizing:border-box"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#ffd5d6">RC Chrysler Dodge Jeep Ram &#183; Newell, WV</p><h1 style="margin:0 0 8px;color:#ffffff;font-size:clamp(24px,6.4vw,34px);line-height:1.15">{E(C["h1"])}</h1><p style="margin:0 0 12px;font-size:15px;color:#f1f1f1;line-height:1.45">Pick a model, read its guide, then see the one on our lot.</p><div style="display:flex;flex-wrap:wrap;gap:8px">{stat(plural(N_GUIDES,"guide"),"Models and trims")}{stat(plural(N_PICKS,"pick"),"New, in stock")}{stat("Prices checked",ASOF.split(",")[0])}</div></div>',
f'<nav aria-label="Breadcrumb" style="font-size:14px;color:#555555;margin:0 0 8px">{crumbs}</nav>',
f'<p style="margin:0 0 16px;font-size:16px;color:#333333;line-height:1.55"><strong>{E(ANSWER[0])}</strong> {E(ANSWER[1])}</p>',
GLANCE,
f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,120px),1fr));gap:8px;margin:0 0 24px">{chips}</div>',
NEED,
*[brand_section(b) for b in BRANDS],
f'<section style="margin:0 0 28px"><h2 style="{H2}">Common Questions from Local Shoppers</h2>{faq_block()}</section>',
f'<section style="background:#f8f8f8;border-radius:12px;padding:16px;margin:0 0 20px;box-sizing:border-box"><div style="display:flex;flex-wrap:wrap;gap:16px">{author(W["name"],W["role"],SITE+W["image"],"Written by")}{author(R["name"],R["role"],SITE+R["image"],"Reviewed by")}</div><p style="margin:12px 0 0;font-size:13px;color:#555555">Updated {ASOF}. Prices checked {ASOF}.</p></section>',
f'<p style="{P}"><strong>RC Chrysler Dodge Jeep Ram</strong>, {E(C["address"])}. Phone: <a href="tel:{PHONE_TEL}" style="{LINK}">{E(PHONE_DISPLAY)}</a>. {E(C["hours_line"])} We serve Newell, Chester, Weirton, East Liverpool, Steubenville, Hancock County and the Tri-State area. <a href="{SITE}/location-directions/" style="{LINK}">Get directions</a>.</p>',
f'<p style="margin:0 0 8px;font-size:12px;color:#555555;line-height:1.55">Disclaimer: Prices shown are as of {ASOF} and include a ${DOC} doc fee. Tax, title and license are extra. RC Prices include manufacturer incentives listed on each vehicle&#39;s detail page; some apply to retail purchases only and may change or end. Some dealer discounts may require qualifying conditions; ask our sales team before you visit. All vehicles are subject to prior sale. Photos come from each vehicle&#39;s detail page and may not show the exact vehicle. Please confirm price, equipment and availability with our sales team. Vehicles featured: {E(disc_list)}.</p>',
'</div>']
blockA="".join(x for x in A if x)
assert "\n" not in blockA, "Pixel Motion needs one line"
open('../blocks/block-A.html','w').write(blockA)
open('../page.html','w').write('<!--PASTE-BODY-START-->'+blockA+'<!--PASTE-BODY-END-->\n')

# JSON-LD (RC strips body JSON-LD: Val loads it on this URL only). No FAQPage: the PM "FAQ Schema" box makes it.
ORG={"@id":SITE+"#organization"}; WEB={"@id":SITE+"#website"}
AUTH=PAGE+"#author-sean-broadbent"; REV=PAGE+"#reviewer-roger-wood"
guides=[{"@type":"ListItem","position":i+1,"item":{"@type":"WebPage","@id":m['url']+"#webpage","url":m['url'],"name":m['name']+" at RC Chrysler Dodge Jeep Ram","description":m['covers']}} for i,m in enumerate(MODELS)]
cars=[]
for i,v in enumerate(V.values()):
    car={"@type":"Car","@id":v['vdp_url']+"#vehicle","name":"New "+v['title'],"url":v['vdp_url'],"image":v['image'],
         "brand":{"@type":"Brand","name":v['make']},"model":v['model'],"vehicleModelDate":v['title'][:4],
         "vehicleIdentificationNumber":v['vin'],"sku":v['stock'],"color":v['exterior'],"itemCondition":"https://schema.org/NewCondition",
         "mileageFromOdometer":{"@type":"QuantitativeValue","value":v['odometer_mi'],"unitCode":"SMI"},
         "offers":{"@type":"Offer","price":v['rc_price_usd'],"priceCurrency":"USD","availability":"https://schema.org/InStock","url":v['vdp_url'],"seller":ORG}}
    if v.get('trim'): car["vehicleConfiguration"]=v['trim']
    if v.get('interior'): car["vehicleInteriorColor"]=v['interior']
    cars.append({"@type":"ListItem","position":i+1,"item":car})
bl=[{"@type":"ListItem","position":i+1,"name":n,"item":(SITE+u) if u else PAGE} for i,(n,u) in enumerate(C['breadcrumb'])]
graph=[
 {"@type":"CollectionPage","@id":PAGE+"#webpage","url":PAGE,"name":C['h1'],"description":ANSWER[0]+" "+ANSWER[1],
  "inLanguage":"en-US","isPartOf":WEB,"about":ORG,"publisher":ORG,"author":{"@id":AUTH},"reviewedBy":{"@id":REV},
  "datePublished":C['date_published'],"dateModified":C['date_modified'],"breadcrumb":{"@id":PAGE+"#breadcrumb"},
  "mainEntity":{"@id":PAGE+"#model-guides"},"hasPart":{"@id":PAGE+"#in-stock-picks"},
  "significantLink":[m['url'] for m in MODELS]},
 {"@type":"Person","@id":AUTH,"name":W['name'],"jobTitle":W['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+W['image']},
 {"@type":"Person","@id":REV,"name":R['name'],"jobTitle":R['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+R['image']},
 {"@type":"BreadcrumbList","@id":PAGE+"#breadcrumb","itemListElement":bl},
 {"@type":"ItemList","@id":PAGE+"#model-guides","name":"New Jeep, Ram, Dodge and Chrysler model guides at RC Chrysler Dodge Jeep Ram","numberOfItems":len(MODELS),"itemListOrder":"https://schema.org/ItemListOrderAscending","itemListElement":guides},
 {"@type":"ItemList","@id":PAGE+"#in-stock-picks","name":"New vehicles in stock, featured by model","numberOfItems":len(cars),"itemListOrder":"https://schema.org/ItemListUnordered","itemListElement":cars},
]
ld={"@context":"https://schema.org","@graph":graph}
blockB='<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=1)+'\n</script>\n'
open('block-B.jsonld','w').write(blockB)
open('../blocks/block-B.jsonld','w').write(blockB)
json.dump([{'q':q,'a':a} for q,a in GENERAL_FAQ],open('../blocks/faq-box.json','w'),indent=1,ensure_ascii=False)

excluded=[v for v in ALL if not (v.get('include') and v['condition']=="New")]
bc=f"""# Block C: page fields (RC Chrysler Dodge Jeep Ram · Featured Models hub)

Paste targets: Pixel Motion page title, slug and META SEO fields. Built from `files/page.json`. The slug does not change (the page has been live since 12/10/2026, so its URL keeps what it has earned).

| Field | Value | Length |
|---|---|---|
| Page title (Pages list) | `{C['h1']}` | {len(C['h1'])} |
| Slug | `{SLUG}` | unchanged |
| Canonical | `{PAGE}` | |
| Meta Title | `{C['meta_title']}` | {len(C['meta_title'])} / 60 |
| Meta Description | `{C['meta_description']}` | {len(C['meta_description'])} / 155 |
| Nav | Move it under New as `{C['nav_label']}` | Sean places it |
| Visible breadcrumb / BreadcrumbList | `{' › '.join(n for n,u in C['breadcrumb'])}` | {len(C['breadcrumb'])} levels |

## Model guides linked ({len(MODELS)})
""" + "\n".join(f"- {m['brand']} · {m['name']} · {m['url']}" + (f" · picks: {', '.join(m['picks'])}" if m['picks'] else "") for m in MODELS) + f"""

## Units in this build ({len(V)} new, prices as of {ASOF})
""" + "\n".join(f"- New · {v['stock']} · {v['vin']} · {money(v['rc_price_usd'])} · {v['live_check']}" for v in V.values()) + \
"\n\n## Held out of this build\n" + "\n".join(f"- {v['condition']} · {v['stock']} · {v['vin']} · {v['live_check']}" for v in excluded) + "\n"
open('block-C.md','w').write(bc)
open('../blocks/block-C.md','w').write(bc)
open('../blocks/preview.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PREVIEW ONLY · RC Featured Models</title>'+blockB+'</head><body style="margin:0;padding:12px;font-family:Arial,Helvetica,sans-serif;background:#ffffff">'+blockA+'</body></html>')
print("built", len(blockA), "chars A;", len(blockB), "chars B;", len(MODELS), "guides;", len(V), "picks;", len(excluded), "held")
