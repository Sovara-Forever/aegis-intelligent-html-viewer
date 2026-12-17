// Paste panel for the Page Review kit. Static, no server.
// Loaded by review.js only when meta.json has a "paste" block.
// Shows every field the CMS needs, in paste order, each with a Copy button and a length check.
// It never edits a page. Copy buttons copy text to the clipboard; Sean pastes.
(async function(){
  const base='../../';
  const meta=await (await fetch('meta.json',{cache:'no-store'})).json();
  const p=meta.paste; if(!p) return;
  const raw=await (await fetch('page.html',{cache:'no-store'})).text();
  const mk=raw.match(/<!--PASTE-BODY-START-->([\s\S]*?)<!--PASTE-BODY-END-->/);
  const body=mk?mk[1]:raw;
  let steps=p.steps||[], so={};
  try{ const cms=await (await fetch(base+'cms-rules/'+meta.cms_rules+'.json',{cache:'no-store'})).json();
    so=(cms.stores||{})[meta.store]||{}; if(!steps.length) steps=so.paste_steps||cms.paste_steps||[]; }catch(e){}

  const css=document.createElement('style');
  css.textContent='.paste{grid-column:1/-1;background:#1e293b;border-radius:6px;padding:12px 16px}'+
    '.paste h2{font-size:15px;color:#c4b5fd;margin:0 0 4px}.paste .sub{font-size:12px;color:#94a3b8;margin:0 0 10px}'+
    '.paste ol.steps{margin:0 0 12px 18px;padding:0}.paste ol.steps li{margin:3px 0}'+
    '.paste .f{display:grid;grid-template-columns:200px minmax(0,1fr) auto;gap:8px;align-items:start;border-top:1px solid #334155;padding:8px 0}'+
    '.paste .k{color:#94a3b8;font-weight:600}.paste .v{white-space:pre-wrap;word-break:break-word;background:#0f172a;border-radius:4px;padding:6px 8px;max-height:160px;overflow:auto;font-size:13px}'+
    '.paste .n{font-size:11px;margin-top:4px}.paste .n.over{color:#fca5a5;font-weight:700}.paste .n.okc{color:#86efac}'+
    '.paste button.cp{white-space:nowrap}.paste button.cp.done{background:#166534}'+
    '.paste .faq{border-top:1px dashed #334155;padding-top:6px;margin-top:6px}'+
    '@media(max-width:760px){.paste .f{grid-template-columns:1fr}}';
  document.head.appendChild(css);

  const esc=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const fields=[];
  // limit = max characters, or [min,max]; kw = [min,max] comma-separated items (meta pack in the client standards files).
  const add=(label,value,limit,note,kw)=>{ if(value===undefined||value===null||value==='') return; fields.push({label,value:String(value),limit,note,kw}); };
  add('Post title (H1 / title field)',p.post_title,null);
  add('URL slug',p.slug,null);
  add('Publish date',p.publish_date,null,'The publish date can set the URL on some CMSs; match it to the JSON-LD dates.');
  add('Expected URL',p.expected_url,null);
  add('Category',p.category,null);
  add('Focus keyphrase',p.focus_keyphrase,null,'One per page; must differ from sibling pages (no cannibalization).');
  add('Meta title',p.meta_title,59,'Under 60 characters.');
  add('Meta description',p.meta_description,[140,155]);
  add('Meta keywords',p.meta_keywords,null,'Comma list.',[10,15]);
  add('Facebook / OG title',p.og_title,64,'Under 65 characters.');
  add('Facebook / OG description',p.og_description,[120,160]);
  if(meta.cms_rules==='pixel-motion'){ if(p.og_image) add('Image (HTML only)',p.og_image,null,'PixelMotion (Sean 12/17): pictures go only in the HTML body. Leave every "Upload image" box empty, including Facebook and Twitter image.'); }
  else add('Facebook / OG image URL',p.og_image,null,'Site-hosted image. Paste into the FB image box (and Twitter image where the CMS has one).');
  add('Twitter title',p.twitter_title,64);
  add('Twitter description',p.twitter_description,[120,160]);
  add('Facebook keywords (comma-separated)',p.og_keywords,null);
  add('Excerpt',p.excerpt,300);
  add('Featured image alt',p.image_alt,125);
  add('Body (paste exactly)',body.trim(),null, meta.cms_rules==='pixel-motion'?'One line, no line breaks. Custom HTML block, Text tab.':meta.cms_rules==='dealer-com'?'Paste into BOTH the Desktop and Mobile content fields (source view).':null);
  add('GBP post',p.gbp_post,1500);

  const sec=document.createElement('section'); sec.className='paste';
  let h='<h2>Paste panel</h2><p class="sub">Copy each field in order. Nothing here pastes or publishes by itself. '+
        (p.status_note?esc(p.status_note):'')+'</p>';
  if(so.standards) h+='<p class="sub">Client standards (read first, PS-17): <code>'+esc(so.standards)+'</code> in the project folder. Update it when this paste teaches a new fact.</p>';
  if(steps.length) h+='<h3 style="font-size:13px;color:#94a3b8;margin:6px 0">Steps for '+esc(meta.cms)+'</h3><ol class="steps">'+steps.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ol>';
  fields.forEach((f,i)=>{
    const len=f.value.length, rng=Array.isArray(f.limit), mx=rng?f.limit[1]:f.limit, mn=rng?f.limit[0]:0;
    const over=mx&&(len>mx||len<mn), nk=f.kw?f.value.split(',').filter(x=>x.trim()).length:0, kbad=f.kw&&(nk<f.kw[0]||nk>f.kw[1]);
    h+='<div class="f"><div class="k">'+esc(f.label)+(f.note?'<div class="n">'+esc(f.note)+'</div>':'')+'</div>'+
       '<div><div class="v" id="pv'+i+'">'+esc(f.value)+'</div>'+
       (mx?'<div class="n '+(over?'over':'okc')+'">'+len+' / '+(rng?mn+'-'+mx:mx)+' characters'+(over?(len>mx?' (too long)':' (too short)'):'')+'</div>':
        f.kw?'<div class="n '+(kbad?'over':'okc')+'">'+nk+' keywords (target '+f.kw[0]+'-'+f.kw[1]+')</div>':'<div class="n">'+len+' characters</div>')+
       '</div><button class="cp" data-i="'+i+'">Copy</button></div>';
  });
  if(Array.isArray(p.faq)&&p.faq.length){
    const fq=so.faq_schema==='in-graph'?'FAQPage ships in our JSON-LD. Leave the PM "FAQ Schema" box EMPTY (pairs shown for reference).':
             so.faq_schema==='pm-box'?'For the PM "FAQ Schema" box. Do not add FAQPage to the page JSON-LD.':'';
    h+='<div class="f"><div class="k">FAQ pairs'+(fq?'<div class="n">'+fq+'</div>':'')+'</div><div>';
    p.faq.forEach(q=>{ const qi=fields.length, ai=qi+1;
      fields.push({value:q.q},{value:q.a});
      h+='<div class="faq"><div class="v" id="pv'+qi+'">'+esc(q.q)+'</div><button class="cp" data-i="'+qi+'" style="margin:4px 0">Copy question</button>'+
         '<div class="v" id="pv'+ai+'">'+esc(q.a)+'</div><button class="cp" data-i="'+ai+'" style="margin:4px 0">Copy answer</button></div>'; });
    h+='</div><div></div></div>';
  }
  sec.innerHTML=h;
  const team=document.querySelector('#team .team-body'), main=document.querySelector('main');
  if(team) team.insertBefore(sec,team.firstChild); else main.insertBefore(sec,main.firstChild);
  sec.addEventListener('click',async e=>{ const b=e.target.closest('button.cp'); if(!b) return;
    const v=fields[+b.dataset.i].value;
    try{ await navigator.clipboard.writeText(v); }catch(err){ const t=document.createElement('textarea'); t.value=v; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); }
    const old=b.textContent; b.textContent='Copied'; b.classList.add('done'); setTimeout(()=>{b.textContent=old;b.classList.remove('done');},1400); });
})().catch(e=>{ const r=document.getElementById('rules'); if(r) r.textContent+=' · Paste panel error: '+e; });
