from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
F="/usr/share/fonts/truetype/google-fonts/Poppins-"
def f(w,s): return ImageFont.truetype(F+w+".ttf",s)
bg=Image.new("RGB",(W,H))
d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; c=(int(246-(246-178)*t),int(110-(110-24)*t),int(38-(38-30)*t)); d.line([(0,y),(W,y)],fill=c)
# soft light behind product
glow=Image.new("L",(W,H),0); ImageDraw.Draw(glow).ellipse((140,330,940,1130),fill=150)
glow=glow.filter(ImageFilter.GaussianBlur(120))
bg=Image.composite(Image.new("RGB",(W,H),(255,214,120)),bg,glow)
p=Image.open("/mnt/user-data/uploads/6013e240-image.png").convert("RGBA")
s=1.62; p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
sh=Image.new("RGBA",p.size,(0,0,0,0)); sh.putalpha(p.split()[3].point(lambda a:a*0.45)); sh=sh.filter(ImageFilter.GaussianBlur(22))
x=(W-p.width)//2; y=300
bg.paste(sh,(x+18,y+30),sh); bg.paste(p,(x,y),p)
d=ImageDraw.Draw(bg)
def ctr(txt,font,yy,fill):
    w=d.textlength(txt,font=font); d.text(((W-w)/2,yy),txt,font=font,fill=fill)
ctr("SUPER BOND 502",f("Bold",96),1250,(255,255,255))
ctr("Flex Grade Instant Adhesive",f("Medium",46),1372,(255,236,170))
ctr("Flex · Metal · Plastic · Glass · Wood · Rubber",f("Regular",34),1450,(255,255,255))
d.rounded_rectangle((250,1600,830,1700),radius=50,fill=(255,255,255))
ctr("@amaninternational",f("Bold",44),1620,(190,30,30))
ctr("Aman International · Jaipur",f("Medium",38),1745,(255,236,200))
bg.save("endcard.png")
