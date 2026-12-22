
(()=>{
const $=id=>document.getElementById(id),WA='__WA__',RATE=__RATE__,MAXH=__MAXH__,DEPLOY=__DEPLOY__,CONV=__CONV__,KW=__KW__,MAIN=__MAIN__;
const inr=n=>'₹'+n.toLocaleString('en-IN');
const track=(e,p)=>{try{(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e,lead_type:'boom_lift'},p||{}));
 if(CONV&&window.gtag&&e==='generate_lead')gtag('event','conversion',{send_to:CONV});}catch(x){}};
// Keep the Google Ads click id (90 days) so each enquiry email shows it came from an ad.
const qs=new URLSearchParams(location.search);let ad={};
try{ad=JSON.parse(localStorage.getItem('bl_ad')||'{}');if(ad.t&&Date.now()-ad.t>7776e6)ad={};}catch(x){}
for(const k of ['gclid','gbraid','wbraid','utm_source','utm_campaign','utm_term'])if(qs.get(k))ad[k]=qs.get(k).slice(0,150);
if(qs.get('gclid')||qs.get('gbraid')||qs.get('wbraid')||qs.get('utm_source')){ad.t=Date.now();try{localStorage.setItem('bl_ad',JSON.stringify(ad))}catch(x){}}
// Headline matches the search word (fixed phrases only, never the raw text)
if(MAIN){const term=((qs.get('kw')||qs.get('utm_term')||'')+'').toLowerCase().replace(/[^a-z ]/g,' ');
 for(const [k,v] of KW)if(term.includes(k)){$('kw').textContent=v;document.title=document.title.replace('Boom Lift',v);break;}}
const waMsg=t=>`https://wa.me/${WA}?text=${encodeURIComponent(t)}`;
for(const a of document.querySelectorAll('a.wa1'))a.href=waMsg('Hello, I want to rent a boom lift. ');
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('tel:'))track('contact_call');else if(h.includes('wa.me'))track('contact_whatsapp');});
const nav=$('nav'),menu=$('menu'),ddb=$('ddb'),ddp=$('ddp');
if(menu&&nav){menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
 nav.addEventListener('click',e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}});}
if(ddb&&ddp){const setDD=o=>{ddb.setAttribute('aria-expanded',o);ddp.hidden=!o};ddb.addEventListener('click',()=>setDD(ddp.hidden));
 document.addEventListener('click',e=>{if(!e.target.closest('.dd'))setDD(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ddp.hidden){setDD(false);ddb.focus()}});}
