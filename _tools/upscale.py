import sys,torch,numpy as np
from PIL import Image
from spandrel import ModelLoader
m=ModelLoader().load_from_file(sys.argv[1]).eval()
src,dst=sys.argv[2],sys.argv[3]
im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255
# pad edges to avoid border artifacts
p=8; x=np.pad(im,((p,p),(p,p),(0,0)),mode='edge')
t=torch.from_numpy(x).permute(2,0,1)[None]
with torch.no_grad(): y=m(t)[0].clamp(0,1).permute(1,2,0).numpy()
s=m.scale; y=y[p*s:-p*s,p*s:-p*s]
Image.fromarray((y*255+.5).astype(np.uint8)).save(dst)
