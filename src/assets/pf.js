
{
const $=id=>document.getElementById(id);
const PRICE=__PRICE__;
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
let last=null;
function calc(){
 const kwh=+$('kwh').value||0,kvah=+$('kvah').value||0,rate=+$('rate').value||0,kw=+$('mdkw').value||0;
 const tpf=Math.min(1,Math.max(0.8,+$('tpf').value||0.99)),pfin=+$('pfin').value||0;
 let pf=pfin>0?pfin:(kvah>0?kwh/kvah:0);
 const out=(id,t)=>$(id).textContent=t;
 $('pferr').textContent='';
 if(!(pf>0)||pf>1){out('r_pf','–');out('r_month','–');out('r_year','–');out('r_kvar','–');$('r_pay').textContent='';$('pfsend').disabled=true;
  if(kvah>0&&kwh>kvah)$('pferr').textContent='kWh cannot be more than kVAh – please check the figures.';last=null;return;}
 const billed=pfin>0&&kwh>0?kwh/pfin:kvah;
 const atTarget=kwh/tpf;
 const extra=Math.max(0,(billed-atTarget)*rate);
 const tan=p=>Math.tan(Math.acos(Math.min(1,p)));
 let kvar=pf<tpf?kw*(tan(pf)-tan(tpf)):0; kvar=kvar>0?Math.ceil(kvar/25)*25:0;
 out('r_pf',pf.toFixed(3));out('r_month',kwh&&rate?inr(extra):'–');out('r_year',kwh&&rate?inr(extra*12):'–');
 out('r_kvar',kw?(kvar?kvar+' kVAr':'Not needed'):'–');
 let pay='';
 if(pf>=tpf) pay='Your power factor already meets the target – no correction needed.';
 else if(PRICE&&kvar&&extra>0){const cost=kvar*PRICE;pay=`Indicative APFC panel cost: about ${inr(cost)}. At this saving it would pay for itself in about ${Math.max(1,Math.ceil(cost/extra))} months.`;}
 else if(kvar) pay='Ask us for a quotation for a '+kvar+' kVAr APFC panel to see the payback period.';
 $('r_pay').textContent=pay;$('pfsend').disabled=!(kvar&&extra>0);
 last={pf,extra,kvar,kwh,kvah,rate,kw,tpf};
}
document.addEventListener('input',e=>{if(e.target.closest('.calc'))calc()});
$('pfsend').addEventListener('click',()=>{if(!last)return;window.sfTrack&&sfTrack('calculator_estimate',{tool:'power_factor',kvar:last.kvar});
 $('s').value='Power factor correction (APFC)';
 $('m').value=`Power factor check: kWh ${last.kwh}, kVAh ${last.kvah||'-'}, PF ${last.pf.toFixed(3)}, energy charge ₹${last.rate}/kVAh, max demand ${last.kw} kW. Estimated extra billing ~${inr(last.extra)}/month. Suggested APFC ${last.kvar} kVAr (target PF ${last.tpf}).`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400)});
calc();
}
