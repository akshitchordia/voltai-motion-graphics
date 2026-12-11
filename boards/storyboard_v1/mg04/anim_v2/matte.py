import sys,os,glob,time
from rembg import new_session, remove
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
s=new_session('u2net_human_seg')
fs=sorted(glob.glob(os.path.join(src,'f_*.jpg')));t=time.time()
for f in fs:
    im=Image.open(f).convert('RGB').resize((960,540),Image.LANCZOS)
    m=remove(im,session=s,only_mask=True,post_process_mask=False)
    m.resize((1920,1080),Image.BICUBIC).save(os.path.join(dst,os.path.basename(f).replace('.jpg','.png')))
print(len(fs),'frames',round(time.time()-t,1),'s')
