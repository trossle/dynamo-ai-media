import sys, asyncio, html as H
sys.path.insert(0, "/home/claude/batch")
from build import THEMES, frame, head, sub, cta, page, tile, ico, t_list, NAVY, SLATE, WHITE, GRADH

def questions():
    T = THEMES["light"]
    p = dict(h="5 questions to ask|before you pick an AI calling agent.", mark="num",
             items=["Does it answer 24×7, on the first ring?",
                    "Does it speak Hindi, English and regional languages?",
                    "Can it hand the call to a person mid-call?",
                    "Do you get a recording and a short summary?",
                    "Who sets it up and tests it for you?"],
             note="Dynamo AI: yes to the first four. And our team does the setup and testing.")
    body = head(p["h"], T, size=76, mt=0)
    rows = ""
    for i, it in enumerate(p["items"], 1):
        badge = f'<span style="width: 52px; height: 52px; border-radius: 50%; background: {GRADH}; color: {WHITE}; display: flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 700; flex-shrink: 0">{i}</span>'
        rows += f'<div style="display: flex; align-items: center; gap: 24px; padding: 20px 0; {"border-top: 2px solid #E3EBF2" if i>1 else ""}">{badge}<span style="font-size: 33px; line-height: 1.3; font-weight: 600; color: {NAVY}">{H.escape(it)}</span></div>'
    body += f'<div style="position: relative; margin-top: 48px; background: {T["card"]}; border-radius: 36px; padding: 14px 44px; box-shadow: 0 30px 60px -30px rgba(6,30,70,0.45)">{rows}</div>'
    body += sub(p["note"], T, size=31, mt=32)
    return frame(T, body, cta(T))

def before_after():
    T = THEMES["navy"]
    rows = [("After 7 PM", "Rings out", "Answered on the first ring"),
            ("New lead", "Waits till someone is free", "Called back within a minute"),
            ("After the call", "Nothing written down", "Recording + 2-line summary"),
            ("Follow-up", "Someone has to remember", "WhatsApp sent to the caller"),
            ("Your sheet", "Typed in by hand", "Updated for you")]
    R = ""
    for k, a, b in rows:
        R += f'''<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; align-items: stretch">
<div style="border-radius: 24px; padding: 14px 22px; background: rgba(255,255,255,0.08)"><div style="font-size: 20px; font-weight: 600; color: rgba(255,255,255,0.6); letter-spacing: 1px">{H.escape(k.upper())}</div>
<div style="display: flex; align-items: center; gap: 12px; margin-top: 6px">{ico("cross", "#8FA3B8", 24)}<span style="font-size: 27px; font-weight: 600; color: rgba(255,255,255,0.78)">{H.escape(a)}</span></div></div>
<div style="border-radius: 24px; padding: 14px 22px; background: #fff"><div style="font-size: 20px; font-weight: 600; color: {SLATE}; letter-spacing: 1px">{H.escape(k.upper())}</div>
<div style="display: flex; align-items: center; gap: 12px; margin-top: 6px">{ico("check", "#0E8F8A", 26)}<span style="font-size: 27px; font-weight: 700; color: {NAVY}">{H.escape(b)}</span></div></div></div>'''
    hdr = f'''<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 36px; margin-bottom: 4px">
<span style="font-size: 26px; font-weight: 700; color: rgba(255,255,255,0.7); padding-left: 8px">Before</span>
<span style="font-size: 26px; font-weight: 700; color: #7FF3EE; padding-left: 8px">With Dynamo AI</span></div>'''
    body = head("Your phone line,|before and after Dynamo AI.", T, size=62, mt=0) + hdr + f'<div style="position: relative; display: flex; flex-direction: column; gap: 12px">{R}</div>'
    return frame(T, body, cta(T))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in [("q5", questions), ("ba", before_after)]:
            await pg.set_content(page(fn())); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"/home/claude/batch1/{name}.jpg", type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        await b.close()
asyncio.run(main())
