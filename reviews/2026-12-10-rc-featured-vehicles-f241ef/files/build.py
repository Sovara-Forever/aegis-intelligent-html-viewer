#!/usr/bin/env python3
"""RC CDJR permanent Featured Vehicles page (VIN Driven units) -> blocks A/B/C + preview.
Data-driven: vehicles.json (units the manager picks; include=true units are built) + page.json (slug, phone, dates).
No network. Run from this folder:  python3 build.py && python3 qa.py && python3 layout.py
Outputs to ../blocks/."""
import json, html, os
os.makedirs('../blocks', exist_ok=True)
C=json.load(open('page.json'))
SITE=C['site']; SLUG=C['slug']; PAGE=SITE+SLUG; ASOF=C['prices_as_of']; DOC=C['doc_fee_usd']
PHONE_DISPLAY=C['phone_display']; PHONE_TEL=C['phone_tel']
RED="#e21d25"; DRED="#b8141b"; CHAR="#1f2325"
ALL=json.load(open('vehicles.json'))
V=[v for v in ALL if v.get('include')]
newv=[v for v in V if v['condition']=="New"]; usedv=[v for v in V if v['condition']=="Used"]
assert V, "no vehicles with include=true"
for v in V:
    for k in ('vin','stock','title','make','model','engine_line','exterior','interior','rc_price_usd','odometer_mi','highlight','qa_question','qa_answer','image','vdp_url'):
        assert v.get(k) not in (None,''), (v.get('stock'),k)
    assert len(v['vin'])==17, v['stock']
DRIVE_URL={"AWD":"https://schema.org/AllWheelDriveConfiguration","4x4":"https://schema.org/FourWheelDriveConfiguration","FWD":"https://schema.org/FrontWheelDriveConfiguration","RWD":"https://schema.org/RearWheelDriveConfiguration"}
DRIVE_TXT={"AWD":"All-wheel drive","4x4":"4x4","FWD":"Front-wheel drive","RWD":"Rear-wheel drive"}
E=lambda s: html.escape(s, quote=True)
def money(n): return "${:,}".format(n)
def shown(v): return v['rc_price_usd'] if v['condition']=='New' else v['retail_usd']+DOC
def plural(n,w): return f"{n} {w}" + ("" if n==1 else "s")

