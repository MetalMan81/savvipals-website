from PIL import Image
import os
P='/mnt/project-files/'; O=P+'website/assets/'
for d in ['img','img/screens','img/colors','video','fonts']: os.makedirs(O+d,exist_ok=True)
def save(im,path,w=None,q=82,box=None):
    im=im.convert('RGB') if not path.endswith('.png') else im
    if box: W,H=im.size; im=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    if w and im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    if path.endswith('.png'): im.save(O+path,optimize=True)
    else: im.save(O+path,quality=q,method=6)
L=P+'branding/savvi-pals-logo/png/'
save(Image.open(L+'savvi-pals-logo-2000w.png'),'img/logo.png',600)
save(Image.open(L+'savvi-pals-logo-white-2000w.png'),'img/logo-white.png',600)
ic=Image.open(L+'savvi-pals-icon-on-white-1024.png')
ic.resize((64,64),Image.LANCZOS).save(O+'img/favicon.png'); ic.resize((180,180),Image.LANCZOS).save(O+'img/apple-touch-icon.png')
F=P+'photos/set3/final/'
save(Image.open(F+'IMG_7406-happy.jpg'),'img/hero-juno.webp',1300,box=(0.14,0.06,0.94,1.0))
for n,src in [('day','IMG_7414-happy'),('night','IMG_7414-night')]:
    save(Image.open(F+src+'.jpg'),f'img/{n}-tilly.webp',1400,box=(0.0,0.1,1.0,0.85))
save(Image.open(F+'IMG_7406-prop.jpg'),'img/
for r in ['juno','scout','tilly','perch']:
    save(Image.open(P+f'photos/etsy-upload/{r}/{r}-01-desk-happy-face.jpg'),f'img/{r}.webp',1000)
    for c in ['red','yellow','white','green','black','orange']:
        save(Image.open(P+f'photos/colors/set3/{r}-{c}.jpg'),f'img/colors/{r}-{c}.webp',800,q=78,box=(0.15,0.05,0.85,0.95))
S=P+'photos/_tools/fw-screens/scenes/'
for s in ['day','nice','rain','snow','cold','hot','storm_6400','night','forecast','big']:
    im=Image.open(S+s+'.ppm'); im=im.resize((960,516),Image.LANCZOS); im.save(O+f'img/screens/{s.split("_")[0]}.webp',quality=90,method=6)
# social preview
im=Image.open(P+'photos/etsy-upload/desk-mains.jpg'); save(im,'img/og.jpg',1200)
