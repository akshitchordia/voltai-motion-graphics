import sys
from PIL import Image,ImageDraw,ImageFont
m=sys.argv[1];D='C:/VOLTAI/boards/storyboard_v1/mg0109'
F=ImageFont.truetype('C:/Users/chord/AppData/Local/Microsoft/Windows/Fonts/Geist-VariableFont_wght.ttf',26)
F2=ImageFont.truetype('C:/Users/chord/AppData/Local/Microsoft/Windows/Fonts/Geist-VariableFont_wght.ttf',38)
T={'01':{'A':('A  Full-width name from bits behind her','4.2 4.9 5.6 7.5 10.4'),'B':('B  Doormat callback: mat VOLTAI lifts as bits, becomes her tag','0.3 1.5 4.2 4.9 7.5'),
 'C':('C  Grid-flip band across her, name across it, tightens to a tag','4.2 4.9 5.6 7.5 10.4'),'D':('D  Split stack: name left, VOLTAI right, site grid, folds to tag','4.2 4.9 5.6 7.5 10.4')},
 '01b':{k:(v,'4.2 4.9 5.6 7.5 9.95') for k,v in {'A':'A  Lock-on: the grown box finds her face, leader runs out to the tag','B':'B  Name box: a wide box grows, bits fill it, the name resolves inside','C':'C  Box row (hook-wide): Priyanka | Mathikshara | VOLTAI boxes behind her, fold to a tag','D':'D  Big box splits: name big in one box, it subdivides back into the grid, tag cell stays'}.items()},
 '09':{k:(v,'109.0 109.9 111.5 112.4 113.3') for k,v in {'A':'A  Giant 3 from bits behind her, splits into 01 02 03','B':'B  "Formal techniques" card cracks in three on "break"','C':'C  Three tiles flip on "three / very / specific", 01 dives into MG10','D':'D  Index rail, three stops, returns for MG10-MG12'}.items()}}[m]
w,h=576,324;pad=20;top=90;lab=56
im=Image.new('RGB',(pad+5*(w+pad),top+4*(h+lab+pad)),'white');d=ImageDraw.Draw(im)
d.text((pad,25),{'01b':'MG01  box style (from the approved v3 site-grid tag), 0:03.0-0:11.1  (PROPOSED)','01':'MG01  name tag, 0:03.0-0:11.1  (PROPOSED)  Priyanka Mathikshara + VOLTAI, title OPEN','09':'MG09  "three very specific ways", 1:48.5-1:53.8  (PROPOSED)'}[m],font=F2,fill='#0C0C0C')
for r,o in enumerate('ABCD'):
  y=top+r*(h+lab+pad);ttl,ts=T[o];d.text((pad,y+8),ttl,font=F,fill='#0C0C0C')
  for k,tt in enumerate(ts.split()):
    s=Image.open(f'{D}/stills/MG{m}_{o}_k{k+1}.png').convert('RGB').resize((w,h),Image.LANCZOS);x=pad+k*(w+pad);im.paste(s,(x,y+lab-6))
    s2=float(tt);d.text((x+8,y+lab),f'{int(s2//60)}:{s2%60:05.2f}',font=F,fill='#ffffff')
im.save(f'{D}/MG{m}_four_options_v1.jpg',quality=86)
