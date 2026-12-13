import sys; sys.path.insert(0,'/root/site-tools')
import numpy as np, cv2
from PIL import Image
from ground import cutout, ground
C=['red','yellow','white','green','black','orange']
SRC='/mnt/project-files/photos/colors/set3/'; OUT=sys.argv[1]; robots=sys.argv[2:]
def fill_holes(m):
    h,w=m.shape; ff=m.copy(); msk=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,msk,(0,0),255)
    return m|cv2.bitwise_not(ff)
for r in robots:
    ims={c:Image.open(f'{SRC}{r}-{c}.jpg').convert('RGB') for c in C}
    U=None
    for c in C:
        a=np.asarray(cutout(f'{SRC}{r}-{c}.jpg').split()[-1])
        U=a if U is None else np.maximum(U,a)
    g=cv2.cvtColor(np.asarray(ims['black']),cv2.COLOR_RGB2GRAY)
    dark=((g<110)*255).astype(np.uint8)
    M=np.maximum((U>128).astype(np.uint8)*255,dark)
    M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(M); i=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); M=((lab==i)*255).astype(np.uint8)
    M=fill_holes(M)
    # soft edge: use isnet alpha where available at the boundary
    edge=cv2.GaussianBlur(M,(5,5),0)
    Image.fromarray(M).resize((400,300)).save(f'/tmp/cut/M-{r}.png')
    for c in C:
        rgba=ims[c].copy(); rgba.putalpha(Image.fromarray(edge))
        ground(rgba, f'{OUT}/{r}-{c}.webp')
    print(r,'done',flush=True)