FONT="font-family:inherit;"
BTN=("display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:12px 18px;border-radius:10px;font-weight:700;font-size:16px;line-height:1.2;text-decoration:none;text-align:center;")
PRICE_LINE_NEW=f"RC Price as of {ASOF} &#183; includes ${DOC} doc fee &#183; plus tax, title and license"
PRICE_LINE_USED=f"Price as of {ASOF} &#183; includes ${DOC} doc fee &#183; plus tax, title and license"
def card(i,v):
    new=v['condition']=="New"
    chip_bg=RED if new else CHAR
    alt=f"{v['condition']} {v['title']} in {v['exterior']}, stock {v['stock']}, at RC Chrysler Dodge Jeep Ram in Newell WV"
    load="eager" if i==0 else "lazy"
    rows=[("Miles","{:,}".format(v['odometer_mi'])),("Engine",v['engine_line'])]
    if v.get('drive'): rows.append(("Drive",DRIVE_TXT[v['drive']]))
    rows+=[("Exterior",v['exterior']),("Interior",v['interior'])]
    grid="".join(f'<div style="min-width:0"><span style="display:block;font-size:12px;color:#555555;text-transform:uppercase;letter-spacing:.04em">{E(k)}</span><span style="display:block;font-size:14px;color:#111111;font-weight:600;overflow-wrap:anywhere">{E(val)}</span></div>' for k,val in rows)
    return (f'<article style="background:#ffffff;border:1px solid #e0e0e0;border-radius:12px;box-shadow:0 1px 2px rgba(16,24,40,.06);overflow:hidden;display:flex;flex-direction:column;min-width:0">'
     f'<a href="{E(v["vdp_url"])}" style="position:relative;display:block;background:#f8f8f8"><img src="{E(v["image"])}" alt="{E(alt)}" width="800" height="600" loading="{load}" style="display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border:0"><span style="position:absolute;top:10px;left:10px;background:{chip_bg};color:#ffffff;font-size:12px;font-weight:700;padding:5px 10px;border-radius:999px;text-transform:uppercase;letter-spacing:.05em">{v["condition"]}</span></a>'
     f'<div style="padding:16px;display:flex;flex-direction:column;gap:10px;flex:1">'
     f'<h3 style="margin:0;color:#111111;font-size:clamp(18px,4.6vw,20px);line-height:1.25">{E(v["title"])}</h3>'
     f'<p style="margin:0;font-size:13px;color:#555555;overflow-wrap:anywhere">Stock {E(v["stock"])} &#183; VIN {E(v["vin"])}</p>'
     f'<p style="margin:0"><span style="display:inline-block;background:#fdecec;color:{DRED};font-size:13px;font-weight:700;padding:4px 10px;border-radius:999px">{E(v["highlight"])}</span></p>'
     f'<p style="margin:0;font-size:28px;font-weight:800;color:#111111;line-height:1.1">{money(shown(v))}</p>'
     f'<p style="margin:0;font-size:12px;color:#555555;line-height:1.4">{PRICE_LINE_NEW if new else PRICE_LINE_USED}</p>'
     +('' if new else f'<p style="margin:0;font-size:14px;color:#111111;line-height:1.45;background:#fdecec;border-radius:8px;padding:8px 10px"><strong>RC Price {money(v["rc_price_usd"])}</strong> with in-house financing, a trade-in, loyalty or affiliate status (RC Assistance Discount). See dealer for details.</p>')+
     f''
     f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 12px;background:#f8f8f8;border-radius:10px;padding:12px">{grid}</div>'
     f'<div style="border:1px solid #e0e0e0;border-radius:10px;background:#ffffff;padding:12px 14px"><h4 style="margin:0 0 6px;font-size:15px;font-weight:700;color:#111111;line-height:1.4">{E(v["qa_question"])}</h4><p style="margin:0;font-size:14px;color:#333333;line-height:1.55">{E(v["qa_answer"])}</p></div>'
     f'<a href="{E(v["vdp_url"])}" style="{BTN}margin-top:auto;width:100%;background:{RED};color:#ffffff">See Today&#39;s Price &amp; Photos</a>'
     f'</div></article>')

GRID='display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:18px;margin:0 0 28px'
H2=f'margin:0 0 16px;padding-bottom:8px;border-bottom:2px solid {RED};color:#111111;font-size:clamp(22px,5.5vw,28px);line-height:1.2'
H3S='margin:0 0 8px;color:#111111;font-size:18px;line-height:1.3'
P='margin:0 0 14px;font-size:16px;color:#333333;line-height:1.6'
LINK=f'color:{RED};font-weight:600;text-decoration:underline'
lo=min(v['rc_price_usd'] for v in V)

