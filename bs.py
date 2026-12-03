import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1280,'height':800})
    await pg.goto('https://boredsexy.studio/',wait_until='domcontentloaded');await pg.wait_for_timeout(4000)
    await pg.get_by_text('I AM 18 OR OLDER').first.click();await pg.wait_for_timeout(5000)
    await pg.screenshot(path='og3/shot-boredsexy-in.png')
    t=await pg.evaluate("document.body.innerText.replace(/\\s+/g,' ').slice(0,3000)");print(t)
    for path in ['/terms','/pricing']:
      try:
        await pg.goto('https://boredsexy.studio'+path,wait_until='domcontentloaded');await pg.wait_for_timeout(3000)
        t=await pg.evaluate("document.body.innerText.replace(/\\s+/g,' ')");import re
        print('==',path,len(t));
        for k in ['undress','nudif','real person','real people','consent','face','minor','free','credit','price','\\$']:
          m=re.search(k,t,re.I)
          if m: print(k,'::',t[max(0,m.start()-150):m.end()+150])
      except Exception as e: print(path,e)
    await b.close()
asyncio.run(main())
