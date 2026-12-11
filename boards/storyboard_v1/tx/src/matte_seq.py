import sys,os,glob
from rembg import remove,new_session
from PIL import Image
d=sys.argv[1];os.makedirs(d+'/matte',exist_ok=True);s=new_session('u2net_human_seg')
for f in sorted(glob.glob(d+'/frames/f_*.jpg')):
    o=d+'/matte/'+os.path.basename(f).replace('.jpg','.png')
    if os.path.exists(o):continue
    remove(Image.open(f).convert('RGB'),session=s,only_mask=True).save(o)
print('done')
