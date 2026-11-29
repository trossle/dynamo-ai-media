import sys, asyncio
sys.path.insert(0, "/home/claude/batch")
import build
from build import THEMES, frame, head, sub, cta, page, tile, ico, NAVY, SLATE, WHITE, GRADH

def no_expiry():
    T = THEMES["navy"]
    months = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    bars = "".join(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:14px;flex:1">
<div style="width:100%;height:330px;border-radius:22px;background:rgba(255,255,255,0.08);display:flex;align-items:flex-end;overflow:hidden">
<div style="width:100%;height:{h}%;border-radius:22px;background:{GRADH}"></div></div>
<span style="font-size:26px;font-weight:600;color:rgba(255,255,255,.75)">{m}</span></div>''' for m, h in zip(months, [100, 88, 88, 74, 74, 62, 62]))
    card = f'''<div style="position:relative;margin-top:56px;padding:40px 40px 34px;border-radius:36px;background:rgba(255,255,255,0.06);border:2px solid rgba(255,255,255,0.12)">
<div style="display:flex;justify-content:space-between;align-items:baseline;font-size:28px;font-weight:600;color:rgba(255,255,255,.8);margin-bottom:26px"><span>Your minute balance</span><span style="font-size:24px;opacity:.7">Example</span></div>
<div style="display:flex;gap:16px">{bars}</div>
<div style="margin-top:28px;font-size:30px;font-weight:600;line-height:1.35">Busy month? Use more. Quiet month? <span style="color:#7FF3EE">Nothing is lost.</span></div></div>'''
    body = head("Buy minutes once.|They never expire.", T, size=88, mt=0) + sub("₹4 per minute of calls. No monthly fee, no salary. Plans start at 2,000 minutes, with 10% extra free.", T, 32, 24) + card
    return frame(T, body, cta(T))

def every_call_sheet():
    T = THEMES["light"]
    rows = [("10:12 AM", "Hindi", "Wants price list", "WhatsApp sent"),
            ("12:40 PM", "English", "Site visit, Sat 11 AM", "Visit booked"),
            ("4:05 PM", "Tamil", "Asked for the owner", "Transferred"),
            ("9:58 PM", "Hindi", "Delivery question", "Answered")]
    hdr = "".join(f'<div style="font-size:22px;font-weight:700;color:{SLATE};letter-spacing:.5px;padding:18px 16px;background:#F3F8FB;border-bottom:2px solid #DCE8EF">{h}</div>' for h in ("Time", "Language", "Caller wants", "Done"))
    cells = ""
    for i, (a, b, c, d) in enumerate(rows):
        bg = "#FFFFFF"
        cells += (f'<div style="font-size:26px;font-weight:600;color:#1670E0;padding:22px 16px;background:{bg};border-bottom:2px solid #EDF3F7">{a}</div>'
                  f'<div style="font-size:26px;color:{NAVY};padding:22px 16px;background:{bg};border-bottom:2px solid #EDF3F7">{b}</div>'
                  f'<div style="font-size:26px;font-weight:600;color:{NAVY};padding:22px 16px;background:{bg};border-bottom:2px solid #EDF3F7;line-height:1.25">{c}</div>'
                  f'<div style="padding:16px;background:{bg};border-bottom:2px solid #EDF3F7;display:flex;align-items:center"><span style="padding:8px 16px;border-radius:999px;background:rgba(18,181,174,.12);color:#0E8F89;font-size:22px;font-weight:700;white-space:nowrap">{d}</span></div>')
    sheet = f'''<div style="position:relative;margin-top:50px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 30px 60px -30px rgba(6,30,70,.35)">
<div style="display:flex;align-items:center;gap:14px;padding:20px 22px;background:#0E8F5A;color:#fff;font-size:26px;font-weight:700">
<span style="width:34px;height:34px;border-radius:8px;background:#fff;display:inline-flex;align-items:center;justify-content:center;color:#0E8F5A;font-size:22px">▦</span>Calls · Your Google Sheet<span style="margin-left:auto;font-size:22px;font-weight:600;opacity:.85">Example</span></div>
<div style="display:grid;grid-template-columns:160px 150px 1fr 236px">{hdr}{cells}</div></div>'''
    body = head("Every call,|already in your sheet.", T, size=86, mt=0) + sub("Dynamo AI answers, writes a short summary, and fills your Google Sheet or CRM. Recording included.", T, 32, 24) + sheet
    return frame(T, body, cta(T))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in [("Day5-Post", no_expiry), ("Day6-Post", every_call_sheet)]:
            await pg.set_content(page(fn())); await pg.wait_for_timeout(300)
            p = f"/home/claude/batch1/Dynamo-AI-{name}.png"
            await pg.screenshot(path=p, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            print(p)
        await b.close()
asyncio.run(main())
