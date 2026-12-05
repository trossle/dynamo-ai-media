import sys, asyncio, html as H
sys.path.insert(0, "/home/claude/batch")
from build import THEMES, frame, head, sub, cta, page, tile, ico, NAVY, SLATE, WHITE, GRADH

def hours():
    T = THEMES["light"]
    shop = f'''<div style="position: relative; flex: 1; border-radius: 34px; background: #fff; padding: 34px 34px 38px; box-shadow: 0 30px 60px -30px rgba(6,30,70,.4)">
<div style="width: 40px; height: 40px; border-radius: 50%; border: 4px solid #C9D6E0; margin: -10px auto 18px"></div>
<div style="font-size: 26px; font-weight: 700; letter-spacing: 3px; color: {SLATE}; text-align: center">YOUR SHOP</div>
<div style="margin-top: 18px; border-radius: 22px; background: #EEF4F8; padding: 26px 10px; text-align: center">
<div style="font-size: 30px; font-weight: 700; color: {SLATE}">OPEN</div><div style="font-size: 52px; font-weight: 700; color: {NAVY}; line-height: 1.1">10 AM<br>to 8 PM</div></div>
<div style="margin-top: 22px; font-size: 26px; font-weight: 600; color: {SLATE}; text-align: center">Closed after 8.<br>Team gone home.</div></div>'''
    phone = f'''<div style="position: relative; flex: 1; border-radius: 34px; background: {GRADH}; padding: 34px 34px 38px; box-shadow: 0 30px 60px -30px rgba(6,30,70,.55)">
<div style="display: flex; justify-content: center; margin: -6px 0 16px">{tile("phone", "#0B1B2E", 56, 28, 16)}</div>
<div style="font-size: 26px; font-weight: 700; letter-spacing: 3px; color: #04263F; text-align: center">YOUR PHONE</div>
<div style="margin-top: 18px; border-radius: 22px; background: #fff; padding: 26px 10px; text-align: center">
<div style="font-size: 30px; font-weight: 700; color: #0E8F8A">ANSWERED</div><div style="font-size: 52px; font-weight: 700; color: {NAVY}; line-height: 1.1">24×7<br>first ring</div></div>
<div style="margin-top: 22px; font-size: 26px; font-weight: 600; color: #04263F; text-align: center">By Dynamo AI.<br>Even at midnight.</div></div>'''
    body = head("Shop hours: 10 to 8.|Phone hours: always.", T, size=84, mt=0)
    body += f'<div style="position: relative; display: flex; gap: 28px; margin-top: 52px">{shop}{phone}</div>'
    body += sub("Late callers still get answered. You get a summary, and they get a WhatsApp follow-up.", T, size=31, mt=36)
    return frame(T, body, cta(T))

def whatsapp():
    T = THEMES["navy"]
    def b(me, txt):
        return (f'<div style="align-self: {"flex-end" if me else "flex-start"}; max-width: 700px; padding: 22px 28px; border-radius: {"30px 30px 8px 30px" if me else "30px 30px 30px 8px"}; '
                f'background: {GRADH if me else "#fff"}; color: {"#04263F" if me else NAVY}; font-size: 31px; font-weight: {700 if me else 600}; line-height: 1.32">{H.escape(txt)}</div>')
    chat = f'''<div style="position: relative; margin-top: 44px; border-radius: 36px; background: rgba(255,255,255,0.07); border: 2px solid rgba(255,255,255,0.12); padding: 30px 30px 34px; display: flex; flex-direction: column; gap: 16px">
<div style="font-size: 22px; font-weight: 600; color: rgba(255,255,255,.6); letter-spacing: 2px">EXAMPLE CHAT</div>
{b(False, "Hi! I run a clinic. Can Dynamo AI answer patients in Hindi?")}
{b(True, "Yes. Hindi, English and regional languages. Want to try it free for 10 minutes?")}
{b(False, "Yes please 🙌")}</div>'''
    num = f'''<div style="position: relative; margin-top: 40px; display: flex; align-items: center; gap: 24px">{tile("chat", "#12B5AE", 84, 42, 24)}
<div><div style="font-size: 26px; font-weight: 600; color: rgba(255,255,255,.75)">WhatsApp us</div><div style="font-size: 60px; font-weight: 700; letter-spacing: -1px">+91 95096 84181</div></div></div>'''
    body = head("Got a question?|Ask us on WhatsApp.", T, size=84, mt=0) + chat + num
    return frame(T, body, cta(T))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in [("hours", hours), ("wa", whatsapp)]:
            await pg.set_content(page(fn())); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/batch1/{name}.jpg", type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        await b.close()
asyncio.run(main())
