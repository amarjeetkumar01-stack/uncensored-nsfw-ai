import asyncio,time
from playwright.async_api import async_playwright
U=f'https://uncensored-nsfw-ai.pages.dev/?cb={int(time.time())}'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dv,vp in [('desktop',{'width':1440,'height':900}),('mobile',{'width':390,'height':844})]:
      ctx=await b.new_context(viewport=vp);pg=await ctx.new_page();errs=[];reqs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:reqs.append(r.url))
      await pg.goto(U,wait_until='networkidle');await pg.wait_for_timeout(1000)
      mb=len([r for r in reqs if '/media/' in r])
      await pg.screenshot(path=f'v5-gate-{dv}.png')
      await pg.select_option('#dd','10');await pg.select_option('#dm','5');await pg.select_option('#dy','1990')
      await pg.click('#enter');await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f'v5-hero-{dv}.png')
      pos=await pg.evaluate("(()=>{var o=id=>{var el=document.getElementById(id);return Math.round(el.getBoundingClientRect().top+scrollY)};return {hf:o('hf'),best:o('best'),list:o('list'),total:document.documentElement.scrollHeight,first_card:document.querySelector('.grid .card h3').textContent,new_tags:document.querySelectorAll('.tg.t-new').length,nav:[...document.querySelectorAll('.top nav a')].map(a=>a.textContent).join('|'),note:document.querySelector('.hero .note').textContent}})()")
      await pg.evaluate("window.scrollTo(0,document.querySelector('.band').getBoundingClientRect().bottom+scrollY-200)");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'v5-after-band-{dv}.png')
      await pg.evaluate("document.getElementById('m-hf-noctq').scrollIntoView()");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'v5-hf-noctq-{dv}.png')
      await pg.evaluate("document.getElementById('list').scrollIntoView()");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'v5-list-{dv}.png')
      sw=await pg.evaluate("[document.documentElement.scrollWidth,innerWidth]")
      broken=await pg.evaluate("[...document.querySelectorAll('img')].filter(i=>i.complete&&i.src&&i.naturalWidth==0).map(i=>i.src)")
      print(dv,'media_before_gate',mb,pos,'sw',sw,'broken',broken,'errs',errs[:2])
      await ctx.close()
    await b.close()
asyncio.run(main())
