# MG04 iceberg zoom: cut-out of HER only, good enough for a big graphic behind her shoulder.
# keep = matte AND ( within 46 px of her eroded core  OR  left of head x + 300 ), so her shoulder and hair stay whole
# but people / chairs to her right fall away. Then tighten the halo, feather, light temporal blend.
import numpy as np, cv2
from PIL import Image
prev=None;R={};HX=[];CORE={};CR=[]
for i in range(1,193):
    m=np.array(Image.open('matte/f_%03d.png'%i).convert('L').resize((1920,1080),Image.BICUBIC)).astype(np.float32)/255
    b=(m>.5).astype(np.uint8)
    er=cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
    n,lab,st,cen=cv2.connectedComponentsWithStats(er)
    best,bi=-1e18,0
    for k in range(1,n):
        sc=(lab[:,700:1300]==k).sum() if prev is None else st[k,4]*1e-3-np.hypot(*(cen[k]-prev))*50
        if sc>best:best,bi=sc,k
    prev=cen[bi];core=(lab==bi).astype(np.uint8);ys,xs=np.nonzero(core);top=ys.min()
    HX.append(xs[ys<top+90].mean());R[i]=m;CORE[i]=core
    CR.append(xs[ys<700].max() if (ys<700).any() else xs.max())
HX=np.array(HX);HXs=np.array([np.median(HX[max(0,j-3):j+4]) for j in range(192)])
X=np.arange(1920)[None,:].repeat(1080,0);Y=np.arange(1080)[:,None].repeat(1920,1)
CR=np.array(CR,float);B=np.minimum(CR+52,HXs+415);BND=np.array([np.median(B[max(0,j-2):j+3]) for j in range(192)])
print('edge every 12:',[int(v) for v in BND[::12]])
M={}
for i in range(1,193):
    edge=BND[i-1]
    left=np.clip((edge-X)/30+.5,0,1)                     # her own right edge (soft)
    low=0*left
    keep=np.maximum(left,low).astype(np.float32)
    m=R[i]*keep;m=np.clip((m-.18)/(.82-.18),0,1);M[i]=m*m*(3-2*m)
for i in range(1,193):
    a=M[i]*.6+M[max(1,i-1)]*.2+M[min(192,i+1)]*.2
    a=cv2.erode(a,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(0,0),1.4)
    f=np.array(Image.open('frames/f_%03d.jpg'%i).convert('RGB'))
    Image.fromarray(np.dstack([f,(a*255).astype(np.uint8)])).save('clean2/her_%03d.png'%i)
print('ok')
