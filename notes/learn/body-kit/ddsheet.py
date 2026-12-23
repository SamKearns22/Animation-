# ddsheet.py OUT.jpg: Dumbsday's ten heroes and Doom, today's drawing beside the new flat one, same heights, on one sheet (for Sam's Y). Needs /tmp/bk/old2/WHO.png (ddold.py) 
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_dd_a, blocks_dd_b, blocks_dd_c, blocks_dd_d
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
WHO=[('steve','Steve Rogers'),('thor','Thor'),('samw','Sam Wilson'),('cyclops','Cyclops'),('reed','Reed Richards'),('gambit','Gambit'),('shangchi','Shang-Chi'),('mystique','Mystique'),('nightcrawler','Nightcrawler'),('yelena','Yelena'),('doom','Doctor Doom')]
BG=(222,214,200); W,HH,HD,PX=390,800,62,342
def box(a,bg):
    m=(np.abs(a.astype(int)-bg).max(2)>14); y=np.where(m.any(1))[0]; x=np.where(m.any(0))[0]; return x[0],y[0],x[-1]+1,y[-1]+1
def _nofloor(o,bg):                      # Doom floats: the first empty rows under his cloak end him, his shadow on the floor is not him
    m=(np.abs(o.astype(int)-bg).max(2)>14).any(1); y=int(np.argmax(m)); return o[:y+int(np.argmin(m[y:]))+1]
def new(who):
    f=B.frame(); f['root']=f['root']-[0,min(B.joints('dd_'+who,f)[k+s][1] for k in('ball','heel') for s in 'LR'),0]
    if who=='gambit': f['staff']='none'
    s=FL.Sheet((W,HH),(0,.93),PX,bg=BG); return np.array(FL.person(s,FL.track('dd_'+who,[f])[0]).done())
def one(a):
    who,name=a; n=new(who); o=np.array(Image.open(f'/tmp/bk/old2/{who}.png').convert('RGB')); bg=o[2,2].astype(int); o=o[:1010] if who!='doom' else _nofloor(o,bg); x0,y0,x1,y1=box(o,bg); c=o[y0:y1,x0:x1].astype(float)
    m=np.clip(np.abs(c-bg).max(2,keepdims=True)/14,0,1); c=c*m+np.array(BG)*(1-m); q=box(n,np.array(BG)); k=(q[3]-q[1])/(y1-y0)
    c=cv2.resize(c.astype(np.uint8),(round((x1-x0)*k),q[3]-q[1]),interpolation=cv2.INTER_AREA); l=np.full_like(n,BG); x=max(0,(W-c.shape[1])//2); w=min(W,c.shape[1]); l[q[1]:q[3],x:x+w]=c[:,:w]
    return np.hstack([l,n])
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,WHO))
    ft=lambda z: ImageFont.truetype(H+'/../../../source/fonts/DejaVuSans-Bold.ttf',z)
    o=Image.new('RGB',(W*6,(HH+HD)*4),BG)
    for i,a in enumerate(r): o.paste(Image.fromarray(a),(i%3*W*2,i//3*(HH+HD)+HD))
    o=B.paper(o); d=ImageDraw.Draw(o)
    for i,(_,n) in enumerate(WHO):
        x,y=i%3*W*2,i//3*(HH+HD); d.text((x+W,y+26),n,font=ft(32),fill=(40,36,36),anchor='mm'); d.text((x+W//2,y+62),'today',font=ft(22),fill=(120,112,104),anchor='mm'); d.text((x+W*3//2,y+62),'new',font=ft(22),fill=(120,112,104),anchor='mm')
        if i%3: d.line((x,y+10,x,y+HH+HD-10),fill=(170,160,148),width=2)
    o.save(sys.argv[1],quality=92); print(o.size)
