import asyncio
from playwright.async_api import async_playwright
U=["https://tensor.art","https://pornpen.ai","https://frosting.ai","https://moescape.ai","https://artbot.site","https://dezgo.com","https://aitubo.ai","https://perchance.org/ai-text-to-image-generator","https://creator.nightcafe.studio","https://www.unstablediffusion.ai"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for u in U:
      pg=await b.new_page(viewport={'width':1280,'height':800})
      try:
        r=await pg.goto(u,timeout=40000,wait_until='domcontentloaded');await pg.wait_for_timeout(5000)
        t=await pg.evaluate("document.body.innerText.replace(/\\s+/g,' ').slice(0,500)")
        print('==',u,r.status if r else None,await pg.title(),'|',t)
      except Exception as e: print('==',u,'ERR',e)
      await pg.close()
    await b.close()
asyncio.run(main())
