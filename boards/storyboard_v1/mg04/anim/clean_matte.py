# MG04 floating A: cut-out of HER only.
# 1 seed = her blob after a hard erosion (the one nearest her blob in the previous frame)
# 2 her head x = mean x of the seed's top rows, smoothed over time
# 3 keep the matte only left of head x + her half-width (soft ramp), so people and chairs to her right stay behind the graphic
# 4 tighten the soft halo, 1 px erode, feather 1.4 px, light temporal blend
import numpy as np, cv2
from PIL import Image
S='C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/'
prev=None;R={};HX=[];HY=[]
for i in range(1,193):
    m=np.array(Image.open('matte/f_%03d.png'%i).convert('L').resize((1920,1080),Image.BICUBIC)).astype(np.float32)/255
    b=(m>.5).astype(np.uint8)
    er=cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
    n,lab,st,cen=cv2.connectedComponentsWithStats(er)
    best,bi=-1e18,0
    for k in range(1,n):
        sc=(lab[:,700:1300]==k).sum() if prev is None else st[k,4]*1e-3-np.hypot(*(cen[k]-prev))*50
        if sc>best:best,bi=sc,k
    prev=cen[bi];ys,xs=np.nonzero(lab==bi);top=ys.min()
    sel=ys<top+90;HX.append(xs[sel].mean());HY.append(top);R[i]=m
HX=np.array(HX);HXs=np.array([np.median(HX[max(0,j-3):j+4]) for j in range(192)])
np.save(S+'headx.npy',HXs);print('head x every 12:',[int(v) for v in HXs[::12]])
HALF=380;X=np.arange(1920)[None,:]
M={}
for i in range(1,193):
    edge=HXs[i-1]+HALF;ramp=np.clip((edge-X)/36+.5,0,1).astype(np.float32)
    m=R[i]*ramp;m=np.clip((m-.18)/(.82-.18),0,1);M[i]=m*m*(3-2*m)
for i in range(1,193):
    a=M[i]*.6+M[max(1,i-1)]*.2+M[min(192,i+1)]*.2
    a=cv2.erode(a,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(0,0),1.4)
    f=np.array(Image.open('frames/f_%03d.jpg'%i).convert('RGB'))
    Image.fromarray(np.dstack([f,(a*255).astype(np.uint8)])).save('clean/her_%03d.png'%i)