// ---- quote wizard ----
let step=1,days=1;const N=4,f=$('qf');
const job=()=>{const c=f.querySelector('input[name=job]:checked');return c?c.value:''};
const hM=()=>{
 const raw=$('hm').value;
 if(raw==='')return Math.round(+$('flr').value*3.2+1.5);
 const value=raw.trim().replace(',','.');
 const m=Number(value);
 // Reject fractions lost to floating-point rounding at the reach boundary.
 if(Number.isInteger(MAXH) && m===MAXH && /[.,]\d*[1-9]/.test(value) && Number(value.split('.')[0])===MAXH)return null;
 return /^(?:\d+\.?\d*|\.\d+)$/.test(value)&&m>0&&m<200?m:null;
};
const zone=()=>{const o=$('ar').selectedOptions[0];return o&&o.dataset.z||''};
function draw(){const m=hM(),s=7,base=220,bh=Math.min(m,30)*s,reach=MAXH*s,ok=m<=MAXH;
 $('hm').setAttribute('aria-invalid',String(m===null));
 if(m===null){
  $('bld').replaceChildren();$('hout').textContent='–';$('fit').classList.add('no');
  $('fit').textContent='Enter a height greater than 0 and below 200 metres, or leave it empty to use floors.';
  return;
 }
 const fl=Math.max(1,Math.round((m-1.5)/3.2)),rows=[];for(let i=1;i<fl&&i<10;i++)rows.push(`<line x1="100" x2="160" y1="${base-i*bh/fl}" y2="${base-i*bh/fl}" stroke="#9aa6b2"/>`);
 $('bld').innerHTML=`<rect x="100" y="${base-bh}" width="60" height="${bh}" fill="#c9d3dc" stroke="#6b7783"/>${rows.join('')}
 <line x1="4" x2="166" y1="${base-reach}" y2="${base-reach}" stroke="#14171a" stroke-dasharray="4 3"/><text x="6" y="${base-reach-5}" font-size="11" font-family="Inter,sans-serif" fill="#14171a">Lift reach ${MAXH} m</text>
 <rect x="8" y="${base-26}" width="62" height="18" rx="2" fill="#ffb800"/><rect x="58" y="${base-36}" width="16" height="28" rx="2" fill="#ffb800"/><circle cx="22" cy="${base-6}" r="6" fill="#14171a"/><circle cx="60" cy="${base-6}" r="6" fill="#14171a"/>
 <line x1="30" y1="${base-28}" x2="${ok?90:92}" y2="${base-Math.min(m,MAXH)*s+14}" stroke="#14171a" stroke-width="5" stroke-linecap="round"/>
 <rect x="${ok?82:84}" y="${base-Math.min(m,MAXH)*s}" width="16" height="12" fill="none" stroke="#14171a" stroke-width="2.5"/>
 <line x1="0" x2="170" y1="${base}" y2="${base}" stroke="#14171a" stroke-width="2"/>`;
 $('hout').innerHTML=($('hm').value?`${m} m`:`${$('flr').value} floor${$('flr').value>1?'s':''} <small>≈ ${m} m</small>`);
 const ft=$('fit');ft.classList.toggle('no',!ok);ft.textContent=ok?`Our ${MAXH} m lift reaches this height.`:`That's above our ${MAXH} m lift. Send the request anyway – we'll arrange a taller lift and quote on call.`;}
function est(){const z=zone(),m=hM(),d=days,t=RATE*d,dl=d>1?`${d} days`:'1 day';let b,n;
 if(m===null){b='–';n='Check the height to see your estimate.';}
 else if(m>MAXH){b='Price on call';n=`Above ${MAXH} m we arrange a suitable lift and quote after checking your site.`;}
 else if(z==='far'){b=inr(t)+' + transport';n=`${dl} × ${inr(RATE)}, 8 hrs/day, operator included. Transport is quoted by distance from Taloja.`;}
 else if(z==='out'){b='Price on call';n='Outside our usual area. Tell us the site and we will check.';}
 else{b=inr(t);n=`${dl} × ${inr(RATE)}, 8 hrs/day, operator included${z?'':', in Navi Mumbai'}.`;}
 $('est').textContent=b;$('estn').textContent=n;return b;}
function show(n){step=n;for(const s of f.querySelectorAll('.step'))s.hidden=+s.dataset.s!==n;
 document.querySelectorAll('.prog i').forEach((x,i)=>x.classList.toggle('on',i<n));$('stepn').textContent=`Step ${n} of ${N}`;
 $('bk').hidden=n===1;$('nx').textContent=n===N?'Get my quote':'Next';if(n===2)draw();}