GENERAL_FAQ=[
("Is this the whole RC inventory?",f"No. These are {plural(len(V),'vehicle')} our managers picked from our lot in Newell. Our full new and used inventory pages show every vehicle we have today."),
("What does the price on each card include?",f"The RC Price includes the ${DOC} doc fee. Tax, title and license are extra. New-vehicle RC Prices include the manufacturer incentives listed on each vehicle's detail page; some apply to retail purchases only and can change or end. On used vehicles, the big number is the price any buyer pays; the lower RC Price applies with in-house financing, a trade-in, loyalty or affiliate status."),
("Can I trade in my current vehicle?","Yes. Start on our Value Your Trade page, or bring your vehicle to 845 Washington St in Newell and we will appraise it."),
("Can I apply for financing before I visit?","Yes. Our Get Pre-Approved page lets you apply for financing online before you come in."),
("How often does this list change?",f"Our sales managers update this list as vehicles sell. The prices on this page were checked on {ASOF}. Each vehicle's detail page always shows today's price."),
("How do I check a VIN for open recalls?","Enter the 17-character VIN at nhtsa.gov/recalls. Every VIN on this page is printed on its card and in the disclaimer below."),
]
FAQ_LINKS={0:f' <a href="{SITE}/inventory/new/" style="{LINK}">New inventory</a> &#183; <a href="{SITE}/inventory/used/" style="{LINK}">Used inventory</a>',
 2:f' <a href="{SITE}/value-your-trade/" style="{LINK}">Value Your Trade</a>',3:f' <a href="{SITE}/get-pre-approved/" style="{LINK}">Get Pre-Approved</a>',
 5:' <a href="https://www.nhtsa.gov/recalls" style="'+LINK+'" rel="noopener">nhtsa.gov/recalls</a>'}
def faq_block():
    out=[]
    for i,(q,a) in enumerate(GENERAL_FAQ):
        first,rest=a.split(". ",1) if ". " in a else (a,"")
        first=first if first.endswith(".") else first+"."
        body=f'<strong>{E(first)}</strong>'+(" "+E(rest) if rest else "")
        out.append(f'<div style="border-top:1px solid #e0e0e0;padding:14px 0"><h3 style="{H3S}">{E(q)}</h3><p style="margin:0;font-size:15px;color:#333333;line-height:1.6">{body}</p>'+(f'<p style="margin:8px 0 0;font-size:15px">{FAQ_LINKS[i].strip()}</p>' if i in FAQ_LINKS else '')+'</div>')
    return "".join(out)

by={v['stock']:v for v in V}
def cmp_row(label,items):
    cells="".join(f'<div style="flex:1 1 140px;min-width:0;background:#ffffff;border:1px solid #e0e0e0;border-radius:10px;padding:12px"><span style="display:block;font-size:13px;color:#555555">{E(t)}</span><span style="display:block;font-size:20px;font-weight:800;color:#111111">{p}</span><span style="display:block;font-size:13px;color:#333333">{E(s)}</span></div>' for t,p,s in items)
    return f'<div style="margin:0 0 18px"><h3 style="{H3S}">{E(label)}</h3><div style="display:flex;flex-wrap:wrap;gap:10px">{cells}</div></div>'
def comparisons():
    out=[]
    for c in C.get('comparisons',[]):
        units=[by[s] for s in c['stocks'] if s in by]
        if len(units)<2 or len(units)<len(c['stocks']) and len(c['stocks'])==2: continue
        units=sorted(units,key=shown)
        items=[(f"{u['condition']} {u['title'][:4]} · {u['stock']} · {u['odometer_mi']:,} miles" if u['condition']=='Used' else f"{u['title']} · {u['stock']}",money(shown(u)),u['engine_line']) for u in units]
        s=cmp_row(c['title'],items)
        if len(units)==2:
            diff=shown(units[1])-shown(units[0])
            note=(c.get('cheaper_note','')+' ' if c.get('cheaper_note') else '')+f"The {units[0]['title']} is {money(diff)} less."
            s+=f'<p style="margin:-8px 0 18px;font-size:14px;color:#333333">{E(note)}</p>'
        out.append(s)
    if not out: return ''
    return ''.join(out)+f'<p style="margin:0 0 6px;font-size:12px;color:#555555">New prices are RC Prices and used prices are the price any buyer pays, as of {ASOF}, including the ${DOC} doc fee. Tax, title and license are extra.</p>'
CMP=comparisons()

ANSWER=(f"RC Chrysler Dodge Jeep Ram in Newell, WV is featuring {plural(len(V),'vehicle')} picked by our managers: {len(newv)} new and {len(usedv)} used.",
 f"Every card shows the stock number, VIN, mileage and price as of {ASOF}, with a link to the vehicle's detail page for today's price and photos.")
