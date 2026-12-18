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
  for (const slug of ['index','product','contact','blog',guide,'services','load-calculator','rent-boom-lift']) {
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
          if (!i.naturalWidth || i.getBoundingClientRect().right>innerWidth+1 && i.closest('.product-link')) throw Error(i.src)
        }))
      })
      if(slug==='product'){
        const card=page.locator('.product-link').first()
        await card.hover()
        assert.equal(await card.evaluate(e=>getComputedStyle(e).outlineStyle),'solid')
      }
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
  await go('index')
  if(await page.isVisible('#menu'))await page.click('#menu')
  await page.click('#ddb')
  assert(await page.isVisible('#ddp'))
  await page.keyboard.press('Escape')
  assert(!(await page.isVisible('#ddp')))
  await page.click('#nav a[href="blog.html"]')
  await page.click('.scards-blog article a >> nth=0')
  assert(await page.isVisible('article.prose'))
  await go('rent-boom-lift')
  await page.click('#nx')
  assert.match(await text('#e1'),/Choose/)
  await page.locator('#jobs label').first().click()
  await page.fill('#hm','15')
  assert.match(await text('#fit'),/above/)
  await go('contact')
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
async function run(){
  const browser=await chromium.launch({channel:process.env.CHROME_CHANNEL,args:['--disable-gpu','--num-raster-threads=1','--disable-skia-runtime-opts']})
  try{ for(const size of [[1440,960],[820,1180],[390,844]])await check(browser,...size) }
  finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
