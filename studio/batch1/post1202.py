import sys, asyncio
sys.path.insert(0, "/home/claude/batch")
from build import THEMES, frame, head, sub, cta, page, tile, ico, NAVY, SLATE, WHITE, GRADH
def followup():
    T = THEMES["navy"]
    card = f'''<div style="position:relative;margin-top:46px;display:flex;flex-direction:column;gap:22px">
<div style="align-self:center;display:flex;align-items:center;gap:12px;padding:14px 28px;border-radius:999px;background:rgba(255,255,255,.1);color:rgba(255,255,255,.85);font-size:26px;font-weight:600">{ico("phone","#7FF3EE",26)} Call ended · 2 min 14 s</div>
<div style="background:#fff;border-radius:36px;padding:28px 30px;box-shadow:0 40px 80px -36px rgba(0,0,0,.6)">
<div style="display:flex;align-items:center;gap:16px;padding-bottom:16px;border-bottom:2px solid #E3EBF2">
<span style="width:52px;height:52px;border-radius:50%;background:#25D366;display:inline-flex;align-items:center;justify-content:center">{ico("chat","#fff",28)}</span>
<div><div style="font-size:27px;font-weight:700;color:{NAVY}">WhatsApp to the caller</div><div style="font-size:22px;color:{SLATE}">Sent right after the call · Example</div></div></div>
<div style="margin-top:20px;align-self:flex-end;background:#DCF8C6;color:#123;border-radius:26px 26px 8px 26px;padding:20px 24px;font-size:27px;line-height:1.42;font-weight:500">
Thanks for calling Sharma Properties! 🏠<br>Here are the 2BHK prices you asked about, and the site address for Saturday 11 AM.<br>See you there!</div></div>
<div style="background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.14);border-radius:30px;padding:22px 26px;display:flex;align-items:center;gap:18px">
{tile("check","#12B5AE",size=56,isz=28,radius=16)}<div style="font-size:27px;line-height:1.35;color:#fff"><b>Your team gets a note too:</b><br><span style="color:rgba(255,255,255,.8)">"Wants 2BHK prices · visit Sat 11 AM"</span></div></div></div>'''
    body = head("The call ends.|The follow-up is already sent.", T, size=70, mt=0) + sub("Dynamo AI sends the caller a WhatsApp and alerts your team. No one has to remember.", T, 31, 22) + card
    return frame(T, body, cta(T))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(page(followup())); await pg.wait_for_timeout(400)
        await pg.screenshot(path="post.png", clip={"x":0,"y":0,"width":1080,"height":1350}); await b.close()
asyncio.run(main())
