import numpy as np, cv2, subprocess
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS,D=1080,1920,30,5.0
bg0=cv2.cvtColor(np.array(Image.open('jeepB.png').convert('RGB').resize((W,H),Image.LANCZOS)),cv2.COLOR_RGB2BGR).astype(np.float32)
AX=np.array([581.,1219.])                      # axle tip in output coords
bot=np.array(Image.open('bottle_open.png').convert('RGBA')).astype(np.float32)
# warm grade to match golden light
bot[:,:,0]*=1.05; bot[:,:,1]*=0.99; bot[:,:,2]*=0.90; bot[:,:,:3]=np.clip(bot[:,:,:3]*0.96+6,0,255)
botc=cv2.cvtColor(bot.astype(np.uint8),cv2.COLOR_RGBA2BGRA).astype(np.float32)
TIP=np.array([bot.shape[1]/2.0,0.0])
S=0.80
def ease_out(x): x=np.clip(x,0,1); return 1-(1-x)**3
def ease_in(x): x=np.clip(x,0,1); return x**3
def drop_sprite(r):
    k=4; R=int(r*k)+4; im=Image.new('RGBA',(2*R,2*R),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse((4,4,2*R-4,2*R-4),fill=(240,244,248,150),outline=(90,80,70,190),width=int(1.5*k))
    d.ellipse((R-int(r*k*0.55),R-int(r*k*0.6),R-int(r*k*0.1),R-int(r*k*0.15)),fill=(255,255,255,230))
    im=im.resize((max(2,2*R//k),max(2,2*R//k)),Image.LANCZOS)
    a=np.array(im).astype(np.float32); return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGBA2BGRA).astype(np.float32)
def over(fr,sp,cx,cy):
    h,w=sp.shape[:2]; x0,y0=int(cx-w/2),int(cy-h/2); x1,y1=x0+w,y0+h
    if x1<=0 or y1<=0 or x0>=W or y0>=H: return
    sx0,sy0=max(0,-x0),max(0,-y0); x0c,y0c=max(0,x0),max(0,y0); x1c,y1c=min(W,x1),min(H,y1)
    p=sp[sy0:sy0+(y1c-y0c), sx0:sx0+(x1c-x0c)]; a=p[:,:,3:4]/255
    fr[y0c:y1c,x0c:x1c]=fr[y0c:y1c,x0c:x1c]*(1-a)+p[:,:,:3]*a
cap=cv2.imread('cap.png',cv2.IMREAD_UNCHANGED)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','insertB.mp4'],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W]; vig=(1-0.28*(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.75))**2)).clip(0.6,1)[:,:,None].astype(np.float32)
for n in range(int(D*FPS)):
    t=n/FPS; z=1.0+0.10*(t/D)
    M=np.float32([[z,0,AX[0]*(1-z)],[0,z,AX[1]*(1-z)]])
    fr=cv2.warpAffine(bg0,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    ax=AX  # axle stays put (zoom anchored there)
    target=ax+np.array([12,-48])
    if t<0.9: k=ease_out(t/0.9); tip=target+np.array([520,-760])*(1-k); ang=170-12*k
    elif t<3.7: tip=target+np.array([0,2.5*np.sin(t*5)]); ang=158
    else: k=ease_in((t-3.7)/0.7); tip=target+np.array([560,-800])*k; ang=158+10*k
    R=cv2.getRotationMatrix2D((float(TIP[0]),float(TIP[1])),ang,S); R[:,2]+=tip-TIP
    bw=cv2.warpAffine(botc,R,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    a=bw[:,:,3:4]/255
    sh=cv2.GaussianBlur(cv2.warpAffine(a[:,:,0],np.float32([[1,0,70],[0,1,85]]),(W,H)),(0,0),18)[:,:,None]
    fr*=1-0.32*sh
    # glue blob on axle (grows with drops)
    blob=0
    if t>1.95: blob=13
    if t>3.15: blob=17
    if blob: over(fr,drop_sprite(blob),ax[0]+2,ax[1]+4)
    fr=fr*(1-a)+bw[:,:,:3]*a
    # forming / falling drops
    for g0,g1,f1 in ((1.15,1.7,1.95),(2.35,2.9,3.15)):
        if g0<=t<g1: r=3+9*(t-g0)/(g1-g0); over(fr,drop_sprite(r),tip[0]-3,tip[1]+r*0.8)
        elif g1<=t<f1:
            k=((t-g1)/(f1-g1))**2; p=np.array([tip[0]-3,tip[1]+9])*(1-k)+np.array([ax[0]+2,ax[1]+2])*k; over(fr,drop_sprite(11),p[0],p[1])
    fr*=vig
    if cap is not None: pass
    ff.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
