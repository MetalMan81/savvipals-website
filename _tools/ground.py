import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove, new_session
S = new_session('isnet-general-use')
def cutout(path):
    im = Image.open(path).convert('RGB')
    return remove(im, session=S, post_process_mask=True)  # RGBA
def ground(rgba, out, W=1000, H=1000, fill=0.78, silhouette=False):
    a = np.asarray(rgba.split()[-1]); ys, xs = np.where(a > 128)
    box = (xs.min(), ys.min(), xs.max()+1, ys.max()+1)
    obj = rgba.crop(box); ow, oh = obj.size
    s = fill*H/oh if oh/ow > H/W*0.9 else fill*W/ow*0.9
    s = min(s, 0.78*W/ow)
    obj = obj.resize((round(ow*s), round(oh*s)), Image.LANCZOS); ow, oh = obj.size
    x0 = (W-ow)//2; yb = int(H*0.86); y0 = yb-oh
    # background: vertical studio gradient
    t = np.linspace(0,1,H)[:,None,None]
    top = np.array([233,234,237]); bot = np.array([200,202,208])
    bg = (top*(1-t)+bot*t)*np.ones((1,W,1)); bg = Image.fromarray(bg.astype(np.uint8))
    # footprint from the object's bottom rows
    oa = np.asarray(obj.split()[-1]); rows = np.where(oa.max(1)>128)[0]; last = rows.max()
    band = oa[max(0,last-int(oh*0.03)):last+1]; fx = np.where(band.max(0)>128)[0]
    if len(fx) < 0.4*ow:
        band = oa[max(0,last-int(oh*0.25)):last+1]; fx = np.where(band.max(0)>128)[0]; fx = fx[int(len(fx)*0.06):int(len(fx)*0.94)]
    fl, fr = x0+fx.min(), x0+fx.max(); fw = fr-fl; cx = (fl+fr)/2
    sh = Image.new('L',(W,H),0); d = ImageDraw.Draw(sh)
    d.ellipse((cx-fw*0.75, yb-fw*0.10, cx+fw*0.75, yb+fw*0.12), fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(float(fw*0.08)))
    c = Image.new('L',(W,H),0); d = ImageDraw.Draw(c)
    d.ellipse((fl-fw*0.02, yb-fw*0.03, fr+fw*0.02, yb+fw*0.035), fill=150)
    c = c.filter(ImageFilter.GaussianBlur(float(fw*0.018)))
    shadow = np.maximum(np.asarray(sh),np.asarray(c))
    if silhouette:
        oy = int(y0+(oh-1-last)); full = np.zeros((H,W),np.float32)
        for xx in range(ow):
            col = np.where(oa[:,xx]>128)[0]
            if len(col)==0: continue
            yb_ = oy+col.max(); full[max(0,yb_-int(ow*0.01)):min(H,yb_+int(ow*0.03)), int(x0)+xx] = 170
        m = Image.fromarray(full.astype(np.uint8)).filter(ImageFilter.GaussianBlur(float(ow*0.012)))
        amb = Image.fromarray((full>0).astype(np.uint8)*60).filter(ImageFilter.GaussianBlur(float(ow*0.05)))
        shadow = np.maximum(np.asarray(m), np.asarray(amb))
    shadow = Image.fromarray(shadow.astype(np.uint8))
    bg = Image.composite(Image.new('RGB',(W,H),(60,62,70)), bg, shadow)
    bg.paste(obj, (int(x0), int(y0+(oh-1-last))), obj)
    bg.save(out, quality=86, method=6) if out.endswith('.webp') else bg.save(out, quality=90)
if __name__ == '__main__':
    for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
        ground(cutout(src), dst)

def mask_of(path):
    return np.asarray(cutout(path).split()[-1])
