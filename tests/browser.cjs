const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const {pathToFileURL} = require('node:url')

async function check(browser,width,height) {
  const page = await browser.newPage({viewport:{width,height},reducedMotion:'reduce'})
  page.setDefaultTimeout(5000)
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.route('**/*',r=>r.request().url().startsWith('file:') && r.request().method()==='GET'?r.continue():r.abort())
  await page.addInitScript(()=>{ window.setInterval=()=>0 })
  const go=(slug,root='.candidate')=>page.goto(pathToFileURL(path.resolve(root,'preview',slug+'.html')).href)
  const text=selector=>page.locator(selector).innerText()
  const guide=fs.readdirSync('.baseline/preview').find(x=>x.startsWith('guide-')).slice(0,-5)
  for (const slug of ['index','product','ht-lt-connection-check','power-factor-calculator','electrical-contractor-in-mumbai','load-calculator','rent-boom-lift','privacy-policy']) {
    // Require a byte-identical pair. Repeat fresh navigations for transient image rasterization.
    for(let attempt=1;attempt<=3;attempt++){
    let original
    for (const root of ['.baseline','.candidate']) {
      await page.setViewportSize({width,height})
      await page.mouse.move(0,0)
      await go(slug,root)
      // Nested SVG animations have their own clock outside document animations.
      const emblem=fs.readFileSync(root+'/preview/img/emblem-live.svg','utf8')
        .replace('</svg>','<style>*{animation:none!important}</style></svg>')
      await page.evaluate(svg=>{
        for(const img of document.querySelectorAll('img[src$="emblem-live.svg"]'))
          img.src='data:image/svg+xml,'+encodeURIComponent(svg)
      },emblem)
      await page.evaluate(async()=>{
        await Promise.all([...document.images].map(async i=>{
          i.loading='eager'
          await i.decode()
          if (!i.naturalWidth || i.getBoundingClientRect().right>innerWidth+1 && i.closest('.product-grid')) throw Error(i.src)
        }))
      })
      if(slug==='index' && root==='.candidate'){
        const thumbs=page.locator('#guides .guide-thumb')
        assert.equal(await thumbs.count(),3)
        assert(await thumbs.evaluateAll(imgs=>imgs.every(i=>i.naturalWidth && i.clientWidth>0)))
        // Compare the rest of the homepage with the original text-only cards.
        await thumbs.evaluateAll(imgs=>imgs.forEach(i=>i.remove()))
      }
      if(slug==='rent-boom-lift'){
        if(root==='.candidate')assert.doesNotMatch(await text('body'),/representative image/i)
        // Normalize only the two edited strings for the historical screenshot.
        else await page.evaluate(()=>{
          const cap=[...document.querySelectorAll('figcaption')].find(c=>c.textContent.includes('(Representative image)'))
          cap.lastChild.textContent=cap.lastChild.textContent.replace(' (Representative image)','')
          const footer=document.querySelector('.cp')
          footer.lastChild.textContent=footer.lastChild.textContent.replace('Photos marked "representative image" are stock photos.','Some photos are stock images.')
        })
      }
      if(slug==='product'){
        if(root==='.candidate'){
          const cards=page.locator('#cards .product-link')
          assert.equal(await cards.count(),32)
          const photos=await cards.locator('img').evaluateAll(images=>images.map(i=>{
            const rect=i.getBoundingClientRect()
            return [i.src,rect.width,rect.height,i.closest('a').getBoundingClientRect().top]
          }))
          assert.equal(new Set(photos.map(i=>i[0])).size,32)
          assert.equal(photos.filter(i=>i[3]===photos[0][3]).length,width>800?3:2)
          for(const [,w,h] of photos)assert(w>0 && h>0)
          for(const id of ['street','mast','industrial','switchgear','distribution','poles']){
            assert.equal(await page.locator('#'+id).count(),1)
          }
          await cards.first().hover()
          assert.match(await text('#contact'),/quote for supply alone/)
          assert.equal(await page.locator('#count').innerText(),'32')
        }
        // Compare unchanged navigation, form and footer around the redesigned catalogue.
        await page.addStyleTag({content:'.catalog,#contact h2 + p{display:none!important}'})
        await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}))
        await page.mouse.move(0,0)
      }
      // The new remaining-byte counter is verified separately below.
      if(root==='.candidate')await page.addStyleTag({content:'#remaining{display:none!important}'})
      await page.waitForTimeout(150)
      const shot=await page.screenshot({fullPage:true,animations:'disabled'})
      if(!original) original=shot
      else if(shot.equals(original)) break
      else if(attempt===3){
        fs.mkdirSync('test-results',{recursive:true})
        for(const [name,data] of Object.entries({original,shot}))fs.writeFileSync('test-results/'+slug+width+name+'.png',data)
        throw Error('Pixel mismatch '+slug+' '+width)
      } else {
        original=null
      }
    }
    if(original)break
    }
  }
  await page.setViewportSize({width,height})
  if(width!==820){
    const validate=require('./validation.cjs')
    const pages=fs.readdirSync('.candidate/preview').filter(name=>name.endsWith('.html')
      && /id="(?:f|qf)"/.test(fs.readFileSync('.candidate/preview/'+name,'utf8')))
    assert.equal(pages.filter(name=>fs.readFileSync('.candidate/preview/'+name,'utf8').includes('id="qf"')).length,5)
    for(const name of pages){
      await go(name.slice(0,-5))
      await page.evaluate(validate)
    }
    await page.goto(pathToFileURL(path.resolve('.candidate/preview/contact.html')).href+'?guide=guide-earthing-testing')
    assert(await page.locator('#f').getAttribute('data-topic'))
    await page.evaluate(validate)
  }
  await go('product')
  await page.locator('.catalog .quick a').click()
  assert(page.url().endsWith('#contact'))
  assert.equal(await page.locator('#s').inputValue(),'Product supply')
  await go('index')
  if(await page.isVisible('#menu'))await page.click('#menu')
  await page.click('#ddb')
  assert(await page.isVisible('#ddp'))
  await page.keyboard.press('Escape')
  assert(!(await page.isVisible('#ddp')))
  await page.click('#nav a[href="blog.html"]')
  const thumbnail=await page.locator('.scards-blog .guide-thumb').first().getAttribute('src')
  await page.click('.scards-blog article a >> nth=0')
  const photo=page.locator('article.prose .guide-cover img')
  assert.equal(await photo.getAttribute('src'),thumbnail)
  assert(await photo.evaluate(async img=>{
    await img.decode()
    const box=img.getBoundingClientRect()
    const heading=document.querySelector('article.prose h2').getBoundingClientRect()
    return innerWidth>760 ? box.left>heading.left && box.top<heading.bottom : box.bottom<=heading.top
  }))
  assert(await page.isVisible('article.prose'))
  for(const slug of ['product','contact','ht-lt-connection-check','power-factor-calculator','electrical-contractor-in-mumbai','load-calculator','clients','tools','statuary','calculators','blog',guide,'guide-earthing-testing','careers','services','ht-joint-kit','22-11-kv-rmu']){
    await go(slug)
    assert.equal(await page.locator('#f').count(),['product','contact','ht-lt-connection-check','power-factor-calculator','electrical-contractor-in-mumbai','load-calculator','services','ht-joint-kit','22-11-kv-rmu'].includes(slug)?1:0)
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),slug+' overflow')
    await page.evaluate(()=>Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()})))
    if(slug==='guide-earthing-testing'){
      await page.click('.ctabox a.btn')
      assert.equal(await page.inputValue('#s'),'Earthing System')
      assert.match(await text('#contact h2 + p'),/earth/i)
      assert.equal(await page.locator('#f').getAttribute('data-origin'),'/guide-earthing-testing.php')
    }
    if(slug==='statuary'){
      await page.click('main a.btn-red')
      assert.equal(await text('#contact h2'),'Request registration documents')
      assert(!(await page.isVisible('#k')))
      assert.equal(await page.inputValue('#s'),'Company profile / vendor registration documents')
    }
  }
  await go('rent-boom-lift')
  await page.click('#nx')
  assert.match(await text('#e1'),/Choose/)
  await page.locator('#jobs label').first().click()
  await page.fill('#hm','15')
  assert.match(await text('#fit'),/above/)
  await go('profile')
  assert.equal(await page.locator('form, .gal').count(),0)
  assert(await page.isVisible('.dir-photo'))
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  await page.click('#contact a.btn-red')
  await page.waitForURL('**/contact.html?request=profile#contact',{waitUntil:'domcontentloaded'})
  await page.waitForSelector('#f[data-origin="/profile.php"]')
  assert.equal(await page.inputValue('#s'),'Company profile / vendor registration documents')
  await go('profile')
  await page.click('#contact a.btn-line')
  assert.equal(await page.inputValue('#s'),'')
  await page.click('#f button[type=submit]')
  assert.equal(await page.locator('#f [aria-invalid=true]').count(),3)
  await page.fill('#n','Preview Test')
  await page.fill('#p','9999999999')
  await page.selectOption('#s',{index:1})
  await page.click('#f button[type=submit]')
  await page.waitForSelector('#done.show')
  await go('load-calculator')
  assert.equal(await text('#o1'),'35.0 kW')
  await page.click('#pre [data-i="0"]')
  assert.equal(await text('#o1'),'42.5 kW')
  await go('power-factor-calculator')
  await page.fill('#pfin','0.8')
  assert.equal(await text('#r_pf'),'0.800')
  await go('ht-lt-connection-check')
  await page.fill('#q_kva','188')
  assert.equal(await text('#o_v'),'11 kV')
  assert.deepEqual(errors,[])
  await page.close()
  console.log(width,'passed')
}
// Exercise production scripts without reaching the network, submitting mail or sending analytics.
async function retryCheck(browser,lift,width){
  const page=await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce'})
  page.setDefaultTimeout(5000)
  const name=lift?'rent-boom-lift':'contact'
  const site='.candidate/site/'
  const html=fs.readFileSync(site+name+'.php','utf8')
    .replace(/<\?php if \(time\(\) >= \d+\) \{ \?>[\s\S]*?<\?php \} \?>/g,'')
  const cases=['silent','rejected','wrong-type','limit','server','offline','timeout','malformed','success','silent']
  let attempts=0
  const bodies=[]
  await page.route('**/*',async route=>{
    const r=route.request(),url=new URL(r.url())
    if(url.host==='challenges.cloudflare.com')return route.fulfill({contentType:'application/javascript',body:
      'window.turnstile={render:()=>1,getResponse:()=>"test",reset:()=>window.resets++};window.__tsReady()'})
    if(url.host!=='test.invalid')return route.abort()
    if(r.resourceType()==='document')return route.fulfill({contentType:'text/html',body:html})
    if(r.method()==='POST'){
      bodies.push(new URLSearchParams(r.postData()))
      const type=cases[attempts++]
      if(type==='offline')return route.abort()
      if(type==='timeout')return route.fulfill({status:504})
      if(type==='malformed')return route.fulfill({body:'invalid'})
      if(type==='limit'||type==='server')return route.fulfill({status:type==='limit'?429:503,json:{ok:true,accepted:true}})
      if(type==='wrong-type')return route.fulfill({json:{ok:true,accepted:'true'}})
      if(type==='silent')return route.fulfill({json:{ok:true}})
      return route.fulfill({json:{ok:type==='success',accepted:type==='success'}})
    }
    return route.abort()
  })
  await page.addInitScript(()=>{
    window.resets=0
    window.counts=()=>[window.dataLayer.filter(x=>x.event==='generate_lead').length,
      window.dataLayer.filter(x=>x[0]==='event'&&x[1]==='conversion').length]
  })
  await page.goto('https://test.invalid/'+name+'.php'+(lift?'':'?guide=guide-earthing-testing#contact'))
  if(lift){
    await page.locator('#jobs label').first().click()
    await page.waitForSelector('#hm')
    await page.click('#nx')
    await page.selectOption('#ar',{index:1})
    await page.click('#nx')
  }
  await page.fill(lift?'#nm':'#n','Local test')
  await page.fill(lift?'#ph':'#p','9999999999')
  assert.deepEqual(await page.evaluate(()=>window.counts()),[0,0])
  const details='Taloja & Panvel + ₹ / #1'
  await page.fill(lift?'#nt':'#m',details)
  const submit=lift?'#nx':'#f button[type=submit]'
  let leads=0
  for(const [i,type] of cases.entries()){
    await page.click(i===0||cases[i-1]==='success'?submit:'#retry')
    if(type==='success'){
      await page.waitForSelector('#done')
      assert.match(await page.innerText('#done h3'),/received/)
      leads++
      await page.click(lift?'#again':'#edit')
    }else{
      await page.waitForSelector('#recovery')
      assert(!await page.isVisible('#done'))
      const status=await page.innerText('#enquiry-status')
      if(['offline','timeout'].includes(type))assert.match(status,/couldn’t confirm/)
      else assert.equal(status,'We couldn’t submit your enquiry. Please try again or email us directly.')
      assert(await page.evaluate(()=>document.activeElement.id==='enquiry-status'&&document.documentElement.scrollWidth<=innerWidth))
      const email=new URL(await page.getAttribute('#enquiry-email','href'))
      const wa=new URL(await page.getAttribute('#enquiry-wa','href'))
      assert.equal(email.protocol+email.pathname,'mailto:safelineelectricals@gmail.com')
      assert.equal(wa.origin+wa.pathname,'https://wa.me/919372156520')
      const msg=email.searchParams.get('body')
      assert.equal(msg,wa.searchParams.get('text'))
      for(const part of [details,'Local test','9999999999',lift?'Height:':'Guide:'])assert(msg.includes(part))
      assert(!msg.includes('cf-turnstile'))
      assert.equal(await page.inputValue(lift?'#nt':'#m'),details)
    }
    assert.equal(attempts,i+1)
    assert.deepEqual(await page.evaluate(()=>window.counts()),[leads,leads])
  }
  await page.click('#revise')
  assert(await page.isVisible(submit))
  if(!lift){
    assert.equal(await page.evaluate(()=>window.resets),cases.length)
    assert.equal(bodies[1].get('page'),'/guide-earthing-testing.php')
    assert.match(bodies[1].get('message'),/Guide: .*earth/i)
  }
  await page.close()
  console.log(name,'failure, retry, conversion and filtered submission passed')
}

