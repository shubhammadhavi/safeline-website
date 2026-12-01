# Free calculators: power factor savings, and "HT or LT connection?" quick check.
# Placeholders like {u:slug} / {x} are filled by build.py.

# Price of an APFC panel per kVAr, in rupees, used for cost and payback.
# Leave None until Safeline confirms a figure: the tool then shows "ask for a quote" instead of a payback period.
APFC_PRICE_PER_KVAR = None

CALC_HUB = [
 ("power-factor-calculator", "Power factor savings calculator",
  "Check how much a low power factor costs you each month, and what size of capacitor panel would fix it."),
 ("ht-lt-connection-check", "HT or LT connection? Quick check",
  "Find the likely supply voltage for your load, what your site will need, and which documents to keep ready."),
 ("load-calculator", "Load & transformer size calculator",
  "Add up your equipment to estimate connected load, maximum demand and transformer size."),
]

PF_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
 <div>
  <h2 style="margin-top:0">1. Enter figures from your electricity bill</h2>
  <p class="meta">Example values are filled in – replace them with your own bill.</p>
  <div class="set" style="max-width:none">
   <label for="kwh">Energy used (kWh per month)<input id="kwh" type="number" min="0" inputmode="decimal" value="50000"></label>
   <label for="kvah">Apparent energy (kVAh per month)<input id="kvah" type="number" min="0" inputmode="decimal" value="56000"></label>
   <label for="rate">Energy charge (₹ per kVAh)<input id="rate" type="number" min="0" step="0.01" inputmode="decimal" value="9"></label>
   <label for="mdkw">Maximum demand (kW)<input id="mdkw" type="number" min="0" inputmode="decimal" value="250"></label>
   <label for="tpf">Target power factor<input id="tpf" type="number" min="0.8" max="1" step="0.01" inputmode="decimal" value="0.99"></label>
  </div>
  <p style="color:var(--mute);font-size:15px">No kVAh on your bill? Enter your average power factor instead:
   <input id="pfin" type="number" min="0.3" max="1" step="0.001" inputmode="decimal" placeholder="e.g. 0.89" aria-label="Average power factor" style="display:inline-block;width:140px;margin:6px 0 0 6px"></p>
  <p id="pferr" class="err" role="alert"></p>
 </div>
 <div>
  <h2 style="margin-top:0">2. Your estimate</h2>
  <div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))" aria-live="polite">
   <div><b id="r_pf">–</b><span>Current power factor</span></div>
   <div><b id="r_month">–</b><span>Extra billed per month (approx.)</span></div>
   <div><b id="r_year">–</b><span>Extra billed per year (approx.)</span></div>
   <div><b id="r_kvar">–</b><span>Capacitor bank needed (APFC)</span></div>
  </div>
  <p id="r_pay" style="font-size:15px"></p>
  <button class="btn btn-red" type="button" id="pfsend">Send this to our engineer</button>
  <p class="meta" style="margin-top:12px">Or send a photo of your bill on <a class="wa" data-wa="Hello Safeline Electricals, please check my electricity bill for power factor savings." href="https://wa.me/919372156520" target="_blank" rel="noopener" style="color:var(--acc)">WhatsApp</a> for a free check.</p>
 </div>
 </div>
 <h2 style="margin-top:1.6em">How this is worked out</h2>
 <ul class="prose" style="padding-left:20px">
  <li><b>Power factor</b> = kWh ÷ kVAh.</li>
  <li><b>Extra billed:</b> where energy is charged per kVAh, a low power factor means you pay for more kVAh than you need. We compare your kVAh with the kVAh you would be billed at the target power factor, and multiply by your energy charge.</li>
  <li><b>Capacitor size</b> = maximum demand (kW) × (tan φ<sub>now</sub> − tan φ<sub>target</sub>), rounded up to the next 25 kVAr.</li>
 </ul>
 <p class="meta">A planning estimate only. Your actual bill may also include power factor incentives or penalties and other charges. Our engineer confirms the panel size after checking your bills and load.</p>
 <p>Related: <a href="{u:lt-panels-supplying-navi-mumbai}" style="color:var(--acc)">L.T. and capacitor panels</a> · <a href="{u:amc-electrical-contractors-navi-mumbai}" style="color:var(--acc)">Electrical AMC</a> · <a href="calculators{x}" style="color:var(--acc)">All calculators</a></p>
