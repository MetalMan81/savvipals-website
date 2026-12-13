# Box clock colors from the white-background front photo (IMG_7479, real red).
import sys, json, numpy as np, cv2
sys.path.insert(0,'/root/site-tools')
from PIL import Image
from ground import cutout, ground
T=json.load(open('/mnt/project-files/photos/colors/_tools/targets.json'))
SRC='/tmp/cut/b79.png'; OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/cut/out'
src=Image.open(SRC).convert('RGB')
obj=(np.asarray(cutout(SRC).split()[-1])>127).astype(np.uint8)
# drop the power cord: opening with a big kernel removes thin parts, keep largest blob
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(121,121))
op=cv2.morphologyEx(obj,cv2.MORPH_OPEN,k)
n,lab,st,_=cv2.connectedComponentsWithStats(op); i=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
body=(lab==i).astype(np.uint8)
body=cv2.dilate(body,np.ones((7,7),np.uint8))&obj
n,lab,st,_=cv2.connectedComponentsWithStats(body); i=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); body=(lab==i).astype(np.uint8)
body=cv2.morphologyEx(body,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
f=np.asarray(src).astype(np.float32)/255
hsv=cv2.cvtColor(f,cv2.COLOR_RGB2HSV); H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
dark=((V<0.25)&(body>0)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(dark); i=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); ys,xs=np.where(lab==i)
hull=cv2.convexHull(np.stack([xs,ys],1).astype(np.int32)); scr=np.zeros(dark.shape,np.uint8); cv2.fillConvexPoly(scr,hull,1)
scr=cv2.erode(scr,np.ones((5,5),np.uint8))
red=(((H<25)|(H>330))&(S>0.12)).astype(np.float32)
case=np.clip(body*(1-scr)*cv2.GaussianBlur(red,(7,7),0)*1.0,0,1)
case=cv2.GaussianBlur(case,(5,5),0)
labf=cv2.cvtColor(f,cv2.COLOR_RGB2LAB); L=labf[...,0]
# red reflection on the glass edge just inside the screen: neutralize for other colors
ring=(scr-cv2.erode(scr,np.ones((61,61),np.uint8))).astype(np.float32)
ring=cv2.GaussianBlur(ring,(15,15),0)*cv2.GaussianBlur((((H<25)|(H>330))&(S>0.08)).astype(np.float32),(5,5),0)
neutral=labf.copy(); neutral[...,1]*=0.0; neutral[...,2]*=0.0
fneu=cv2.cvtColor(neutral,cv2.COLOR_LAB2RGB)
m=case>0.9; mL=L[m].mean(); print('src mean L',mL, 'std',L[m].std())
alpha=Image.fromarray(cv2.GaussianBlur(body.astype(np.float32),(5,5),0).__mul__(255).astype(np.uint8))
G={'black':0.55,'white':0.9,'yellow':0.9}
for c,t in T.items():
    if c=='red': out=f
    elif False: pass
    else:
        g=G.get(c,0.95); off={'black':8,'white':22,'yellow':7}.get(c,6)
        o=labf.copy(); o[...,0]=np.clip(t['L']+off+(L-mL)*g,0,100); o[...,1]=t['a']; o[...,2]=t['b']
        rgb=cv2.cvtColor(o,cv2.COLOR_LAB2RGB); base=f*(1-ring[...,None])+fneu*ring[...,None]; out=base*(1-case[...,None])+rgb*case[...,None]
    im=Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)); im.putalpha(alpha)
    ground(im, f'{OUT}/box-{c}.webp', fill=0.82, silhouette=True)
Image.fromarray((case*255).astype(np.uint8)).resize((756,1008)).save('/tmp/cut/case3.png')