async function quoteCheck(browser,width){
  const page=await browser.newPage({viewport:{width,height:850},reducedMotion:'reduce'})
  page.setDefaultTimeout(8000)
  const errors=[], requests=[]
  page.on('pageerror',e=>errors.push(e.message))
  const html=fs.readFileSync('.candidate/site/product.php','utf8')
  await page.route('**/*',async route=>{
    const req=route.request(),url=new URL(req.url())
    if(url.host==='challenges.cloudflare.com')return route.fulfill({contentType:'application/javascript',body:
      'window.turnstile={render:()=>1,getResponse:()=>"test",remove(){},reset(){}};window.__tsReady()'})
    if(url.host!=='test.invalid')return route.abort()
    if(req.resourceType()==='document')return route.fulfill({contentType:'text/html',body:html})
    if(req.method()==='POST'&&url.pathname==='/send.php'){
      requests.push(req.postDataBuffer().toString())
      return route.fulfill({json:requests.length===1?{ok:true}:{ok:true,accepted:true}})
    }
    return route.abort()
  })
  await page.goto('https://test.invalid/product.php')
  const click=name=>page.getByRole('button',{name,exact:true}).click()
  await page.fill('#q','RMU')
  if(width<681)await click('Filters')
  await page.locator('select[data-spec]:visible').selectOption({label:'22 kV'})
  if(width<681)await click('Show products')
  await page.click('#cards [data-id="39"]')
  assert.equal(await page.inputValue('[name=variant]'),'22 kV')
  await click('Add to quotation')
  await click('Add custom requirement')
  await page.fill('#workflow [name=name]','Plant expansion')
  await page.setInputFiles('#files',{name:'boq.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4\n%%EOF')})
  await click('Add to quotation')
  await click('Request quotation')
  for(const [field,value] of Object.entries({name:'Local Test',phone:'9999999999',company:'Test Facility',email:'test@example.com'})){
    await page.fill('#workflow [name='+field+']',value)
  }
  await page.selectOption('#workflow [name=scope]',{index:2})
  await page.fill('#workflow [name=address]','Taloja')
  await page.fill('#workflow [name=pin]','410208')
  await page.selectOption('#workflow [name=crane]',{label:'Include in quote'})
  await click('Review request')
  assert.match(await page.innerText('#modal'),/Plant expansion/)
  assert(await page.locator('#modal').evaluate(d=>d.scrollWidth<=d.clientWidth+1))
  await click('Submit request')
  await page.waitForSelector('#modal [data-act="retryQuote"]')
  assert.match(await page.innerText('#modal'),/couldn’t submit/)
  await click('Try Again')
  await click('Submit request')
  await page.waitForSelector('#title:text("Request submitted")')
  const ref=(await page.innerText('#modal')).match(/SE-[A-F0-9]{8}/)[0]
  assert.equal(requests.length,2)
  for(const body of requests)for(const part of [ref,'Plant expansion','22 kV','410208','Include in quote','boq.pdf','cf-turnstile-response'])assert(body.includes(part),part)
  assert.equal(await page.locator('#basket b').innerText(),'0')
  assert.deepEqual(errors,[])
  await page.close()
}

async function run(){
  const browser=await chromium.launch({channel:process.env.CHROME_CHANNEL,args:['--disable-gpu','--num-raster-threads=1','--disable-skia-runtime-opts']})
  try{ for(const width of [390,1440])await quoteCheck(browser,width); for(const width of [390,1440])for(const lift of [false,true])await retryCheck(browser,lift,width); for(const size of [[1440,960],[820,1180],[390,844]])await check(browser,...size) }
  finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
