# head track for "word above her head": per frame head-top y and head centre x (1920x1080 space), Gaussian-smoothed. -> <dir>/head.js
import sys,glob,os,numpy as np
from rembg import remove,new_session
from PIL import Image
d=sys.argv[1];s=new_session('u2net_human_seg');R=[]
for f in sorted(glob.glob(d+'/frames/f_*.jpg')):
    m=np.asarray(remove(Image.open(f).convert('RGB').resize((480,270)),session=s,only_mask=True).convert('L'),float)/255>.5
    rows=np.where(m.sum(1)>2)[0]
    if len(rows)==0:R.append(R[-1] if R else [960,400]);continue
    top=rows[0];hh=max(8,int((rows[-1]-top)*.18));ys,xs=np.nonzero(m[top:top+hh]);R.append([xs.mean()*4,top*4])
A=np.array(R,float);k=np.exp(-np.arange(-6,7)**2/(2*3.0**2));k/=k.sum()
P=np.pad(A,((6,6),(0,0)),mode='edge');S=np.stack([np.convolve(P[:,i],k,'valid') for i in range(2)],1)
open(d+'/head.js','w').write('window.HEAD='+str([[round(float(a),1),round(float(b),1)] for a,b in S])+';');print(len(S),S[0],S[-1])
