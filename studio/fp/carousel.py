import asyncio, sys, os
sys.path.insert(0, "/home/claude/fp")
from fp import mark, word, GRAD, GRADH, NAVYBG, NAVY, SLATE
OUTD = "/home/claude/fp/car"; os.makedirs(OUTD, exist_ok=True)
LINES = [
 ("“Abhi busy hoon, baad mein call karo.”", "“I'm busy, call later.”", "“Ek minute mein call back karti hoon. Yahi number hai?”", "“I'll call you back in a minute. Is this your number?”"),
 ("“Owner nahi hain.”", "“The owner isn't here.”", "“Main details le leti hoon. Aaj hi call back aayega.”", "“Let me take your details. You'll get a call back today.”"),
 ("“Price WhatsApp pe dekh lo.”", "“Check the price on WhatsApp.”", "“Price ye hai. Photos bhi WhatsApp kar deti hoon.”", "“Here's the price. I'll WhatsApp the photos too.”"),
 ("“Pata nahi.”", "“I don't know.”", "“Main pata karke 10 minute mein batati hoon.”", "“I'll find out and tell you in 10 minutes.”"),
 ("“Hold karo.” (4 minutes later…)", "“Hold.” (4 minutes later…)", "“Kya main aapko 1 minute hold kar sakti hoon?”", "“May I put you on hold for one minute?”"),
 ("“Aaj band hai, kal aana.”", "“We're closed today, come tomorrow.”", "“Kal 11 baje ka slot book kar doon?”", "“Shall I book you a slot at 11 tomorrow?”"),
 ("Ring… ring… ring… (no answer)", "The worst line of all: no line.", "“Namaste! Bataiye, kaise madad karoon?”", "Answered on the first ring."),
]
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden}body{font-family:Poppins,sans-serif;color:#fff;position:relative}.abs{position:absolute}"""
def head(gid, n):
    return (f'<div class="abs" style="left:70px;right:70px;top:60px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{mark(46, gid, "#FFFFFF")}'
            f'<span style="display:flex;align-items:center;gap:10px">{word(22, "#FFFFFF")}<span style="font-size:26px;font-weight:600">AI</span></span></div><span style="font-size:26px;font-weight:600;color:rgba(255,255,255,.75)">{n}</span></div>')
def slide(i):
    if i == 0:
        body = (f'<div class="abs" style="inset:0;background:{NAVYBG}"></div>{head("c0", "1/9 · Save this")}'
                f'<div class="abs" style="left:70px;right:70px;top:300px"><div style="font-size:160px;font-weight:900;line-height:.9;background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">7</div>'
                f'<div style="font-size:96px;font-weight:800;letter-spacing:-3px;line-height:1.02;margin-top:10px">lines that lose you a customer on the phone</div>'
                f'<div style="font-size:38px;color:#9FB6CC;margin-top:40px">…and what to say instead. Share it with whoever answers your phone.</div></div>'
                f'<div class="abs" style="left:70px;bottom:70px;font-size:32px;font-weight:700;color:#12D8D0">Swipe →</div>')
    elif i == 8:
        body = (f'<div class="abs" style="inset:0;background:{GRAD}"></div>{head("c8", "9/9")}'
                f'<div class="abs" style="left:70px;right:70px;top:240px;color:#04263F"><div style="font-size:84px;font-weight:900;letter-spacing:-3px;line-height:1.04">Dynamo AI says the right line on every call.</div>'
                f'<div style="font-size:40px;font-weight:600;margin-top:36px;line-height:1.4">Answers on the first ring, 24×7.<br>Hindi, English and regional languages.<br>₹4 per minute of call time.</div>'
                f'<div style="margin-top:56px;display:inline-block;padding:28px 46px;border-radius:999px;background:#0B1B2E;color:#fff;font-size:44px;font-weight:800">Try 10 minutes free</div>'
                f'<div style="font-size:44px;font-weight:800;margin-top:24px">dynamoasi.com/app</div>'
                f'<div style="font-size:32px;font-weight:600;margin-top:40px">Save this for your team · Follow @dynamo.asi</div></div>')
    else:
        b, be, g, ge = LINES[i - 1]
        body = (f'<div class="abs" style="inset:0;background:{NAVYBG}"></div>{head(f"c{i}", f"{i+1}/9")}'
                f'<div class="abs" style="left:70px;top:170px;font-size:140px;font-weight:900;color:rgba(18,216,208,.25);line-height:1">0{i}</div>'
                f'<div class="abs" style="left:70px;right:70px;top:330px;padding:40px 44px;border-radius:40px;background:#1B2B3E;border:3px solid rgba(255,255,255,.12)">'
                f'<div style="font-size:30px;font-weight:800;color:#9FB6CC;letter-spacing:2px">✕  LOSES THE CUSTOMER</div>'
                f'<div style="font-size:54px;font-weight:800;margin-top:14px;line-height:1.15;color:#C9D6E2">{b}</div><div style="font-size:30px;color:#8CA2B8;margin-top:10px">{be}</div></div>'
                f'<div class="abs" style="left:70px;right:70px;top:790px;padding:40px 44px;border-radius:40px;background:{GRAD};color:#04263F">'
                f'<div style="font-size:30px;font-weight:800;letter-spacing:2px">✓  SAY THIS INSTEAD</div>'
                f'<div style="font-size:54px;font-weight:800;margin-top:14px;line-height:1.15">{g}</div><div style="font-size:30px;color:#063A5C;margin-top:10px;font-weight:600">{ge}</div></div>')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i in range(9):
            await pg.set_content(slide(i)); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f"{OUTD}/Carousel-7-Lines-{i+1}.jpg", type="jpeg", quality=92)
        await b.close()
asyncio.run(main())
