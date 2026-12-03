import asyncio
from playwright.async_api import async_playwright
U=[('nsfwwan','https://www.nsfwwan.video/en'),('civgen','https://civitai.com/generate'),('boredsexy','https://boredsexy.studio/')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,u in U:
      pg=await b.new_page(viewport={'width':1280,'height':800})
      try:
        await pg.goto(u,timeout=45000,wait_until='domcontentloaded');await pg.wait_for_timeout(6000)
        await pg.screenshot(path=f'og3/shot-{n}.png');print(n,await pg.title())
        t=await pg.evaluate("document.body.innerText.replace(/\\s+/g,' ').slice(0,900)");print(t)
      except Exception as e: print(n,'ERR',e)
      await pg.close()
    await b.close()
asyncio.run(main())
