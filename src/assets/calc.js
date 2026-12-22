
{
const $=id=>document.getElementById(id);
const P=[['Motor',1,7.5,'kW'],['Motor (HP)',1,10,'HP'],['Lighting',1,5,'kW'],['AC unit',1,2,'kW'],['Heater / oven',1,15,'kW'],['Compressor',1,22,'kW']];
const T=[63,100,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500];
const rows=$('rows');
const row=(n='',q=1,r='',un='kW')=>{const tr=document.createElement('tr');tr.innerHTML=`<td><input aria-label="Equipment" value="${n}"></td><td><input aria-label="Quantity" type="number" min="1" value="${q}" inputmode="numeric"></td><td><input aria-label="Rating" type="number" min="0" step="0.1" value="${r}" inputmode="decimal"></td><td><select aria-label="Unit"><option${un=='kW'?' selected':''}>kW</option><option${un=='HP'?' selected':''}>HP</option></select></td><td><button type="button" class="x" aria-label="Remove row"><span aria-hidden="true">×</span></button></td>`;rows.appendChild(tr);calc();};
$('pre').innerHTML=P.map((p,i)=>`<button type="button" class="btn btn-line" style="color:light-dark(#173d1e,#9bd59b)" data-i="${i}">+ ${p[0]}</button>`).join('');
$('pre').addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b)row(...P[b.dataset.i])});
$('add').addEventListener('click',()=>row());
rows.addEventListener('click',e=>{const x=e.target.closest('.x');if(x){const tr=x.closest('tr'),nx=tr.nextElementSibling||tr.previousElementSibling;tr.remove();calc();(nx?nx.querySelector('input'):$('add')).focus()}});
document.addEventListener('input',e=>{if(e.target.closest('.calc'))calc()});
let last=null;
function calc(){
 $('empty').hidden=rows.rows.length>0;$('tbl').hidden=rows.rows.length===0;
 const df=$('df').valueAsNumber/100,pf=$('pf').valueAsNumber;
 let valid=df>=0.1&&df<=1&&pf>=0.5&&pf<=1;
 let kw=0;const items=[];for(const tr of rows.rows){const [n,q,r,u]=tr.querySelectorAll('input,select');
 const qty=q.valueAsNumber,rating=r.valueAsNumber;
 if(!Number.isSafeInteger(qty)||qty<1||!(rating>0))valid=false;
 const k=qty*rating*(u.value=='HP'?0.746:1);kw+=k;if(k)items.push(`${n.value||'Load'}: ${q.value} x ${r.value} ${u.value}`)}
 const kva=kw*df/pf,need=kva*1.2;
 $('sendest').disabled=!valid||!(kva>0)||!Number.isFinite(need);
 if($('sendest').disabled){
  for(const id of ['o1','o2','o3'])$(id).textContent='–';
  last=null;return;
 }
 const t=T.find(x=>x>=need);
 $('o1').textContent=kw.toFixed(1)+' kW';$('o2').textContent=Math.round(kva)+' kVA';$('o3').textContent=kva?(t?t+' kVA':'Above 2500 kVA'):'–';
 last={kw,kva,t,items,df,pf};
 [...rows.rows].forEach((tr,i)=>{const nm=tr.querySelector('input').value.trim();tr.querySelector('.x').setAttribute('aria-label','Remove '+(nm||'row '+(i+1)))});
}
$('sendest').addEventListener('click',()=>{if(!last)return;window.sfTrack&&sfTrack('calculator_estimate',{kva:Math.round(last.kva||0)});if($('s'))$('s').value='MSEDCL Load Sanction';$('k').value=Math.round(last.kva||0);
 $('m').value=`Load estimate: connected ${last.kw.toFixed(1)} kW, max demand ~${Math.round(last.kva)} kVA (DF ${Math.round(last.df*100)}%, PF ${last.pf}).\n`+last.items.join('\n');
 $('m').dispatchEvent(new Event('input'));
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400)});
row('Motor',4,7.5,'kW');row('Lighting',1,5,'kW');
}
