import sys,asyncio
from playwright.async_api import async_playwright
url=sys.argv[1];out=sys.argv[2];pre=sys.argv[3] if len(sys.argv)>3 else ''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for name,w,h in [('desktop',1440,900),('mobile',390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1 if w>1000 else 2)
      pg=await ctx.new_page();errs=[];reqs=[];bad=[]
      pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:reqs.append(r.url))
      pg.on('response',lambda r:bad.append(f'{r.status} {r.url}') if r.status>=400 else None)
      await pg.goto(url,wait_until='networkidle');await pg.wait_for_timeout(1500)
      media_before=[u for u in reqs if '/media/' in u]
      await pg.screenshot(path=f'{out}/{pre}gate-{name}.png')
      lockedscroll=await pg.evaluate("[getComputedStyle(document.documentElement).overflow, getComputedStyle(document.getElementById('site')).display]")
      # under 18 test only on desktop
      await pg.select_option('#dd','10');await pg.select_option('#dm','6');await pg.select_option('#dy','1995')
      await pg.click('#enter');await pg.wait_for_timeout(2600)
      await pg.screenshot(path=f'{out}/{pre}{name}.png')
      H=await pg.evaluate("document.body.scrollHeight")
      for y in range(0,H,500):
        await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(100)
      await pg.wait_for_timeout(1500)
      await pg.evaluate("document.querySelector('.strip').scrollIntoView({block:'center',behavior:'instant'})");await pg.wait_for_timeout(2000)
      await pg.screenshot(path=f'{out}/{pre}{name}-strip.png')
      await pg.evaluate("document.querySelector('#list').scrollIntoView({behavior:'instant'})");await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f'{out}/{pre}{name}-list.png')
      await pg.click('.f[data-f="video"]');await pg.wait_for_timeout(500)
      vis=await pg.evaluate("document.querySelectorAll('.card:not(.hide)').length")
      await pg.click('.f[data-f="all"]');await pg.fill('#q','anime');await pg.wait_for_timeout(300)
      qa=await pg.evaluate("document.querySelectorAll('.card:not(.hide)').length")
      await pg.fill('#q','')
      info=await pg.evaluate("({sw:document.documentElement.scrollWidth,iw:innerWidth,broken:[...document.querySelectorAll('img')].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src).slice(0,5),stored:localStorage.getItem('nsfwai_age_ok_v1')})")
      await pg.reload(wait_until='networkidle');await pg.wait_for_timeout(800)
      rem=await pg.evaluate("document.documentElement.classList.contains('locked')")
      print(name,'media_before_pass',len(media_before),'locked',lockedscroll,'videoFilter',vis,'anime',qa,info,'stillLockedAfterReload',rem,'errs',errs,'bad',bad[:8])
      await ctx.close()
    # under-18
    ctx=await b.new_context();pg=await ctx.new_page();await pg.goto(url);await pg.select_option('#dd','1');await pg.select_option('#dm','1');await pg.select_option('#dy','2012');await pg.click('#enter');await pg.wait_for_timeout(300)
    print('u18 msg',await pg.text_content('#gerr'));await pg.wait_for_timeout(2500);print('u18 url',pg.url)
    await b.close()
asyncio.run(main())
