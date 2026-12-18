
{
const JOB_WA='919594667999',JOB_MAIL='safelineelectricals@gmail.com';
const $=id=>document.getElementById(id);
const dlg=$('ja'),f=$('ja-f');
let opener=null;
const open=role=>{
 $('ja-role').value=role;$('ja-h').textContent='Apply: '+role;$('ja-err').textContent='';
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','');
 $('ja-n').focus();
 if(window.sfTrack)sfTrack('job_apply_open',{role});
};
document.addEventListener('click',e=>{const b=e.target.closest('[data-apply]');if(b){opener=b;open(b.dataset.apply);}});
$('ja-role').addEventListener('change',e=>{$('ja-h').textContent='Apply: '+e.target.value});
$('ja-x').addEventListener('click',()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
dlg.addEventListener('close',()=>{if(opener)opener.focus();});
f.addEventListener('submit',ev=>{
 ev.preventDefault();
 const how=ev.submitter&&ev.submitter.value==='mail'?'mail':'wa';
 const v=k=>$(k).value.trim();
 const chk=[['ja-n',!v('ja-n'),'Please enter your name.'],['ja-p',v('ja-p').replace(/\D/g,'').length<10,'Please enter a 10-digit mobile number.'],['ja-q',!v('ja-q'),'Please select your qualification.'],['ja-x2',!v('ja-x2'),'Please select your experience.'],['ja-l',!v('ja-l'),'Please enter where you live.']];
 let first=null;
 for(const [id,bad,msg] of chk){const el=$(id);el.removeAttribute('aria-invalid');const old=$(id+'-e');if(old)old.remove();
  if(bad){el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id+'-e');el.insertAdjacentHTML('afterend',`<span class="ferr" id="${id}-e">${msg}</span>`);first=first||el;}}
 if(first){$('ja-err').textContent='Please correct the highlighted fields.';first.focus();return;}
 $('ja-err').textContent='';
 const role=v('ja-role');
 const lines=['Hello Safeline Electricals, I want to apply for the '+role+' job.','','Name: '+v('ja-n'),'Mobile: '+v('ja-p'),'Qualification: '+v('ja-q'),'Experience: '+v('ja-x2'),'Lives in: '+v('ja-l'),v('ja-m')?'About my work: '+v('ja-m'):null].filter(x=>x!==null);
 const body=lines.join('\n');
 if(window.sfTrack)sfTrack('job_apply',{role,channel:how});
 if(how==='wa')window.open(`https://wa.me/${JOB_WA}?text=${encodeURIComponent(body)}`,'_blank','noopener');
 else location.href=`mailto:${JOB_MAIL}?subject=${encodeURIComponent('Job application: '+role+' – '+v('ja-n'))}&body=${encodeURIComponent(body+'\n\n(CV attached)')}`;
 dlg.close();
});
}
