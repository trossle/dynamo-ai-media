import sys, asyncio, html as H
sys.path.insert(0, "/home/claude/batch")
from build import THEMES, frame, head, sub, cta, page, tile, ico, NAVY, SLATE, WHITE, GRADH

def ivr():
    T = THEMES["light"]
    menu = "".join(f'<div style="display: flex; align-items: center; gap: 16px; padding: 14px 0; border-bottom: 2px solid #E3EBF2"><span style="width: 52px; height: 52px; border-radius: 14px; background: #E3EBF2; color: {SLATE}; font-size: 28px; font-weight: 700; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{k}</span><span style="font-size: 26px; font-weight: 600; color: {SLATE}; line-height: 1.25">{H.escape(v)}</span></div>'
                   for k, v in [("1", "for sales"), ("2", "for support"), ("3", "for accounts"), ("9", "to hear this menu again")])
    left = f'''<div style="flex: 1; border-radius: 34px; background: #fff; padding: 30px 30px 26px; box-shadow: 0 30px 60px -30px rgba(6,30,70,.35)">
<div style="font-size: 22px; font-weight: 700; letter-spacing: 3px; color: {SLATE}">PHONE MENU</div>
<div style="font-size: 30px; font-weight: 700; color: {NAVY}; margin: 10px 0 6px">"Press…"</div>{menu}
<div style="margin-top: 20px; padding: 12px 18px; border-radius: 16px; background: #EEF4F8; font-size: 24px; font-weight: 700; color: {SLATE}; text-align: center">Caller hung up</div></div>'''
    def b(me, txt):
        return (f'<div style="align-self: {"flex-end" if me else "flex-start"}; max-width: 360px; padding: 16px 20px; border-radius: {"24px 24px 6px 24px" if me else "24px 24px 24px 6px"}; '
                f'background: {"#fff" if me else "rgba(255,255,255,.22)"}; color: {NAVY if me else WHITE}; font-size: 25px; font-weight: 600; line-height: 1.3">{H.escape(txt)}</div>')
    right = f'''<div style="flex: 1; border-radius: 34px; background: {GRADH}; padding: 30px 26px 26px; box-shadow: 0 30px 60px -30px rgba(6,30,70,.5); display: flex; flex-direction: column; gap: 14px">
<div style="font-size: 22px; font-weight: 700; letter-spacing: 3px; color: #04263F">DYNAMO AI · EXAMPLE CALL</div>
{b(True, "Hello! How can I help you today?")}{b(False, "Is the 2 BHK still available?")}{b(True, "Yes, it is. Shall I book a site visit for Saturday?")}
<div style="margin-top: auto; padding: 12px 18px; border-radius: 16px; background: #0B1B2E; font-size: 24px; font-weight: 700; color: #7FF3EE; text-align: center">Visit booked ✓</div></div>'''
    body = head("Press 1 for sales.|Or just talk.", T, size=96, mt=0)
    body += f'<div style="position: relative; display: flex; gap: 26px; margin-top: 46px">{left}{right}</div>'
    body += sub("No menus, no buttons. Dynamo AI talks with your callers in Hindi, English and regional languages.", T, size=31, mt=34)
    return frame(T, body, cta(T))

def onecall():
    T = THEMES["navy"]
    rows = "".join(f'<div style="display: flex; align-items: center; gap: 18px; padding: 16px 0; border-bottom: 2px solid #E3EBF2"><span style="width: 44px; height: 44px; border-radius: 50%; background: {GRADH}; color: #04263F; font-size: 26px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0">✓</span><span style="font-size: 29px; font-weight: 600; color: {NAVY}">{H.escape(v)}</span></div>'
                   for v in ["Answered on the first ring", "Caller's questions answered", "Recording + 2-line summary saved", "WhatsApp follow-up sent to the caller"])
    card = f'''<div style="position: relative; margin-top: 46px; border-radius: 38px; background: #fff; padding: 34px 40px 30px; box-shadow: 0 40px 80px -36px rgba(0,0,0,.6)">
<div style="display: flex; justify-content: space-between; align-items: center"><span style="font-size: 22px; font-weight: 700; letter-spacing: 3px; color: {SLATE}">EXAMPLE CALL · 3 MIN</span>
<span style="font-size: 26px; font-weight: 700; color: #1670E0">3 × ₹4 = ₹12</span></div>{rows}</div>'''
    body = head("One 3-minute call.|₹12 of call time.", T, size=96, mt=0) + card
    body += sub("₹4 per minute of call time. No salary, no seat fee.", T, size=32, mt=34)
    return frame(T, body, cta(T))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in [("ivr", ivr), ("onecall", onecall)]:
            await pg.set_content(page(fn())); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/batch1/{name}.jpg", type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        await b.close()
asyncio.run(main())
