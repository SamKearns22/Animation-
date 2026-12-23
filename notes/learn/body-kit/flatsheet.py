# flatsheet.py OUT.jpg : the stage 4b sheet. Row 1 flat (front, side, back, walking, sitting twice, pointing twice); row 2 the solid one; row 3 beside a passed film's flat person.
import sys, os, subprocess
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import flatclip as C, flat as X
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_moves as M, blocks_reel as RL
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
W,HH=480,840; TALL=2.12; BG=(222,214,200)
CELLS=[('Standing','turn',None,0,0),('From the side','turn',None,30,0),('From behind','turn',None,46,0),('Walking','walk_34',None,30,0),('Sitting','sit',None,30,0),('Sitting, facing us','sit','front',30,0),('Pointing','point',None,30,.12),('Pointing, facing us','aside','front',26,.30)]
def one(a):
    n,mv,v,i,dx,solid=a; F,G,x,Js,pr,cam,wav,K=C.ready(mv,v); xx=G[i]['J']['P'][0]+dx
    if solid:
        d=RL.MOVES[mv]() if mv in RL.MOVES else dict(yaw=0); y=57 if v=='front' and mv=='sit' else d.get('yaw',12); q=F[i]['root']; import math
        c=B.Cam.round((q[0]+dx*math.cos(math.radians(y)),.93,q[2]),y,TALL,(W,HH),away=7,up=.08,ss=2); im=np.empty((c.H,c.W,3),np.uint8); im[:]=BG; p=(pr(i) if callable(pr) else pr) or []
        B._shadow(c,Js[i],im,(None,0.)); r=B.small(B.draw(c,[Js[i]],bg=im,props=p))
    else:
        s=FL.Sheet((W,HH),(xx,.93),HH/TALL,bg=BG); FL.shadow(s,G[i]); X.seat(s,'burnham',F,v) if mv=='sit' else None; r=Image.fromarray(FL.person(s,G[i]).done())
    return np.array(B.paper(r.convert('RGB')))
def film(f,t,box):
    p=f'/tmp/bk/{f}.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',os.path.join(H,'..','..','..','animations',f+'-vertical.mp4'),'-frames:v','1',p],check=True); return Image.open(p).convert('RGB').crop(box)
if __name__=='__main__':
    ft=lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,[(*c,s) for s in (0,1) for c in CELLS]))
    n=4; hd=70; o=Image.new('RGB',(W*n,(HH+0)*5+hd*3),(250,248,244)); d=ImageDraw.Draw(o); y=0
    for s,t in ((0,'NEW: flat drawings'),(1,'BEFORE: solid body')):
        d.text((24,y+14),t,font=ft(38),fill=(150,40,40) if s else (30,90,50)); y+=hd
        for k in range(8):
            o.paste(Image.fromarray(r[s*8+k]),(k%n*W,y+k//n*HH)); d.text((k%n*W+18,y+k//n*HH+12),CELLS[k][0],font=ft(24),fill=(60,54,50))
        y+=2*HH
    d.text((24,y+14),'The flat one beside people from finished films',font=ft(38),fill=(60,54,50)); y+=hd
    row=[Image.fromarray(r[0]),film('vetoed',27,(366,480,1080,1730)),Image.fromarray(r[3]),film('ad-vanced-notice',11,(12,470,761,1780))]
    for k,(q,nm) in enumerate(zip(row,('New Burnham','Vetoed','New Burnham','Ad-Vanced Notice'))):
        o.paste(q.resize((W,HH)),(k*W,y)); d.text((k*W+18,y+12),nm,font=ft(24),fill=(60,54,50),stroke_width=3,stroke_fill=(250,248,244))
    o.save(sys.argv[1],quality=92); print(o.size)