</div></section>"""

PF_JS = r"""<script>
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
</script>"""

HTLT_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
 <div>
  <h2 style="margin-top:0">1. Tell us about your requirement</h2>
  <label for="q_kva">Required load (kVA)<input id="q_kva" type="number" min="1" inputmode="decimal" value="450"></label>
  <p class="meta" style="margin-top:-6px">Not sure? Estimate it with the <a href="load-calculator{x}" style="color:var(--acc)">load calculator</a>.</p>
  <label for="q_type">Connection<select id="q_type"><option value="new">New connection</option><option value="add">Load increase on an existing connection</option></select></label>
  <label for="q_area">Area<select id="q_area"><option value="nm">Navi Mumbai / Taloja / Panvel</option><option value="22">Thane, Kalyan, Vasai, Palghar or Pen (Raigad) circle</option><option value="oth">Other area in Maharashtra</option></select></label>
  <label for="q_when">Power needed by<select id="q_when"><option>Within 3 months</option><option>3–6 months</option><option>More than 6 months</option><option>Just planning</option></select></label>
 </div>
 <div>
  <h2 style="margin-top:0">2. What to expect</h2>
  <div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))" aria-live="polite">
   <div><b id="o_v">–</b><span>Likely supply voltage</span></div>
   <div><b id="o_tx">–</b><span>Transformer you would need</span></div>
  </div>
  <div id="o_note" style="font-size:15px"></div>
  <h3 style="margin-top:16px">Your site will need</h3><ul id="o_need" style="padding-left:20px"></ul>
  <h3>Keep these documents ready</h3>
  <ul style="padding-left:20px"><li>Proof of ownership of the premises</li><li>Industrial registration / DIC certificate (for industrial units)</li><li>Single-line diagram or electrical drawing, if available</li><li id="o_bill" hidden>A recent electricity bill for the existing connection</li></ul>
  <button class="btn btn-red" type="button" id="qsend">Discuss this with our engineer</button>
 </div>
 </div>
 <p class="meta" style="margin-top:20px">Based on the contract demand limits MSEDCL published from MERC's Standards of Performance Regulations, 2014. Limits change from time to time and MSEDCL confirms the supply voltage when it assesses your application. Read more in <a href="{u:guide-ht-vs-lt-connection}" style="color:var(--acc)">HT or LT connection: which one do you need?</a></p>
 <p>Related: <a href="{u:msedcl-load-sanction-navi-mumbai}" style="color:var(--acc)">MSEDCL load sanction</a> · <a href="{u:electrical-substation-installation-navi-mumbai}" style="color:var(--acc)">Substation work</a> · <a href="calculators{x}" style="color:var(--acc)">All calculators</a></p>
</div></section>"""

HTLT_JS = r"""<script>
{
const $=id=>document.getElementById(id);
const T=[63,100,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000];
let last=null;
function run(){
 const kva=+$('q_kva').value||0,area=$('q_area').value,type=$('q_type').value;
 let v,need,note='',tx='–';
 const ht=['A substation with a transformer sized for your load','HT metering kiosk','HT switchgear (RMU or VCB panel)','HT cabling with joints and terminations','Earthing system, tested','PWD Electrical Inspector approval before charging'];
 if(!kva){v='–';need=[];}
 else if(kva<=187){v='LT (415 V)';need=['LT metering and main switch','LT distribution panel','Earthing system','Wiring test and completion report'];note='Loads up to about 187 kVA are normally supplied at LT.';}
 else if(kva<=3000){v='11 kV';need=ht;}
 else if(kva<=7500){v='22 kV';need=ht;}
 else if(kva<=10000){v='33 kV';need=ht;if(area==='22')note='Your area is in an MSEDCL circle with a 22 kV network, so a load this size may be supplied at 22 kV or from a dedicated feeder – MSEDCL decides.';}
 else {v='EHV (66 kV+)';need=['Supply from the transmission network (MSETCL) – a separate process'];note='Loads above 10,000 kVA are normally supplied at extra high voltage.';}
 if(kva>187&&kva<=10000){const t=T.find(x=>x>=kva*1.2);tx=t?t+' kVA':'More than one transformer';}
 if(kva>5000&&kva<=10000) note+=(note?' ':'')+'We handle MSEDCL load sanction up to 5000 KVA – contact us to discuss larger loads.';
 if(type==='add'&&kva>187) note+=(note?' ':'')+'If your existing connection is LT, moving to HT means building a substation.';
 $('o_v').textContent=v;$('o_tx').textContent=tx;$('o_note').textContent=note;
 $('o_need').innerHTML=need.map(x=>'<li>'+x+'</li>').join('');$('o_bill').hidden=type!=='add';
 $('qsend').disabled=!kva;
 last={kva,v,tx,type,area:$('q_area').selectedOptions[0].text,when:$('q_when').value};
}
document.addEventListener('input',e=>{if(e.target.closest('.calc'))run()});
document.addEventListener('change',e=>{if(e.target.closest('.calc'))run()});
$('qsend').addEventListener('click',()=>{if(!last||!last.kva)return;window.sfTrack&&sfTrack('calculator_estimate',{tool:'ht_lt_check',kva:last.kva});
 $('s').value='MSEDCL Load Sanction';$('k').value=last.kva;if($('t'))$('t').value=last.when==='Within 3 months'?'1–3 months':'Just planning';
 $('m').value=`${last.type==='add'?'Load increase':'New connection'} of about ${last.kva} kVA in ${last.area}. Likely supply: ${last.v}${last.tx!=='–'?', transformer about '+last.tx:''}. Power needed: ${last.when}.`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400)});
run();
}
</script>"""

# Service pages that get a "Free tool" card in the sidebar: slug -> (tool slug, title, one line)
TOOL_CARDS = {
 "lt-panels-supplying-navi-mumbai": ("power-factor-calculator", "Power factor savings calculator", "See what a low power factor costs you and the APFC size that fixes it."),
 "amc-electrical-contractors-navi-mumbai": ("power-factor-calculator", "Power factor savings calculator", "See what a low power factor costs you and the APFC size that fixes it."),
 "msedcl-load-sanction-navi-mumbai": ("ht-lt-connection-check", "HT or LT connection?", "Find your likely supply voltage and what your site will need."),
 "liasoning-work-MSEDCL-PWD-navi-mumbai": ("ht-lt-connection-check", "HT or LT connection?", "Find your likely supply voltage and what your site will need."),
 "electrical-substation-installation-navi-mumbai": ("ht-lt-connection-check", "HT or LT connection?", "Find your likely supply voltage and what your site will need."),
 "transformer-installation-navi-mumbai": ("load-calculator", "Transformer size calculator", "Estimate your load and the transformer rating you need."),
}
