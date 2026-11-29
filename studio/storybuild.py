import re, sys, os
D = sys.argv[1]; os.chdir(D)
MARK = open("/home/claude/carousel/mark_teal.svg").read(); WORD = open("/home/claude/carousel/word.svg").read()
PH = '<svg width="54" height="54" viewBox="0 0 24 24"><path d="M5 4 H8.5 L10.5 9 L8.2 10.4 A11 11 0 0 0 13.6 15.8 L15 13.5 L20 15.5 V19 A2 2 0 0 1 18 21 A15 15 0 0 1 3 6 A2 2 0 0 1 5 4 Z" fill="#fff"/></svg>'
PH_DARK = PH.replace('fill="#fff"', 'fill="#04263F"')
sh = ",".join(f"{x}px {y}px 0 #000" for x, y in [(6,0),(-6,0),(0,6),(0,-6),(4,4),(-4,4),(4,-4),(-4,-4),(6,3),(-6,3),(6,-3),(-6,-3),(3,6),(-3,6),(3,-6),(-3,-6)])
mark = re.sub(r'width="[\d.]+" height="[\d.]+"', 'width="230" height="212"', MARK, count=1)
markG = re.sub(r'width="[\d.]+" height="[\d.]+"', 'width="200" height="185"', MARK, count=1).replace('id="lgh"', 'id="lgh2"').replace('url(#lgh)', 'url(#lgh2)')
word = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{round(64*9625.19/1390.23)}" height="64"', WORD, count=1).replace('fill="currentColor"', 'fill="#E8F4FA"')
s = open("reel.html").read()
for k, v in {"__PH_DARK__": PH_DARK, "__PH__": PH, "__SH__": sh, "__MARK_G__": markG, "__MARK__": mark, "__WORD__": word, "__TL__": open("timeline.json").read()}.items():
    s = s.replace(k, v)
open("reel_built.html", "w").write(s); print("built", "__" in s.split("<script>")[0])
