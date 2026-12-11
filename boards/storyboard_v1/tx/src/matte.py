import sys,glob,os
from rembg import remove,new_session
from PIL import Image
s=new_session('u2net_human_seg')
for t in sys.argv[2:]:
    im=Image.open(f'{sys.argv[1]}/frames/f_{t}.jpg').convert('RGB')
    m=remove(im,session=s,only_mask=True)
    m.save(f'{sys.argv[1]}/matte/m_{t}.png')
    print(t)
