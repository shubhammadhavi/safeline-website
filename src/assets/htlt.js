
{
const $=id=>document.getElementById(id);
const T=[63,100,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000];
let last=null;
function run(){
 const kva=$('q_kva').valueAsNumber,area=$('q_area').value,type=$('q_type').value;
 let v,need,note='',tx='–';
 const ht=['A substation with a transformer sized for your load','HT metering kiosk','HT switchgear (RMU or VCB panel)','HT cabling with joints and terminations','Earthing system, tested','PWD Electrical Inspector approval before charging'];
 const valid=Number.isFinite(kva)&&kva>=1;
 if(!valid){v='–';need=[];note='Enter a load of at least 1 kVA.';}
 else if(kva<=187){v='LT (415 V)';need=['LT metering and main switch','LT distribution panel','Earthing system','Wiring test and completion report'];note='Loads up to about 187 kVA are normally supplied at LT.';}
 else if(kva<=3000){v='11 kV';need=ht;}
 else if(kva<=7500){v='22 kV';need=ht;}
 else if(kva<=10000){v='33 kV';need=ht;if(area==='22')note='Your area is in an MSEDCL circle with a 22 kV network, so a load this size may be supplied at 22 kV or from a dedicated feeder – MSEDCL decides.';}
 else {v='EHV (66 kV+)';need=['Supply from the transmission network (MSETCL) – a separate process'];note='Loads above 10,000 kVA are normally supplied at extra high voltage.';}
 if(kva>187&&kva<=10000){const t=T.find(x=>x>=kva*1.2);tx=t?t+' kVA':'More than one transformer';}
 if(kva>5000&&kva<=10000) note+=(note?' ':'')+'We handle MSEDCL load sanction up to 5000 kVA – contact us to discuss larger loads.';
 if(valid&&type==='add'&&kva>187) note+=(note?' ':'')+'If your existing connection is LT, moving to HT means building a substation.';
 $('o_v').textContent=v;$('o_tx').textContent=tx;$('o_note').textContent=note;
 $('o_need').innerHTML=need.map(x=>'<li>'+x+'</li>').join('');$('o_bill').hidden=!valid||type!=='add';
 $('qsend').disabled=!valid;
 if(!valid){last=null;return;}
 last={kva,v,tx,type,area:$('q_area').selectedOptions[0].text,when:$('q_when').value};
}
document.addEventListener('input',e=>{if(e.target.closest('.calc'))run()});
document.addEventListener('change',e=>{if(e.target.closest('.calc'))run()});
$('qsend').addEventListener('click',()=>{if(!last||!last.kva)return;window.sfTrack&&sfTrack('calculator_estimate',{tool:'ht_lt_check',kva:last.kva});
 $('s').value='MSEDCL Load Sanction';$('k').value=last.kva;$('t').value=last.when;
 $('m').value=`${last.type==='add'?'Load increase':'New connection'} of about ${last.kva} kVA in ${last.area}. Likely supply: ${last.v}${last.tx!=='–'?', transformer about '+last.tx:''}. Power needed: ${last.when}.`;
 transferred=last.when;
 $('m').dispatchEvent(new Event('input'));
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400)});
let transferred='';
$('t').addEventListener('change',()=>{
 if(!transferred)return;
 const sentence=' Power needed: '+transferred+'.';
 if(!$('m').value.includes(sentence))return;
 transferred=$('t').value;
 $('m').value=$('m').value.replace(sentence,transferred?' Power needed: '+transferred+'.':'');
 $('m').dispatchEvent(new Event('input'));
});
run();
}
