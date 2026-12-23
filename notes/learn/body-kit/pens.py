# pens.py OUT.jpg WHO,WHO,.. [PEN,PEN,..] : the same people drawn with the pen at each thickness, side by side (.5 = Sam's pick, 23 Dec; 1 = the first, thicker pen)
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, flat as X
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
W,HH,TALL=600,620,.98; ft=lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
def one(a):
    who,pen=a; FL.PEN=pen; f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; g=FL.track(who,[f])[0]
    top=g['J']['A'][1]+.33 if 'A' in g['J'] else 1.8; s=FL.Sheet((W,HH),(0,top-TALL/2),HH/TALL,bg=(222,214,200)); return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
if __name__=='__main__':
    who=sys.argv[2].split(','); pens=[float(q) for q in (sys.argv[3] if len(sys.argv)>3 else '1,.72,.5').split(',')]
    with ProcessPoolExecutor(3) as ex: r=list(ex.map(one,[(w,p) for w in who for p in pens]))
    hd=64; o=Image.new('RGB',(W*len(pens),hd+HH*len(who)),(250,248,244)); d=ImageDraw.Draw(o)
    for k,p in enumerate(pens): d.text((k*W+18,12),f'{k+1}. '+('As now' if p==1 else 'Thinner' if k==1 else 'Thinnest'),font=ft(36),fill=(40,36,36))
    for k,q in enumerate(r): o.paste(Image.fromarray(q),(k%len(pens)*W,hd+k//len(pens)*HH))
    o.save(sys.argv[1],quality=93); print(o.size)
