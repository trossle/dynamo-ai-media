import asyncio,sys
from playwright.async_api import async_playwright
D=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1080,"height":1920})
        msgs=[]; pg.on("pageerror",lambda e: msgs.append(str(e)))
        await pg.goto(f"file://{D}/reel_built.html"); await pg.wait_for_timeout(800)
        for t in ts:
            await pg.evaluate(f"render({t},{int(t*30)})")
            await pg.screenshot(path=f"/tmp/st_{t}.jpg",type="jpeg",quality=70)
        print("errors:",msgs[:3]); await b.close()
asyncio.run(m())
from PIL import Image
ims=[Image.open(f"/tmp/st_{t}.jpg").resize((216,384)) for t in ts]
S=Image.new("RGB",(216*min(8,len(ims)),384*((len(ims)+7)//8)))
for i,im in enumerate(ims): S.paste(im,((i%8)*216,(i//8)*384))
S.save(f"{D}/sheet.png")
