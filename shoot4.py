import asyncio,sys
from playwright.async_api import async_playwright
U=sys.argv[1];pre=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dv,vp in [('desktop',{'width':1440,'height':900}),('mobile',{'width':390,'height':844})]:
      ctx=await b.new_context(viewport=vp);pg=await ctx.new_page();errs=[];reqs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.on('request',lambda r:reqs.append(r.url))
      await pg.goto(U,wait_until='networkidle');await pg.wait_for_timeout(1200)
      media_before=[r for r in reqs if '/media/' in r]
      await pg.screenshot(path=f'{pre}gate-{dv}.png')
      await pg.select_option('#dd','10');await pg.select_option('#dm','5');await pg.select_option('#dy','1990')
      await pg.click('#enter');await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f'{pre}header-{dv}.png',clip={'x':0,'y':0,'width':vp['width'],'height':min(300,vp['height'])})
      chip=await pg.evaluate("(()=>{var a=document.querySelector('.top .abmade');var r=a.getBoundingClientRect();return [r.x,r.y,r.width,a.querySelector('img').naturalWidth,getComputedStyle(a).display]})()")
      await pg.evaluate("document.getElementById('hf').scrollIntoView()");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'{pre}hf-{dv}.png')
      await pg.evaluate("document.getElementById('m-hf-noctq').scrollIntoView()");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'{pre}hf-noctq-{dv}.png')
      await pg.evaluate("document.getElementById('m-hf-chatr').scrollIntoView()");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'{pre}hf-chatr-{dv}.png')
      broken=await pg.evaluate("[...document.querySelectorAll('#hf img')].filter(i=>i.complete&&i.naturalWidth==0).map(i=>i.src)")
      sw=await pg.evaluate("[document.documentElement.scrollWidth,innerWidth]")
      cnt=await pg.evaluate("document.getElementById('cnt').textContent")
      await pg.goto(U.rstrip('/')+'/terms/',wait_until='networkidle');await pg.wait_for_timeout(500)
      await pg.screenshot(path=f'{pre}terms-{dv}.png')
      print(dv,'media_before',len(media_before),'chip',chip,'broken',broken,'sw',sw,'cnt',cnt,'errs',errs[:3])
      await ctx.close()
    await b.close()
asyncio.run(main())