CHIP=f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:48px;padding:6px 8px;border-radius:999px;font-weight:700;font-size:14px;line-height:1.2;text-align:center;text-decoration:none;'
stat=lambda big,small: f'<div style="flex:1 1 0;min-width:0;background:rgba(255,255,255,.12);border-radius:10px;padding:8px 10px"><span style="display:block;font-size:clamp(15px,4.4vw,20px);font-weight:800;color:#ffffff;line-height:1.15">{big}</span><span style="display:block;font-size:12px;color:#f1f1f1;line-height:1.3">{small}</span></div>'
author=lambda name,role,img,label: f'<div style="display:flex;align-items:center;gap:12px;flex:1 1 240px;min-width:0"><img src="{img}" alt="{E(name)}, {E(role)} at RC Chrysler Dodge Jeep Ram" width="64" height="64" loading="lazy" style="width:64px;height:64px;border-radius:50%;object-fit:cover;flex:0 0 64px"><div style="min-width:0"><span style="display:block;font-size:12px;color:#555555;text-transform:uppercase;letter-spacing:.05em">{label}</span><a href="{SITE}/meet-the-staff/" style="{LINK};font-size:16px;display:flex;align-items:center;min-height:48px">{E(name)}</a><span style="display:block;font-size:14px;color:#333333">{E(role)}</span></div></div>'
disc_list="; ".join(f"{v['condition']} {v['title']}, stock {v['stock']}, VIN {v['vin']}" for v in V)
W=C['authors']['writer']; R=C['authors']['reviewer']
sections=[]
if newv: sections+= [f'<section id="new" style="scroll-margin-top:90px"><h2 style="{H2}">New Jeep, Ram and Dodge Picks</h2>', f'<div style="{GRID}">', *[card(i,v) for i,v in enumerate(newv)], '</div></section>']
if usedv: sections+= [f'<section id="used" style="scroll-margin-top:90px"><h2 style="{H2}">Used Vehicle Picks</h2>', f'<div style="{GRID}">', *[card(len(newv)+i,v) for i,v in enumerate(usedv)], '</div></section>']
chips=(f'<a href="#new" style="{CHIP}background:{RED};color:#ffffff">New ({len(newv)})</a>' if newv else '')+(f'<a href="#used" style="{CHIP}background:{CHAR};color:#ffffff">Used ({len(usedv)})</a>' if usedv else '')
A=[
f'<div style="{FONT}color:#333333;max-width:1200px;margin:0 auto;box-sizing:border-box">',
f'<div style="background:linear-gradient(135deg,{CHAR} 0%,#3a1214 100%);border-left:6px solid {RED};border-radius:12px;padding:clamp(14px,4vw,24px);margin:0 0 14px;box-sizing:border-box"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#ffd5d6">RC Chrysler Dodge Jeep Ram &#183; Newell, WV</p><h1 style="margin:0 0 8px;color:#ffffff;font-size:clamp(24px,6.4vw,34px);line-height:1.15">{E(C["h1"])}</h1><p style="margin:0 0 12px;font-size:15px;color:#f1f1f1;line-height:1.45">Vehicles our managers picked, each with its stock number, VIN and dated price.</p><div style="display:flex;flex-wrap:wrap;gap:8px">{stat(plural(len(V),"vehicle"),"Picked from our lot")}{stat(f"{len(newv)} new &#183; {len(usedv)} used","Updated as they sell")}{stat("Prices checked",ASOF.split(",")[0])}</div></div>',
f'<nav aria-label="Breadcrumb" style="font-size:14px;color:#555555;margin:0 0 8px"><a href="{SITE}/" style="display:inline-flex;align-items:center;min-height:48px;color:{RED};text-decoration:none;font-weight:600">Home</a> &#8250; <span aria-current="page">{E(C["breadcrumb_label"])}</span></nav>',
f'<p style="margin:0 0 14px;font-size:15px;color:#333333;line-height:1.55"><strong>{E(ANSWER[0])}</strong> {E(ANSWER[1])}</p>',
f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,104px),1fr));gap:8px;margin:0 0 20px">{chips}<a href="{SITE}/contact-us/" style="{CHIP}background:#ffffff;color:#111111;border:2px solid {CHAR}">Schedule Test Drive</a><a href="{SITE}/get-pre-approved/" style="{CHIP}background:#ffffff;color:#111111;border:2px solid {CHAR}">Get Pre-Approved</a><a href="{SITE}/value-your-trade/" style="{CHIP}background:#ffffff;color:#111111;border:2px solid {CHAR}">Value Your Trade</a></div>',
*sections,
(f'<section style="margin:0 0 28px"><h2 style="{H2}">Quick Comparisons</h2>{CMP}</section>' if CMP else ''),
f'<section style="margin:0 0 28px"><h2 style="{H2}">Common Questions from Local Shoppers</h2>{faq_block()}</section>',
f'<section style="background:#f8f8f8;border-radius:12px;padding:16px;margin:0 0 20px;box-sizing:border-box"><div style="display:flex;flex-wrap:wrap;gap:16px">{author(W["name"],W["role"],SITE+W["image"],"Written by")}{author(R["name"],R["role"],SITE+R["image"],"Reviewed by")}</div><p style="margin:12px 0 0;font-size:13px;color:#555555">Prices checked {ASOF}.</p></section>',
f'<p style="{P}"><strong>RC Chrysler Dodge Jeep Ram</strong>, {E(C["address"])}. Phone: <a href="tel:{PHONE_TEL}" style="{LINK}">{E(PHONE_DISPLAY)}</a>. {E(C["hours_line"])} We serve Newell, Chester, Weirton, East Liverpool, Steubenville, Hancock County and the Tri-State area. <a href="{SITE}/location-directions/" style="{LINK}">Get directions</a>.</p>',
f'<p style="margin:0 0 8px;font-size:12px;color:#555555;line-height:1.55">Disclaimer: Prices shown are as of {ASOF} and include a ${DOC} doc fee. Tax, title and license are extra. New-vehicle RC Prices include manufacturer incentives listed on each vehicle&#39;s detail page; some apply to retail purchases only and may change or end. {E(C["used_discount_condition"])} Some dealer discounts may also require qualifying conditions; ask our sales team before you visit. All vehicles are subject to prior sale. Photos come from each vehicle&#39;s detail page and may not show the exact vehicle. Please confirm price, equipment and availability with our sales team. Vehicles featured: {E(disc_list)}.</p>',
'</div>']
blockA="".join(x for x in A if x)
assert "\n" not in blockA, "Pixel Motion needs one line"
open('../blocks/block-A.html','w').write(blockA)

