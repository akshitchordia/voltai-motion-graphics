# BiRefNet-portrait cut-outs with edge clean-up: choke 1 px, feather, colour decontamination (edge colour pulled from the interior).
import sys,os,numpy as np
from PIL import Image,ImageFilter
from rembg import remove,new_session
s=new_session('birefnet-portrait');d=sys.argv[1]
for t in sys.argv[2:]:
    o=f'{d}/cut/c_{t}.png'
    if os.path.exists(o):continue
    im=Image.open(f'{d}/frames/f_{t}.jpg').convert('RGB')
    m=remove(im,session=s,only_mask=True).convert('L')
    m.save(f'{d}/matte/m_{t}.png')
    a=m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
    A=np.asarray(a,float)/255;F=np.asarray(im,float)
    core=(A>.97).astype(float)[...,None]
    num=np.asarray(Image.fromarray((F*core).astype('uint8')).filter(ImageFilter.GaussianBlur(8)),float)
    den=np.asarray(Image.fromarray((core[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(8)),float)[...,None]/255
    est=np.where(den>.02,num/np.maximum(den,1e-3),F)
    w=np.clip((A[...,None]-.15)/.8,0,1)  # edges take more of the interior colour
    rgb=F*w+est*(1-w)
    Image.fromarray(np.dstack([rgb,A*255]).clip(0,255).astype('uint8'),'RGBA').save(o);print(t,flush=True)