function bad(id,eid,msg){const el=$(id);el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',eid);$(eid).textContent=msg;el.focus();return false;}
function clear(){for(const el of f.querySelectorAll('[aria-invalid]'))el.removeAttribute('aria-invalid');for(const e of f.querySelectorAll('.err'))e.textContent='';}
function valid(){clear();
 if(step===1&&!job()){$('e1').textContent='Choose the type of work.';f.querySelector('input[name=job]').focus();return false;}
 if(step>=2&&hM()===null){show(2);$('hm').focus();return false;}
 if(step===3&&!$('ar').value)return bad('ar','e3','Choose the site area.');
 if(step>=3){
  const date=$('dt');date.min=today();
  if(date.validity.badInput || (date.value && (!/^\d{4}-\d{2}-\d{2}$/.test(date.value)||date.value<date.min))){
   show(3);return bad('dt','date-error','Choose today or a future date (India time).');
  }
 }
 if(step===4){
  if(new TextEncoder().encode($('nt').value).length>2000)return bad('nt','e4','Shorten your notes to 2,000 bytes or fewer.');
  if(!$('nm').value.trim())return bad('nm','e4','Enter your name.');
  if($('ph').value.replace(/\D/g,'').replace(/^91(?=\d{10}$)/,'').length!==10)return bad('ph','e4','Enter a 10-digit mobile number.');}
 return true;}
f.addEventListener('change',e=>{clear();if(e.target.name==='job'&&step===1)setTimeout(()=>{if(valid())show(2)},180);est();});
$('flr').addEventListener('input',()=>{$('hm').value='';draw();est();});$('hm').addEventListener('input',()=>{draw();est();});
$('ar').addEventListener('change',est);
const setD=d=>{days=Math.max(1,Math.min(30,d));$('dv').textContent=days+(days>1?' days':' day');est();};
$('dm').onclick=()=>setD(days-1);$('dp').onclick=()=>setD(days+1);
const today=()=>new Date(Date.now()+330*6e4).toISOString().slice(0,10);
$('dt').min=today();
$('bk').onclick=()=>{clear();show(step-1);};
f.addEventListener('submit',async ev=>{ev.preventDefault();if($('nx').disabled||!valid())return;if(step<N){show(step+1);const fs=f.querySelector(`.step[data-s="${step}"] input,.step[data-s="${step}"] select`);if(fs&&step>2)fs.focus();return;}
 const d={name:$('nm').value.trim(),phone:$('ph').value.trim(),company:$('co').value.trim(),job:job(),height:hM()+' m',area:$('ar').value,
  site:$('st').value.trim(),date:$('dt').value,days:String(days),notes:$('nt').value,estimate:est(),page:location.pathname,
  gclid:ad.gclid||ad.gbraid||ad.wbraid||'',campaign:[ad.utm_source,ad.utm_campaign,ad.utm_term].filter(Boolean).join(' / '),website:$('hp').value};
 const msg=['Hello, I want to rent a boom lift.','Work: '+d.job,'Height: '+d.height,'Area: '+d.area,d.site&&'Site: '+d.site,d.date&&'From: '+d.date,'Days: '+d.days,'Estimate shown: '+d.estimate,'Name: '+d.name,'Phone: '+d.phone,d.company&&'Company: '+d.company,d.notes&&'Notes: '+d.notes].filter(Boolean).join('\n');
 $('wa2').href=waMsg(msg);
 const nx=$('nx');nx.disabled=true;$('bk').disabled=true;nx.textContent='Sending…';
 const state=DEPLOY?await submitEnquiry('lift-quote.php',d):'preview';
 nx.disabled=false;nx.textContent='Get my quote';$('bk').disabled=false;
 if(state==='accepted')track('generate_lead',{service:'Boom lift rental',job:d.job,area:d.area});
 else if(state!=='preview'){
   track('enquiry_error',{service:'Boom lift rental'});
   showRecovery(f,$('quote-fields'),$('nm'),state,'Boom lift rental enquiry',msg,$('wa2').href);
   return;
 }
 $('dh').textContent=DEPLOY?'Request received':'Preview only';
 $('dp2').textContent=DEPLOY?"We'll call you to confirm availability and the final price.":'No quote request was sent.';
  const rows=[['Work',d.job],['Height',d.height],['Area',d.area],['Days',d.days],['Estimate',d.estimate]];
  $('sum').replaceChildren(...rows.map(([k,v])=>{const li=document.createElement('li'),a=document.createElement('span'),b=document.createElement('b');a.textContent=k;b.textContent=v;li.append(a,b);return li;}));
  f.hidden=true;document.querySelector('.prog').style.visibility='hidden';$('stepn').textContent=DEPLOY?'Done':'Preview';$('done').hidden=false;$('done').focus();
});
$('again').onclick=()=>{$('done').hidden=true;f.hidden=false;document.querySelector('.prog').style.visibility='';show(4);};
for(const a of document.querySelectorAll('a[href="#quote"]'))a.addEventListener('click',()=>setTimeout(()=>{const c=f.querySelector('.step:not([hidden]) input,.step:not([hidden]) select');if(c)c.focus({preventScroll:true})},450));
show(1);est();
$('yr').textContent=new Date().getFullYear();
})();