ORG={"@id":SITE+"#organization"}; WEB={"@id":SITE+"#website"}
AUTH=PAGE+"#author-sean-broadbent"; REV=PAGE+"#reviewer-roger-wood"
items=[]
for i,v in enumerate(V):
    car={"@type":"Car","@id":v['vdp_url']+"#vehicle","name":f"{v['condition']} {v['title']}","url":v['vdp_url'],"image":v['image'],
         "brand":{"@type":"Brand","name":v['make']},"model":v['model'],"vehicleModelDate":v['title'][:4]}
    if v.get('trim'): car["vehicleConfiguration"]=v['trim']
    car.update({"vehicleIdentificationNumber":v['vin'],"sku":v['stock'],"color":v['exterior'],"vehicleInteriorColor":v['interior'],
        "itemCondition":"https://schema.org/NewCondition" if v['condition']=="New" else "https://schema.org/UsedCondition",
        "mileageFromOdometer":{"@type":"QuantitativeValue","value":v['odometer_mi'],"unitCode":"SMI"}})
    if v.get('drive'): car["driveWheelConfiguration"]=DRIVE_URL[v['drive']]
    t=v['engine_line'].split(", ")
    if len(t)>1: car["vehicleTransmission"]=t[1]
    items.append({"@type":"ListItem","position":i+1,"item":car})
