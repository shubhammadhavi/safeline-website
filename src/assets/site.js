
{
const $=id=>document.getElementById(id);
const WA='919372156520',DEPLOY=__DEPLOY__;
for(const a of document.querySelectorAll('a.wa'))a.href=`https://wa.me/${WA}?text=${encodeURIComponent(a.dataset.wa||'Hello Safeline Electricals, I would like a quotation for: ')}`;
document.addEventListener('click',ev=>{
 const t=ev.target.closest('[data-svc]');
 if(t&&$('s')){
  if(t.dataset.svc)$('s').value=t.dataset.svc;
  if(t.tagName==='BUTTON'){ev.preventDefault();$('contact').scrollIntoView();}
  setTimeout(()=>$('n').focus({preventScroll:true}),400);
 }
});
const ADSLEAD=__LEAD__;
const track=(e,p)=>{try{(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e},p||{}));
 if(ADSLEAD&&window.gtag&&e==='generate_lead')gtag('event','conversion',{send_to:ADSLEAD});}catch(x){}};window.sfTrack=track;
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('tel:'))track('contact_call');else if(h.includes('wa.me'))track('contact_whatsapp');else if(h.startsWith('mailto:'))track('contact_email');});
const ddb=$('ddb'),ddp=$('ddp');
if(ddb){const setDD=o=>{ddb.setAttribute('aria-expanded',o);ddp.hidden=!o};
 ddb.addEventListener('click',()=>setDD(ddp.hidden));
 document.addEventListener('click',e=>{if(!e.target.closest('.dd'))setDD(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ddp.hidden){setDD(false);ddb.focus()}});
 ddp.addEventListener('focusout',e=>{if(!e.relatedTarget||!e.relatedTarget.closest('.dd'))setDD(false)});}
const nav=$('nav'),menu=$('menu');
menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
nav.addEventListener('click',e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}});
const T0=Date.now();
var tsW=null;
function tsKey(){const b=$('ts-box');return b?b.dataset.sitekey||'':''}
function tsInit(){if(tsW!==null||!tsKey())return;tsW=false;
 window.__tsReady=function(){try{tsW=turnstile.render('#ts-box',{sitekey:tsKey(),appearance:'interaction-only'})}catch(e){}};
 const s=document.createElement('script');s.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=__tsReady';s.async=true;s.defer=true;document.head.appendChild(s)}
function tsToken(){return new Promise(r=>{if(!tsKey())return r('');tsInit();let n=0;const i=setInterval(()=>{let t='';try{t=(tsW&&window.turnstile)?(turnstile.getResponse(tsW)||''):''}catch(e){}if(t||++n>30){clearInterval(i);r(t)}},100)})}
if($('f')&&tsKey()){$('f').addEventListener('focusin',tsInit,{once:true})}
if($('f')){
 const h=$('done').querySelector('h3'),pp=$('done').querySelector('p');
 const successHeading=h.textContent,successNote=pp.textContent;
 $('f').addEventListener('submit',ev=>{
 if($('f').querySelector('button[type=submit]').disabled){ev.preventDefault();return;}
 ev.preventDefault();
 const v=k=>$(k).disabled?'':$(k).value.trim();
 const chk=[['n',!v('n'),'Please enter your name.'],['p',v('p').replace(/\D/g,'').length<10,'Please enter a 10-digit phone number.'],['s',!v('s'),'Please select a service.']];
 let first=null;
 for(const [id,bad,msg] of chk){const el=$(id);el.removeAttribute('aria-invalid');el.removeAttribute('aria-describedby');const old=$(id+'-e');if(old)old.remove();
  if(bad){el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id+'-e');el.insertAdjacentHTML('afterend',`<span class="ferr" id="${id}-e">${msg}</span>`);first=first||el;}}
 if(first){$('err').textContent='Please correct the highlighted fields.';first.focus();return;}
 $('err').textContent='';
 const btn=$('f').querySelector('button[type=submit]');btn.disabled=true;const bt=btn.textContent;btn.textContent='Sending…';
 const d={name:v('n'),company:v('c'),phone:v('p'),email:v('e'),service:v('s'),site:v('l'),message:[$('f').dataset.topic && 'Guide: '+$('f').dataset.topic,v('m')].filter(Boolean).join('\n'),load:v('k'),timeline:v('t'),source:v('h'),page:$('f').dataset.origin||location.pathname,website:$('hp')?$('hp').value:'',ts:String(Date.now()-T0)};
 const sent=DEPLOY?tsToken().then(tk=>fetch('send.php',{method:'POST',body:new URLSearchParams(Object.assign({},d,{'cf-turnstile-response':tk}))})).then(r=>r.ok?r.json():{ok:false}).catch(()=>({ok:false})):Promise.resolve({ok:true});
 const msg=['Hello Safeline Electricals, new enquiry:','Name: '+d.name,d.company&&'Company: '+d.company,'Phone: '+d.phone,d.email&&'Email: '+d.email,'Service: '+d.service,d.site&&'Site: '+d.site,d.load&&'Load: '+d.load+' kVA',d.timeline&&'Needed by: '+d.timeline,d.message&&'Requirement: '+d.message].filter(Boolean).join('\n');
 $('send').href=`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
 sent.then(res=>{btn.disabled=false;btn.textContent=bt;
  h.textContent=successHeading;
  pp.textContent=DEPLOY && $('s').value==='Company profile / vendor registration documents'
    ? 'We will contact you about the requested documents.' : successNote;
  if(DEPLOY && res?.ok===true && res.accepted===true)track('generate_lead',{service:d.service});
  if(DEPLOY && !res?.ok)track('enquiry_error',{service:d.service});
  if(tsW!==null && tsW!==false && window.turnstile){
    try{turnstile.reset(tsW)}catch(e){tsW=null}
  }
  if(!(res&&res.ok)){h.textContent='We could not email your enquiry';pp.textContent='Please send it to us on WhatsApp below (your details are filled in), or call us directly.';}$('fields').style.display='none';$('done').classList.add('show');$('done').querySelector('h3').setAttribute('tabindex','-1');$('done').querySelector('h3').focus();});
});
$('edit').addEventListener('click',()=>{$('fields').style.display='';$('done').classList.remove('show');$('n').focus()});}
$('yr').textContent=new Date().getFullYear();
}
