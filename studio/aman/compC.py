import cv2, numpy as np
from PIL import Image
b=np.array(Image.open('bottle_clean.png').convert('RGBA')).astype(np.float32)
Hb=330; s=Hb/b.shape[0]; b=cv2.resize(b,(int(b.shape[1]*s),Hb),interpolation=cv2.INTER_AREA)
b[:,:,0]*=1.05; b[:,:,2]*=0.88; b[:,:,:3]=np.clip(b[:,:,:3]*0.93+4,0,255)
bb=cv2.cvtColor(b.astype(np.uint8),cv2.COLOR_RGBA2BGRA).astype(np.float32)
# bottle body centre is ~40% from left of cutout (strap loop on right)
cap=cv2.VideoCapture('jeepC.mp4'); fps=cap.get(5); W,H=int(cap.get(3)),int(cap.get(4))
vw=cv2.VideoWriter('cC.mp4',cv2.VideoWriter_fourcc(*'mp4v'),fps,(W,H))
ok,f0=cap.read(); g0=cv2.cvtColor(f0,cv2.COLOR_BGR2GRAY)
orb=cv2.ORB_create(3000); m0=np.zeros_like(g0); m0[1450:,:]=255
k0,d0=orb.detectAndCompute(g0,m0); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
bb0=bb.copy()
TX,TY,TW,TH=280,1620,220,180; tpl=g0[TY:TY+TH,TX:TX+TW]
BX,BY=235,1715          # bottle bottom-centre (body) in frame 0
f=f0; dx=dy=0.0
while ok:
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    k1,d1=orb.detectAndCompute(g,m0)
    try:
        ms=sorted(bf.match(d0,d1),key=lambda m:m.distance)[:400]
        A,_=cv2.estimateAffinePartial2D(np.float32([k0[m.queryIdx].pt for m in ms]),np.float32([k1[m.trainIdx].pt for m in ms]),method=cv2.RANSAC,ransacReprojThreshold=3)
    except Exception: A=None
    if A is not None:
        sc=float(np.sqrt(A[0,0]**2+A[1,0]**2)); P=A@np.array([BX,BY,1.0])
        try: S_=0.7*S_+0.3*sc; PX=0.7*PX+0.3*P[0]; PY=0.7*PY+0.3*P[1]
        except NameError: S_,PX,PY=sc,P[0],P[1]
    dx,dy=PX-BX,PY-BY
    bb=cv2.resize(bb0,(int(bb0.shape[1]*S_),int(bb0.shape[0]*S_)),interpolation=cv2.INTER_AREA)
    fr=f.astype(np.float32); h,w=bb.shape[:2]
    ox=int(round(BX+dx-w*0.40)); oy=int(round(BY+dy-h))
    # shadows: contact + cast to the right (window light from left)
    sh=np.zeros((H,W),np.float32)
    cv2.ellipse(sh,(int(BX+dx),int(BY+dy-4)),(int(w*0.36),12),0,0,360,1,-1)
    pts=np.array([[BX+dx-w*0.3,BY+dy],[BX+dx+w*0.3,BY+dy],[BX+dx+w*1.6,BY+dy-h*0.35],[BX+dx+w*1.0,BY+dy-h*0.45]],np.int32)
    cv2.fillPoly(sh,[pts],0.55); sh=cv2.GaussianBlur(sh,(0,0),14)
    fr*=(1-0.45*sh)[:,:,None]
    y0,x0=max(0,oy),max(0,ox); y1,x1=min(H,oy+h),min(W,ox+w)
    p=bb[y0-oy:y1-oy,x0-ox:x1-ox]; a=p[:,:,3:4]/255
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+p[:,:,:3]*a
    vw.write(np.clip(fr,0,255).astype(np.uint8)); ok,f=cap.read()
vw.release(); print("ok")
