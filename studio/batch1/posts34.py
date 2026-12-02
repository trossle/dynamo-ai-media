import sys, asyncio
sys.path.insert(0, "/home/claude/batch")
from build import THEMES, frame, head, sub, cta, page, tile, ico, NAVY, SLATE, WHITE, GRADH
def clinic():
    T = THEMES["light"]
    rows = [("10:05 AM", "Wants an appointment tomorrow", "Booked · 11:30 AM"),
            ("10:12 AM", "Asked if the lab opens Sunday", "Answered"),
            ("10:26 AM", "When will my report be ready?", "Answered")]
    items = "".join(f'''<div style="display:flex;align-items:center;gap:20px;padding:22px 24px;border-radius:26px;background:#fff;box-shadow:0 20px 40px -26px rgba(6,30,70,.35)">
{tile("phone", size=58, isz=28, radius=16)}<div style="flex:1"><div style="font-size:22px;color:{SLATE};font-weight:600">{tm}</div><div style="font-size:29px;color:{NAVY};font-weight:600;line-height:1.25">{w}</div></div>
<span style="padding:10px 18px;border-radius:999px;background:rgba(18,181,174,.12);color:#0E8F89;font-size:22px;font-weight:700;white-space:nowrap">{d}</span></div>''' for tm, w, d in rows)
    door = f'''<div style="position:relative;margin-top:44px;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:600;color:{SLATE}"><span>🩺 Doctor in consultation</span><span>Example</span></div>{items}</div>'''
    body = head("The doctor is with a patient.|The phone still gets answered.", T, size=70, mt=0) + sub("Dynamo AI books appointments, answers timing questions and sends WhatsApp updates while your front desk is busy.", T, 31, 22) + door
    return frame(T, body, cta(T))
def coaching():
    T = THEMES["grad"]
    times = [("7:40 PM", "Fee for the JEE batch?"), ("8:55 PM", "Is there a demo class?"), ("9:30 PM", "Timings for Class 10?")]
    bub = "".join(f'''<div style="display:flex;align-items:center;gap:20px;padding:22px 26px;border-radius:28px;background:#fff;color:{NAVY};box-shadow:0 24px 50px -28px rgba(4,30,60,.6)">
<span style="font-size:24px;font-weight:700;color:#1670E0;width:118px">{tm}</span><span style="flex:1;font-size:29px;font-weight:600">"{q}"</span>
<span style="padding:8px 16px;border-radius:999px;background:rgba(18,181,174,.14);color:#0E8F89;font-size:22px;font-weight:700">Answered</span></div>''' for tm, q in times)
    card = f'''<div style="position:relative;margin-top:46px;display:flex;flex-direction:column;gap:16px">
<div style="font-size:24px;font-weight:600;color:rgba(255,255,255,.85)">Parent calls after office hours · Example</div>{bub}</div>'''
    body = head("Parents call after work.|Your front desk has gone home.", T, size=70, mt=0) + sub("Dynamo AI answers fee, batch and demo-class questions in the evening and sends the details on WhatsApp.", T, 31, 22) + card
    return frame(T, body, cta(T))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1350})
        for name, fn in [("Day8-Post", clinic), ("Day9-Post", coaching)]:
            await pg.set_content(page(fn())); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{name}.png", clip={"x":0,"y":0,"width":1080,"height":1350})
        await b.close()
asyncio.run(main())
