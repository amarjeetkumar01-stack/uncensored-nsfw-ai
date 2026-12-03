import sys,asyncio
from playwright.async_api import async_playwright
url=sys.argv[1];out=sys.argv[2];pre=sys.argv[3]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for name,w,h in [('desktop',1440,900),('mobile',390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1 if w>1000 else 2)
      pg=await ctx.new_page();errs=[];reqs=[];bad=[]
      pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:reqs.append(r.url))
      pg.on('response',lambda r:bad.append(f'{r.status} {r.url}') if r.status>=400 else None)
      await pg.goto(url,wait_until='networkidle');await pg.wait_for_timeout(1200)
      mb=len([u for u in reqs if '/media/' in u])
      await pg.screenshot(path=f'{out}/{pre}gate-{name}.png')
      await pg.select_option('#dd','10');await pg.select_option('#dm','6');await pg.select_option('#dy','1995');await pg.click('#enter');await pg.wait_for_timeout(2800)
      await pg.screenshot(path=f'{out}/{pre}hero-{name}.png')
      async def at(sel,fn,off=0):
        await pg.evaluate(f"(()=>{{var e=document.querySelector('{sel}');scrollTo(0,e.getBoundingClientRect().top+scrollY-{off})}})()");await pg.wait_for_timeout(1800)
        await pg.screenshot(path=f'{out}/{pre}{fn}-{name}.png')
      await at('.band','band',20)
      await at('#best','best',0)
      await at('#m-lustify .gal','best-lustify',90)
      await at('#m-smoothwan','best-wan',90)
      await at('.webq','webq',90)
      H=await pg.evaluate("document.body.scrollHeight")
      for y in range(0,H,600):
        await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(60)
      await at('#list','list',0)
      await pg.click('.f[data-f="video"]');await pg.wait_for_timeout(300);vis=await pg.evaluate("document.querySelectorAll('.card:not(.hide)').length")
      await pg.click('.f[data-f="all"]')
      info=await pg.evaluate("({sw:document.documentElement.scrollWidth,iw:innerWidth,broken:[...document.querySelectorAll('img')].filter(i=>i.getAttribute('src')&&(!i.complete||!i.naturalWidth)).map(i=>i.src).slice(0,5)})")
      print(name,'media_before',mb,'video',vis,info,'errs',errs,'bad',bad[:6])
      await ctx.close()
    await b.close()
asyncio.run(main())