faq=list(GENERAL_FAQ)
json.dump([{'q':q,'a':a} for q,a in faq],open('../blocks/faq-box.json','w'),indent=1,ensure_ascii=False)
graph=[
 {"@type":"CollectionPage","@id":PAGE+"#webpage","url":PAGE,"name":C['h1'],"description":ANSWER[0]+" "+ANSWER[1],
  "inLanguage":"en-US","isPartOf":WEB,"about":ORG,"publisher":ORG,"author":{"@id":AUTH},"reviewedBy":{"@id":REV},"datePublished":C['date_published'],"dateModified":C['date_modified'],
  "breadcrumb":{"@id":PAGE+"#breadcrumb"},"mainEntity":{"@id":PAGE+"#itemlist"}},
 {"@type":"Person","@id":AUTH,"name":W['name'],"jobTitle":W['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+W['image']},
 {"@type":"Person","@id":REV,"name":R['name'],"jobTitle":R['role'],"worksFor":ORG,"url":SITE+"/meet-the-staff/","image":SITE+R['image']},
 {"@type":"BreadcrumbList","@id":PAGE+"#breadcrumb","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":C['breadcrumb_label'],"item":PAGE}]},
 {"@type":"ItemList","@id":PAGE+"#itemlist","name":"Featured new and used vehicles at RC Chrysler Dodge Jeep Ram","numberOfItems":len(V),"itemListOrder":"https://schema.org/ItemListUnordered","itemListElement":items},
]
ld={"@context":"https://schema.org","@graph":graph}
blockB='<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=1)+'\n</script>\n'
open('../blocks/block-B.jsonld','w').write(blockB)
json.dump(ld,open('../blocks/block-B.json','w'),ensure_ascii=False,indent=1)

excluded=[v for v in ALL if not v.get('include')]
bc=f"""# Block C: page fields (RC Chrysler Dodge Jeep Ram · Featured Vehicles, permanent page)

Paste targets: Pixel Motion page title, slug and META SEO fields. Built from `build/page.json`. No dates or counts in any field below, so they never go stale when units rotate.

| Field | Value | Length |
|---|---|---|
| Page title (Pages list) | `{C['h1']}` | {len(C['h1'])} |
| Slug | `{SLUG}` | permanent |
| Canonical | `{PAGE}` | |
| Meta Title | `{C['meta_title']}` | {len(C['meta_title'])} / 60 |
| Meta Description | `{C['meta_description']}` | {len(C['meta_description'])} / 155 |
| Nav label (top level) | `{C['nav_label']}` | Sean places it |
| Visible breadcrumb / BreadcrumbList | `Home › {C['breadcrumb_label']}` | 2 levels, numeric positions |

## Units in this build ({len(V)}: {len(newv)} new, {len(usedv)} used, prices as of {ASOF})
""" + "\n".join(f"- {v['condition']} · {v['stock']} · {v['vin']} · {money(v['rc_price_usd'])} · {v['live_check']}" for v in V) + \
("\n\n## Held out of this build (include=false in vehicles.json)\n" + "\n".join(f"- {v['condition']} · {v['stock']} · {v['vin']} · {v['live_check']}" for v in excluded) if excluded else "") + "\n"
open('../blocks/block-C.md','w').write(bc)
open('../blocks/preview.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PREVIEW ONLY · RC Featured Vehicles</title>'+blockB+'</head><body style="margin:0;padding:12px;font-family:Arial,Helvetica,sans-serif;background:#ffffff">'+blockA+'</body></html>')
print("built", len(blockA), "chars A;", len(blockB), "chars B;", len(V), "units;", len(excluded), "held")
