import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1440,'height':900})
    await pg.goto('https://uncensored-nsfw-ai.pages.dev/');await pg.evaluate("localStorage.setItem('nsfwai_age_ok_v1','1')");await pg.reload(wait_until='networkidle')
    await pg.evaluate("document.querySelector('.band').scrollIntoView()");await pg.wait_for_timeout(4000)
    print(await pg.evaluate("[...document.querySelectorAll('.big b .rw i, .big span .rw i')].slice(0,6).map(i=>{var s=getComputedStyle(i);return [i.textContent,s.fontWeight,s.opacity,s.color,s.fontFamily]})"))
    print(await pg.evaluate("document.fonts.check('500 40px \"Inter Tight\"')"), await pg.evaluate("[...document.fonts].filter(f=>f.family.includes('Tight')).map(f=>f.weight+':'+f.status)"))
    await b.close()
asyncio.run(main())
