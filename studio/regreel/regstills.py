import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
import reg1205 as M
from reg import CSS, JS
from PIL import Image
from playwright.async_api import async_playwright
async def go(R, ts, out):
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{R["html"]}<script>{JS}{R["js"]}</script></body></html>'
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1920}); await pg.set_content(html); await pg.wait_for_timeout(400)
        ims=[]
        for t in ts:
            await pg.evaluate(f"render({t})"); await pg.screenshot(path="/tmp/rs.jpg", type="jpeg", quality=70); ims.append(Image.open("/tmp/rs.jpg").resize((270,480)))
        await b.close()
    S=Image.new("RGB",(270*len(ims),480))
    for i,im in enumerate(ims): S.paste(im,(270*i,0))
    S.save(out)
asyncio.run(go(M.R10,[1.0,2.6,6.0,9.5,13.0],"/tmp/r10.png")); asyncio.run(go(M.R11,[1.2,3.5,6.6,8.5,13.0],"/tmp/r11.png"))
