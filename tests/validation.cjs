// Run inside a generated preview page. All submission paths stay offline.
module.exports = function validatePreview() {
  const $ = id => document.getElementById(id)
  const assert = (ok, label) => { if (!ok) throw Error(label) }
  const bytes = value => new TextEncoder().encode(value).length
  function set(field, value, event = 'input') {
    if (typeof field === 'string') field = $(field)
    field.value = value
    field.dispatchEvent(new Event(event, {bubbles:true}))
  }
  const fits = () => assert(document.documentElement.scrollWidth <= innerWidth + 1, 'page overflow')
  fits()
  if ($('qf')) {
    document.querySelector('[name=job]').checked = true
    $('nx').click()
    for (const height of ['0','-1',' ','abc','9m','1e3','200','201','Infinity']) {
      set('hm',height)
      $('nx').click()
      assert(!$('hm').closest('fieldset').hidden && $('hm').ariaInvalid === 'true' && $('est').textContent === '–',height)
    }
    set('hm','')
    assert($('hout').textContent.includes('floor'),'use floors')
    set('hm','13')
    assert($('fit').textContent.includes('reaches'),'exact reach')
    for (const height of ['13.01','13,01','199.99']) {
      set('hm',height)
      assert($('fit').textContent.includes('above') && $('est').textContent==='Price on call',height)
    }
    $('nx').click()
    $('ar').selectedIndex=1
    const day = n => new Date(Date.now()+19800000+n*86400000).toISOString().slice(0,10)
    set('dt',day(-1))
    $('nx').click()
    assert($('date-error').textContent && !$('dt').closest('fieldset').hidden,'past date')
    fits()
    for (const date of ['',day(0),day(1)]) {
      set('dt',date)
      $('nx').click()
      assert(!$('nm').closest('fieldset').hidden,'accepted date '+date)
      if (date!==day(1)) $('bk').click()
    }
    set('nm','Test')
    set('ph','9999999999')
    set('nt','🙂'.repeat(501))
    $('nx').click()
    assert(!$('qf').hidden && $('e4').textContent,'long notes')
    set('nt','🙂'.repeat(500))
    $('nx').click()
    assert($('qf').hidden && $('dh').textContent==='Preview only','lift preview')
    return
  }
  function invalid(field, output, button, extra=[]) {
    const original=field.value
    for (const value of ['-1','0','','1e999','abc',...extra]) {
      set(field,value)
      assert($(output).textContent==='–' && $(button).disabled, (field.id||field.ariaLabel)+' '+value)
    }
    set(field,original)
    assert(!$(button).disabled,'restored '+button)
  }
  if ($('qsend')) {
    invalid($('q_kva'),'o_v','qsend',['0.9'])
    for (const [value,expected] of [[1,'LT (415 V)'],[187,'LT (415 V)'],[188,'11 kV'],[3001,'22 kV']]) {
      set('q_kva',value)
      assert($('o_v').textContent===expected,expected)
    }
    for (const option of $('q_when').options) {
      set('q_when',option.value)
      $('qsend').click()
      assert($('t').value===option.value && $('m').value.includes('Power needed: '+option.value+'.'),option.value)
    }
    set('t','Immediately','change')
    assert($('m').value.includes('Power needed: Immediately.'),'changed timeline')
  }
  if ($('sendest')) {
    for (const field of document.querySelectorAll('.calc input[type=number]'))
      invalid(field,'o3','sendest',field.ariaLabel==='Quantity'?['1.5']:[])
    assert($('o1').textContent==='35.0 kW','connected load')
    $('sendest').click()
  }
  if ($('pfsend')) {
    for (const id of ['kwh','kvah','rate','mdkw','tpf']) invalid($(id),'r_pf','pfsend')
    set('kvah','')
    set('pfin','0.8')
    assert($('r_pf').textContent==='0.800','manual PF')
    invalid($('pfin'),'r_pf','pfsend',['1.01','0.29'])
    $('pfsend').click()
  }
  const topic=$('f').dataset.topic
  const prefix=topic?'Guide: '+topic+'\n':''
  if ($('m').value) assert($('remaining').textContent===(4000-bytes($('m').value))+' bytes remaining','calculator counter')
  set('n','Preview Test')
  set('p','9999999999')
  $('s').selectedIndex=1
  const exact='क'.repeat(1200)+'🙂'+'x'.repeat(396-bytes(prefix))
  set('m',exact+'a')
  $('f').requestSubmit()
  assert($('remaining').textContent.includes('Remove 1 byte') && !$('done').classList.contains('show'),'4001 bytes')
  set('m',exact)
  assert($('remaining').textContent==='0 bytes remaining','4000 bytes')
  for (const email of ['bad','a@b','a..b@example.org','@example.com']) {
    set('e',email)
    $('f').requestSubmit()
    assert($('e-e') && $('m').value===exact && $('e').value===email && !$('done').classList.contains('show'),'bad email '+email)
  }
  fits()
  for (const email of ['a+b@example.co.in','']) {
    set('e',email)
    $('f').requestSubmit()
    assert($('done').classList.contains('show'),'standard preview')
    if ($('m').value) assert(new URL($('send').href).searchParams.get('text').endsWith(prefix+$('m').value),'full text')
    $('edit').click()
    set('m','')
  }
}
