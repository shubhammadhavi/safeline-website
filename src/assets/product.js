;(()=>{
const [categories,products,extension]=JSON.parse($('catalog-data').textContent)
const anchors={3:'street',42:'mast',1:'industrial',39:'switchgear',23:'distribution',44:'poles',20:'earthing',37:'backup',28:'panels'}
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')
const paths={
 search:'M17 17l5 5M19 11a8 8 0 1 1-16 0 8 8 0 0 1 16 0',
 quote:'M8 4H4v18h16V4h-4M8 2h8v5H8zM8 12h8M8 16h5',
 upload:'M12 16V3m-5 5 5-5 5 5M4 15v6h16v-6',
 talk:'M3 17V9a9 9 0 0 1 18 0v8h-4v-7h4M3 10h4v7H3m17 1q0 4-8 4',
 all:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
 0:'M8 17c0-5-3-4-3-9a7 7 0 0 1 14 0c0 5-3 4-3 9zM9 20h6m-5 3h4',
 1:'M12 2 3 6v6q0 6 9 10 9-4 9-10V6zM8 12l3 3 5-6',
 2:'M3 3v5h6V3M6 8v7a5 5 0 0 0 10 0V8m-3 0h6V3h-6z',
 3:'M12 2v11M3 13h18M6 17h12M9 21h6',
 4:'M3 7h18v13H3zM6 7V3m6 4V3m6 4V3M7 10v7m5-7v7m5-7v7',
 5:'M4 3h16v18H4zM8 8h8m-8 4h1m6 0h1m-8 4h8',
 6:'M14 2 4 14h7l-1 8 10-12h-7z',
 plus:'M12 5v14M5 12h14', close:'M5 5l14 14M5 19 19 5'
}
const icon=k=>`<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"><path d="${paths[k]}"/></svg>`
document.querySelectorAll('[data-icon]').forEach(el=>el.innerHTML=icon(el.dataset.icon))
const terms=`<p>Materials are sourced to order. Safeline confirms availability, specifications and lead times before accepting an order. Advance payment only.</p><p>Pricing depends on specifications, quantity, location and scope. Freight depends on the material and destination. Installation, testing and commissioning are quoted separately.</p><p>Manufacturer warranty terms apply. Safeline remains your contact for technical assistance, defective material support and warranty coordination.</p>`
$('terms').innerHTML=terms
let storage
try { storage=window.sessionStorage } catch { storage={} }
function stored(key){try{const list=JSON.parse(storage[key]);return Array.isArray(list)?list:[]}catch{return []}}
let category=-1,spec='',cart=stored('projectCart'),recent=stored('projectRecent')
let info={},files=[],editing=-1,current,consult=false,view=''
const find=id=>products.find(p=>p.id===Number(id))
const cat=p=>[categories[p.c][0],...p.service]
// Keep saved drafts for the previous catalogue separate from project enquiries.
cart=cart.filter(l=>l&&Number.isSafeInteger(Number(l.qty))&&Number(l.qty)>0&&(!l.id||(find(l.id)?.choices.includes(l.variant)&&Number(l.qty)>=find(l.id).minimum)))
recent=recent.filter(find)
const photo=p=>'img/procurement/'+p.id+'.webp'
const button=(action,label,id='',cls='')=>`<button type="button" data-act="${action}" data-id="${id}" class="${cls}">${label}</button>`
function save(){
 try{storage.projectCart=JSON.stringify(cart)}catch{}
 $('basket').className='btn btn-line'+(cart.length?' has-items':'')
 $('basket').innerHTML=icon('quote')+' My quote <b>'+cart.length+'</b>'
}
function specSelect(){
 const subset=products.filter(p=>category<0||p.c===category)
 const specs=[...new Set(subset.flatMap(p=>p.choices))].sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))
 return `<select aria-label="Specification" class="${spec?'has-filter':''}" data-spec><option value="">All specifications</option>${specs.map(v=>`<option ${spec===v?'selected':''}>${v}</option>`).join('')}</select>`
}
function filters(){
 return '<h3>Categories</h3>'+['All products',...categories.map(c=>c[0])].map((name,i)=>button('category',icon(i===8?4:i===9?6:i?i-1:'all')+name+'<small>'+(i?products.filter(p=>p.c===i-1).length:products.length)+'</small>',i-1,category===i-1?'selected':'')).join('')+
 '<label>Specification'+specSelect()+'</label>'+button('reset','Clear filters')
}
function links(list){
 return '<div class="links">'+list.map(p=>button('product',`<img src='${photo(p)}' alt="">${p.name}`,p.id)).join('')+'</div>'
}
function historyList(){
 $('recent').innerHTML=recent.length?'<h2>Recently viewed</h2>'+links(recent.map(find)):''
}
const norm=s=>s.toLowerCase().replace(/²/g,'2').replace(/[^a-z0-9]+/g,'')
function render(){
 const query=$('q').value.trim().split(/\s+/).map(norm)
 const list=products.filter(p=>{
 const content=norm([p.name,cat(p)[0],p.option,...p.choices,...Object.entries(p.specs).flat()].join(' '))
 return (category<0||p.c===category)&&(!spec||p.choices.includes(spec))&&query.every(w=>content.includes(w))
 })
 if($('sort').selectedIndex)list.sort((a,b)=>a.name.localeCompare(b.name)*($('sort').selectedIndex===1?1:-1))
 $('heading').textContent=category<0?'All products':categories[category][0]
 $('count').textContent=list.length
 $('filters').innerHTML=`<select aria-label="Category" class="${category>=0?'has-filter':''}" data-category>`+['All categories',...categories.map(c=>c[0])].map((v,i)=>`<option value="${i-1}" ${category===i-1?'selected':''}>${v}</option>`).join('')+'</select>'+specSelect()
 $('active').innerHTML=(spec||$('q').value||category>=0)?button('reset',esc([category>=0?categories[category][0]:'',spec,$('q').value].filter(Boolean).join(' · '))+' ×'):''
 $('cards').innerHTML=list.map(p=>`<a class="product-link" id="${anchors[p.id]||'item-'+p.id}" href="?item=${p.id}" data-act="product" data-id="${p.id}" aria-label="Configure and quote ${p.name}">
 <span><strong>${p.name}</strong>${p.id===29?'PCC / MCC':p.choices[0]+' – '+p.choices.at(-1)} · ${p.minimum>1?"Min. "+p.minimum+" "+p.unit:Object.values(p.specs)[0]}
 <svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18m-8-8 8 8-8 8"/></svg></span>
 <img loading="lazy" src='${photo(p)}' alt=""></a>`).join('')||'<div class="empty"><h3>No matching products</h3>'+button('reset','Clear filters')+button('custom','Request an unlisted item')+'</div>'
 historyList()
}
const modal=$('modal')
function show(step,title,body,actions=''){
 if(view==='review')removeCheck()
 view=step
 modal.innerHTML=`<div class="row cap"><h2 id="title">${title}</h2><button type="button" aria-label="Close" data-act="close">${icon('close')}</button></div><form id="workflow" method="post"><div class="inside">${body}</div>${actions?'<div class="row actions">'+actions+'</div>':''}</form>`
 if(!modal.open)modal.showModal()
 modal.scrollTop=0
 modal.querySelector('.cap button').focus({preventScroll:true})
}
const submit=label=>'<button class="btn btn-red">'+label+'</button>'
const field=(key,label,type='text',required=false,value=info[key]||'',extra='')=>`<label>${label}${required?' *':''}<input name="${key}" type="${type}" value="${esc(value)}" ${required?'required':''} ${type==='text'?'pattern=".*\\S.*"':''} ${extra}></label>`
const select=(key,label,values,value=info[key])=>`<label>${label}<select name="${key}">${values.map(v=>`<option ${value===v?'selected':''}>${esc(v)}</option>`).join('')}</select></label>`
const note=(key,label,value=info[key])=>`<label class="wide">${label}<textarea name="${key}" rows="2">${esc(value)}</textarea></label>`
const qty=(value,minimum=1)=>field('qty','Quantity','number',true,value??minimum,`min="${minimum}" max="9999999" step="1"`)
function detail(p,index=-1){
 current=p;editing=index
 let line=cart[index]||{}
 recent=[p.id,...recent.filter(n=>n!==p.id)].slice(0,4)
 try{storage.projectRecent=JSON.stringify(recent)}catch{};historyList()
 let gallery=p.photo?[photo(p),'img/photos/'+p.photo+'.webp']:[photo(p)]
 show('detail',p.name,`<div class="pair"><div><div class="shot big"><img id="mainPhoto" src='${photo(p)}' alt="${p.name}"></div>
 <small id="caption">${p.siteImage?"Illustrative site photograph":"Illustrative rendering · Final model may vary"}</small>
 ${gallery.length>1?gallery.map((src,i)=>button('image','<img width="52" height="46" src='+src+' alt="'+(i?'Site example':'Product illustration')+'">',i,'thumb')).join(''):''}
 <dl>${Object.entries(p.specs).map(([k,v])=>'<dt>'+k+'</dt><dd>'+v+'</dd>').join('')}</dl></div>
 <div><small>${cat(p)[0]}</small>${select('variant',p.option,p.choices,line.variant ?? spec)}${qty(line.qty,p.minimum).replace('Quantity','Quantity ('+p.unit+')'+(p.minimum>1?' · Minimum '+p.minimum:''))}${field('make','Preferred manufacturer','text',false,line.make||'')}${note('details',({38:'Demand (kVA), site layout and transformer scope',37:'Backup load, run time and changeover requirements',39:'Feeder arrangement and indoor or outdoor location',41:'Number of charging bays and available site load',42:'Yard dimensions and required illumination',43:'Utility requirements and CT ratio',44:'Route length, spans and pole count',45:'Tray profile, support spacing and bends'})[p.id]||'Additional specifications',line.details||'')}</div></div>
 ${p.c===1?'<p>Specify the site zone, gas group and temperature class. Suitability and certification require review before selection.</p>':''}
 <p>Request supply only or include delivery and site work. Availability and lead time require confirmation. Advance payment only.</p>
 <b>Related service</b> · <a href='${cat(p)[2]}${extension}' target="_blank">${cat(p)[1]} ↗</a>
 <h3>Related products</h3>${links(products.filter(x=>x.c===p.c&&x!==p).slice(0,2))}`,
 button(index<0?'close':'basket',index<0?'Continue browsing':'Cancel')+submit(index<0?'Add to quotation':'Save changes'))
}
function upload(){
 return `<label class="wide">BOQ, drawings or specifications<input id="files" type="file" multiple accept=".pdf,.jpg,.jpeg,.png"></label><div class="wide" id="fileList"></div><small class="wide">Up to 3 PDF, JPEG or PNG files, 3 MB total. Export spreadsheets and drawings as PDF.</small><small class="wide upload-error" role="alert" id="upload-error"></small>`
}
function fileList(){
 $('fileList').innerHTML=files.map((f,i)=>button('removeFile',esc(f.name)+' ×',i)).join('')
}
function custom(index=-1){
 editing=index
 let l=cart[index]||{}
 show('custom','Custom requirement',`<p>For a complete material list, enter a project name and select your BOQ.</p><div class="pair">
 ${field('name','Product or project','text',true,l.name||'')}${field('make','Preferred manufacturer','text',false,l.make||'')}${qty(l.qty)}${select('unit','Unit',['lot','pcs','m','kits','units','kg','sets'],l.unit)}
 ${select('handling','Handling',['Standard','Heavy equipment'],l.handling)}${note('details','Technical specifications',l.details||'')}${upload()}</div>`,button('basket','Back')+submit(index<0?'Add to quotation':'Save changes'))
 fileList()
}
function displayUnit(line){
 const singular={units:'unit',pcs:'pc',sets:'set',kits:'kit',routes:'route',sites:'site'}
 if(Number(line.qty)===1)return singular[line.unit]||line.unit
 return line.unit==='lot'?'lots':line.unit
}
function lines(editable){
 return cart.map((l,i)=>`<div class="line row">${l.id?'<img src='+photo(find(l.id))+' alt="">':icon('quote')}<div><b>${esc(l.name)}</b><br>${esc([l.variant,l.handling,l.make,l.details].filter(Boolean).join(' · '))}<br><strong>${esc(l.qty)} ${esc(displayUnit(l))}</strong></div>${editable?'<div>'+button('edit','Edit',i)+button('remove','Remove',i)+'</div>':''}</div>`).join('')
}
function basket(){
 show('basket','My quotation ('+cart.length+')',(cart.length?lines(true):'<p>Your quotation is empty. Choose a product or add a material list.</p>')+
 button('custom',icon('plus')+' Add custom requirement')+(cart.length?upload()+'<p>Advance payment only. Availability and delivery dates are confirmed before order acceptance.</p>':''),button('close','Browse products')+button(cart.length?'request':'consult',cart.length?'Request quotation':'Request consultation','','btn btn-red'))
 if(cart.length)fileList()
}
const scopes=['Material supply only','Material supply with delivery','Supply, delivery, installation and testing']
const heavy=()=>cart.some(l=>find(l.id)?.heavy||l.handling==='Heavy equipment')
function scopeFields(){
 const delivery=info.scope!==scopes[0], install=info.scope===scopes[2]
 $('dynamic').innerHTML=(delivery?field('address','Delivery location','text',true)+field('pin','PIN code','text',true,info.pin,'pattern="[1-9][0-9]{5}" inputmode="numeric" title="Six-digit PIN code"')+
 select('access','Site accessibility',['To be confirmed','Truck access','Restricted access','No truck access'])+
 select('unload','Loading and unloading',['Confirm handling arrangements','Include loading and unloading','Customer will unload']):field('pickup','Collection location preference'))+
 field('date',delivery?'Required delivery date':'Required collection date','date',false,info.date,'min="'+new Date(Date.now()+19800000).toISOString().slice(0,10)+'"')+
 (install?note('install','Installation and testing requirements'):'')+
 (heavy()?'<h3 class="wide">Heavy equipment</h3>'+select('crane','Crane requirements',['To be assessed','Customer arranged','Include in quote','Not required'])+select('ready','Site readiness',['Under preparation','Ready','Site assessment required'])+select('commission','Commissioning',['Discuss scope','Include in quote','Customer arranged'])+select('test','Testing',['Confirm test scope','Factory test reports','Site testing','Factory and site tests']):'')
}
function request(){
 info.scope||=scopes[0]
 show('request',consult?'Technical consultation':'Quotation details',`
 <p>* Required fields</p><div class="pair">
 ${field('name','Customer name','text',true)}${field('company','Company name','text',true)}
 ${field('phone','Phone number','tel',true,info.phone,'pattern="[+]?(?:[0-9] *){9,14}[0-9]" title="Enter a valid phone number"')}${field('email','Email address','email',true)}
 ${field('gst','GSTIN (optional)','text',false,info.gst,'pattern="[0-9]{2}[a-zA-Z]{5}[0-9]{4}[a-zA-Z][a-zA-Z0-9]{3}" title="Enter a 15-character GSTIN"')}
 ${field('manufacturer','Preferred manufacturer')}</div>
 <h3>Service requirements</h3>${select('scope','Scope of work',scopes)}<div class="pair" id="dynamic"></div>
 ${note('requirements',consult?'What would you like help with?':'Additional technical requirements')}
 <label class="check"><input type="checkbox" name="consultation" ${!cart.length?"required":""} ${consult||info.consultation?'checked':''}> Request technical consultation</label>
 ${upload()}`,button(cart.length?'basket':'close','Back')+submit('Review request'))
 const email=$('workflow').elements.email
 const validate=()=>email.setCustomValidity(validEmail(email)?'':'Enter a valid email address, such as name@example.com.')
 email.addEventListener('input',validate)
 validate()
 scopeFields();fileList()
}
let review=[]
function reviewRequest(){
 const form=$('workflow')
 review=[...form.elements].filter(e=>e.name&&(e.type!=='checkbox'||e.checked)).map(e=>[e.labels[0].firstChild.textContent.replace(' *','')||'Technical consultation',e.type==='checkbox'?'Yes':e.value||'Not specified'])
 showReview()
}
let busy=false,widget=null,reference='',verification=0
function removeCheck(){
 verification++
 if(widget!==null)try{window.turnstile.remove(widget)}catch{}
 widget=null
}
async function checkVisitor(){
 if(!DEPLOY)return
 const key=++verification
 tsInit()
 for(let i=0;i<80&&!window.turnstile;i++)await new Promise(resolve=>setTimeout(resolve,100))
 if(key!==verification||!$('quote-check')||!modal.open)return
 if(window.turnstile&&tsKey()){
  try{widget=window.turnstile.render('#quote-check',{sitekey:tsKey(),appearance:'interaction-only',size:'flexible'})}catch{}
 }
}
function summary(){
 const items=cart.map((l,i)=>[i+1+'. '+l.name,l.variant,l.qty+' '+displayUnit(l),l.make,l.handling,l.details].filter(Boolean).join(' | '))
 const fields=review.filter(([,v])=>v!=='Not specified').map(([k,v])=>k+': '+v)
 return [...items,'',...fields].join('\n')
}
function showReview(){
 show('review','Review request',`<h3>${consult?(cart.length?'Quotation and technical consultation':'Technical consultation'):'Quotation request'}</h3>${lines(false)}
 ${cart.length?button('basket','Edit products'):''}<dl>${review.map(([k,v])=>'<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>').join('')}</dl>
 <b>Attachments</b><p>${files.map(f=>esc(f.name)).join(', ')||'None'}</p>
 <h3>Commercial terms</h3>${terms}
 <p>${DEPLOY?'This request does not place an order. We use your details to respond to your enquiry.':'Preview only. No information will be sent.'}</p>
 <div id="quote-check"></div><p id="quote-error" role="alert"></p>`,button('back','Edit details')+submit('Submit request'))
 checkVisitor()
}
function failure(state,service,message){
 const status=state==='unconfirmed'?'We couldn’t confirm whether your enquiry was submitted. Please contact us before trying again.':'We couldn’t submit your enquiry. Please try again or email us directly.'
 const body=encodeURIComponent(service+'\n'+message)
 show('failure','Enquiry status',`<p role="alert">${status}</p>
 ${files.length?'<p>Attach your files manually if you contact us by email or WhatsApp.</p>':''}
 <div class="recovery-actions">
 ${button('retryQuote','Try Again','','btn btn-red')}
 <a class="btn" href="mailto:safelineelectricals@gmail.com?subject=${encodeURIComponent(service)}&amp;body=${body}">Email Us</a>
 <a class="btn" href="https://wa.me/${WA}?text=${body}" target="_blank" rel="noopener noreferrer">WhatsApp Us</a>
 </div>`,button('back','Edit details'))
}
async function finish(){
 if(busy)return
 const message=summary()
 if(new TextEncoder().encode(message).length>24000){
  $('quote-error').textContent='Please shorten the notes or move detailed specifications into a PDF.'
  return
 }
 reference||='SE-'+crypto.randomUUID().slice(0,8).toUpperCase()
 const service=(cart.length?'Product quotation':'Technical consultation')+' '+reference
 let state='preview'
 if(DEPLOY){
  busy=true
  modal.querySelectorAll('button').forEach(b=>b.disabled=true)
  const send=modal.querySelector('.actions .btn-red')
  send.textContent='Verifying…'
  state='rejected'
  try{
   let token=''
   for(let i=0;i<60&&!token;i++){
    if(widget!==null)token=window.turnstile.getResponse(widget)
    if(!token)await new Promise(resolve=>setTimeout(resolve,200))
   }
   if(token){
    send.textContent='Sending…'
    const data=new FormData()
    const fields={name:info.name,phone:info.phone,email:info.email,company:info.company,service,
     site:info.scope===scopes[0]?info.pickup:info.address,timeline:info.date,message,page:location.pathname,
     website:$('quote-trap').value,ts:Date.now()-T0,quotation:reference,file_count:files.length,'cf-turnstile-response':token}
    for(const [k,v] of Object.entries(fields))data.append(k,v??'')
    files.forEach(file=>data.append('documents[]',file))
    const controller=new AbortController()
    const timer=setTimeout(()=>controller.abort(),30000)
    try{
     const result=await fetch('send.php',{method:'POST',body:data,signal:controller.signal})
     if([408,504].includes(result.status))state='unconfirmed'
     else if(result.ok){
      const response=await result.json()
      if(response.ok===true&&response.accepted===true)state='accepted'
     }
    }catch{state='unconfirmed'}finally{clearTimeout(timer)}
   }
  }catch{state='rejected'}finally{busy=false;removeCheck()}
  if(state!=='accepted'){
   track('enquiry_error',{service:'Product supply'})
   failure(state,service,message)
   return
  }
  track('generate_lead',{service:'Product supply'})
 }
 show('success',DEPLOY?'Request submitted':'Preview complete',`<h3>Reference ${reference}</h3><p>${DEPLOY?'Thank you. Safeline will review your requirements and confirm availability and scope before quoting.':'No information was sent.'}</p>`,button('close','Return to catalogue','','btn btn-red'))
 cart=[];info={};files=[];consult=false;reference='';$('quote-trap').value='';save()
}
modal.addEventListener('cancel',e=>{if(busy)e.preventDefault()})
modal.addEventListener('close',removeCheck)
function sync(){
 if(view==='request'){
 const f=$('workflow')
 Object.assign(info,Object.fromEntries(new FormData(f)),{consultation:f.elements.consultation.checked})
 }
}
modal.addEventListener('submit',e=>{
 e.preventDefault()
 const data=Object.fromEntries(new FormData(e.target))
 if(view==='request'){sync();consult=info.consultation;reviewRequest();return}
 if(view==='review'){finish();return}
 if(view!=='detail'&&view!=='custom')return
 if(view==='detail'&&(!Number.isSafeInteger(Number(data.qty))||Number(data.qty)<current.minimum))return
 if(view==='detail')Object.assign(data,{id:current.id,name:current.name,unit:current.unit})
 if(editing<0)cart.push(data)
 else cart[editing]=data
 save();basket()
})
document.addEventListener('change',e=>{
 let t=e.target
 if(t.matches('[data-category]')){category=Number(t.value);spec='';render()}
 if(t.matches('[data-spec]')){spec=t.value;render()}
 if(t.name==='scope'){sync();scopeFields()}
 if(t.id==='files'){
 const next=[...files,...Array.from(t.files).filter(f=>!files.some(x=>x.name===f.name&&x.size===f.size))]
 const valid=next.length<=3&&next.every(f=>f.size>0&&/\.(pdf|png|jpe?g)$/i.test(f.name))&&next.reduce((n,f)=>n+f.size,0)<=3000000
 $('upload-error').textContent=valid?'':'Selection not added. Choose up to 3 non-empty PDF, JPEG or PNG files within 3 MB.'
 if(valid)files=next
 t.value='';fileList()
 }
})
function dismiss(){modal.close()}
function scrollList(){$('catalogue').scrollIntoView({block:'start'})}
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-act]')
 if(!b||e.ctrlKey||e.metaKey)return
 e.preventDefault()
 const n=Number(b.dataset.id),l=cart[n]
 const actions={retryQuote:showReview,
 close:dismiss,basket,product:()=>detail(find(n)),custom:()=>custom(),
 consult:()=>{consult=true;request()},request:()=>{consult=false;request()},back:request,
 edit:()=>l.id?detail(find(l.id),n):custom(n),
 remove:()=>{cart.splice(n,1);save();basket()},
 removeFile:()=>{files.splice(n,1);fileList()},
 image:()=>{$('mainPhoto').src=b.querySelector('img').src;$('caption').textContent=n?'Site example · For context only':'Illustrative rendering · Final model may vary'},
 filters:()=>show('filters','Filter products','<div class="filterBox">'+filters()+'</div>',button('apply','Show products','','btn btn-red')),
 apply:()=>{dismiss();scrollList()},
 category:()=>{category=n;spec='';render();if(modal.open)actions.filters();else scrollList()},
 reset:()=>{category=-1;spec='';$('q').value='';render();if(modal.open)actions.filters()}
 }
 actions[b.dataset.act]()
})
$('q').oninput=render
$('search').onsubmit=e=>{e.preventDefault();render();scrollList()}
$('sort').onchange=render
modal.addEventListener('input',sync)
modal.addEventListener('change',sync)
modal.addEventListener('close',()=>{
 const url=new URL(location.href);if(url.searchParams.has('item')&&url.protocol!=='file:'){url.searchParams.delete('item');history.replaceState(null,'',url)}
})
save();render()
const initial=find(new URLSearchParams(location.search).get('item'))
if(initial)detail(initial)
document.querySelector('header .hq')?.addEventListener('click',e=>{if(cart.length){e.preventDefault();basket()}})

})();
