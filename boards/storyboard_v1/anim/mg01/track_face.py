# Tracks her face from frame 85 (0:23.5) to 220 by template matching; writes anim/mg01/track.json {frame:[cx,cy,w]}.
import cv2, json, numpy as np, sys
D='C:/VOLTAI/boards/storyboard_v1/anim/mg01/'
g=lambda i: cv2.cvtColor(cv2.imread(D+'frames/f_%03d.jpg'%i),cv2.COLOR_BGR2GRAY)
x,y,w,h=1030,450,140,200                     # face box at f85, read off the gridded frame
tpl=g(85)[y:y+h,x:x+w].astype(np.float32); out={85:[x+w/2,y+h/2]}; R=140
for i in range(86,221):
    im=g(i).astype(np.float32); x0,y0=max(0,x-R),max(0,y-R); x1,y1=min(1920,x+w+R),min(1080,y+h+R)
    res=cv2.matchTemplate(im[y0:y1,x0:x1],tpl,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(res)
    x,y=x0+ml[0],y0+ml[1]; out[i]=[x+w/2,y+h/2,round(mv,3)]
    tpl=0.85*tpl+0.15*im[y:y+h,x:x+w]
json.dump(out,open(D+'track.json','w'))
print(' '.join('%d:%d,%d(%.2f)'%(k,v[0],v[1],v[2] if len(v)>2 else 1) for k,v in out.items() if k%6==1))
