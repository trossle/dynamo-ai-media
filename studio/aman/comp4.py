import cv2, numpy as np, sys
from PIL import Image
src=np.array(Image.open('/mnt/user-data/uploads/6013e240-image.png').convert('RGBA'))[:, 238:448]
hsv=cv2.cvtColor(src[:,:,:3],cv2.COLOR_RGB2HSV)
ym=cv2.inRange(hsv,(18,110,140),(35,255,255)); ym[src[:,:,3]<200]=0; ym[:270]=0; ym[:, :12]=0
ym[530:]=0; ym=cv2.morphologyEx(ym,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(ym); keep=[i for i in range(1,n) if st[i,4]>400]
m=np.isin(lab,keep); ys,xs=np.where(m); rl=(xs.min(),xs.max(),ys.min(),ys.max())
al=src[:,:,3]; rows=np.where(al.max(1)>128)[0]; bot=rows.max()
print("real label",rl,"bottom",bot)
def run(inp,out,label,dur,pm=0.6,R=60,occ=False):
    lx0,lx1,ly0,ly1=label   # AI label box in frame 0
    s=(lx1-lx0)/(rl[1]-rl[0]+1)
    bw=cv2.resize(src,(int(src.shape[1]*s),int(src.shape[0]*s)),interpolation=cv2.INTER_AREA).astype(np.float32)
    # match daylight: slightly lift shadows, warm, soften
    rgb=bw[:,:,:3]; rgb=rgb*0.92+18; rgb[:,:,0]*=1.03; rgb[:,:,2]*=0.97; bw[:,:,:3]=np.clip(rgb,0,255)
    bw=cv2.GaussianBlur(bw,(0,0),0.6)
    cx_real=(rl[0]+rl[1])/2*s; cy_real=(rl[2]+rl[3])/2*s
    cap=cv2.VideoCapture(inp); fps=cap.get(5); W=int(cap.get(3)); H=int(cap.get(4))
    vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),fps,(W,H))
    ok,f0=cap.read(); g0=cv2.cvtColor(f0,cv2.COLOR_BGR2GRAY)
    pad=int((lx1-lx0)*pm); tx0,ty0=lx0-pad//2,ly0-pad; tpl=g0[ty0:ly1+pad,tx0:lx1+pad//2]
    lcx,lcy=(lx0+lx1)/2,(ly0+ly1)/2
    f=f0; n=0; dx=dy=0.0
    while ok and n<int(dur*fps):
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
        sx0,sy0=max(0,tx0-R),max(0,ty0-R)
        area=g[sy0:ty0+tpl.shape[0]+R, sx0:tx0+tpl.shape[1]+R]
        res=cv2.matchTemplate(area,tpl,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(res)
        if mv>0.5: ndx,ndy=ml[0]+sx0-tx0, ml[1]+sy0-ty0; dx=dx*0.5+ndx*0.5; dy=dy*0.5+ndy*0.5
        ox=int(round(lcx+dx-cx_real)); oy=int(round(lcy+dy-cy_real))
        lw=lx1-lx0; bx0=int(lx0+dx-lw*0.5); bx1=int(lx1+dx+lw*0.9); by0=int(ly0+dy-lw*2.2); by1=int(ly1+dy+lw*0.4)
        bx0,by0=max(0,bx0),max(0,by0); roi=f[by0:by1,bx0:bx1]
        hs=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV)
        rm=cv2.inRange(hs,(0,120,90),(9,255,255))|cv2.inRange(hs,(170,120,90),(180,255,255))
        rm[int((ly0+dy-by0)):,:]=0
        rm=cv2.dilate(rm,np.ones((5,5),np.uint8),2)
        f=f.copy(); f[by0:by1,bx0:bx1]=cv2.inpaint(roi,rm,5,cv2.INPAINT_TELEA)
        fr=f.astype(np.float32)
        # contact shadow
        sh=np.zeros((H,W),np.float32); bx=int(ox+bw.shape[1]*0.42); by=int(oy+bot*s)
        cv2.ellipse(sh,(bx,by),(int(bw.shape[1]*0.42),max(3,int(bw.shape[1]*0.07))),0,0,360,1,-1); sh=cv2.GaussianBlur(sh,(0,0),max(2,bw.shape[1]*0.05))
        fr*= (1-0.35*sh)[:,:,None]
        h,w=bw.shape[:2]; y0,x0=max(0,oy),max(0,ox); y1,x1=min(H,oy+h),min(W,ox+w)
        p=bw[y0-oy:y1-oy, x0-ox:x1-ox]; a=p[:,:,3:4]/255
        if occ:
            M=np.float32([[1,0,dx],[0,1,dy]]); ref=cv2.warpAffine(f0,M,(W,H))
            d=np.abs(f[y0:y1,x0:x1].astype(np.int16)-ref[y0:y1,x0:x1].astype(np.int16)).max(2).astype(np.float32)
            om=cv2.GaussianBlur((d>40).astype(np.float32),(0,0),3); om=cv2.dilate(om,np.ones((9,9),np.uint8))
            a=a*(1-np.clip(om*1.5,0,1))[:,:,None]
        fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+p[:,:,[2,1,0]]*a
        vw.write(np.clip(fr,0,255).astype(np.uint8)); n+=1; ok,f=cap.read()
    vw.release(); print(out,n,"frames, last match",round(mv,2))
pass
run('vase4.mp4','c4.mp4',(434,476,1092,1142),5.0,pm=3.0,R=160,occ=True)
