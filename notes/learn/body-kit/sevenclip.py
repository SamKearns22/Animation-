# sevenclip.py OUT.jpg | OUT.mp4 : the stage 4b sheet and clip of all seven flat (and The Patriot bare-faced), drawn by blocks_flat
import sys, os, subprocess, tempfile
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_reel as RL, flatclip as C, flat as X
from scipy.ndimage import gaussian_filter1d
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import get_context
WHO=[('burnham','Andy Burnham'),('badenoch','Kemi Badenoch'),('farage','Nigel Farage'),('thor','Thor'),('harry','Harry'),('ron','Ron'),('patriot','The Patriot'),('patriot_bare','The Patriot, bare-faced')]
BG=(222,214,200); ft=lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
_G={}
def moves(who,mv,view):
    if (who,mv,view) not in _G:
        F=C.turn(who) if mv=='turn' else RL.ready(mv,who)[3]; G=FL.track(who,F,view=view)
        _G[who,mv,view]=(G,FL.seat_of(G[int(np.argmin([f['root'][1] for f in F]))]) if mv=='sit' else None)
    return _G[who,mv,view]
def draw(who,mv,view,i,size,tall,bg,x,cy):
    G,seat=moves(who,mv,view); s=FL.Sheet(size,(x,cy),size[1]/tall,bg=bg); FL.shadow(s,G[i])
    if seat: FL.chair(s,**seat)
    return Image.fromarray(FL.person(s,G[i]).done())
# ---- the sheet
CELLS=[('Front','turn',None,0,0),('Side','turn',None,30,0),('Back','turn',None,46,0),('Walking','walk_34',None,30,0),('Sitting','sit',None,21,.05),('Sitting, facing us','sit','front',22,0),('Pointing','point',None,30,.25)]
CW,CH=360,600
def cell(a):
    who,(n,mv,v,i,dx)=a; g=moves(who,mv,v)[0][i]
    return np.array(B.paper(draw(who,mv,v,i,(CW,CH),2.14,BG,g['J']['P'][0]+dx,.95)))
def sheet(out):
    with get_context('fork').Pool(4) as po: r=po.map(cell,[(w,c) for w,_ in WHO for c in CELLS],chunksize=3)
    hd=54; o=Image.new('RGB',(CW*7,(CH+hd)*8),(250,248,244)); d=ImageDraw.Draw(o)
    for k,q in enumerate(r):
        y=k//7*(CH+hd); o.paste(Image.fromarray(q),(k%7*CW,y+hd))
        if k%7==0: d.text((18,y+8),WHO[k//7][1],font=ft(34),fill=(40,36,36))
        if k<7: d.text((k*CW+12,hd+8),CELLS[k][0],font=ft(22),fill=(90,84,80))
    o.save(out,quality=92); print(o.size)
# ---- the clip: two across, four down; everybody turns round, walks, sits down and points, each a moment after the last
W,HH,TALL=540,480,2.16
SHOTS=[('turn',None,0,96),('walk_34',None,0,80),('walk_front',None,0,56),('sit',None,0,56),('point',None,0,50)]
WALL,GROUND=(222,214,200),(188,178,162)
def back(cx):
    px=HH/TALL; y=HH/2+.97*px-.09*px; im=Image.new('RGB',(W,HH),WALL); d=ImageDraw.Draw(im); d.rectangle((0,y,W,HH),fill=GROUND); d.rectangle((0,y-.10*px,W,y),fill=tuple(int(v*.9) for v in WALL)); ln=tuple(int(v*.88) for v in GROUND); d.line((0,y,W,y),fill=ln,width=2)
    for k in range(-14,15): x=W/2+((k-cx/.5%1)*.5)*px; d.line((x,y,x,HH),fill=ln,width=2)
    return np.array(im)
def pic(a):
    sh,i,out=a; mv,v,_,n=SHOTS[sh]; o=Image.new('RGB',(W*2,HH*4)); d=ImageDraw.Draw(o)
    for k,(who,name) in enumerate(WHO):
        G=moves(who,mv,v)[0]; j=int(np.clip(i-(k*5%8)*(mv!='walk_34')-(k*5%8)*(mv=='walk_34')*0,0,min(n,len(G))-1))
        x=np.array([(g['J']['P'][0]+(g['ballL'][0]+g['ballR'][0])/2)/2 for g in G]); x=gaussian_filter1d(x,12,mode='nearest') if mv in ('walk_34','walk_front') else np.full(len(x),(x.min()+x.max())/2+(.25 if mv=='point' else 0))
        o.paste(draw(who,mv,v,j,(W,HH),TALL,back(x[j]),x[j],.97),(k%2*W,k//2*HH))
    o=B.paper(o); d=ImageDraw.Draw(o)
    for k,(who,name) in enumerate(WHO): d.text((k%2*W+14,k//2*HH+10),name,font=ft(22),fill=(60,54,50))
    for y in range(1,4): d.rectangle((0,y*HH-1,W*2,y*HH+1),fill=(60,54,50))
    d.rectangle((W-1,0,W+1,HH*4),fill=(60,54,50)); o.save(out,**({'quality':93} if out.endswith('jpg') else {})); return out
def clip(out):
    with tempfile.TemporaryDirectory() as T:
        J=[(s,i) for s,q in enumerate(SHOTS) for i in range(q[2],q[3],2)]; J=[(s,i,f'{T}/{k:05d}.png') for k,(s,i) in enumerate(J)]; print('drawings',len(J),flush=True); said=0
        with get_context('fork').Pool(4) as po:
            for n,_ in enumerate(po.imap(pic,J,chunksize=2),1):
                if n==4: print('first pictures done',flush=True)
                if n*4//len(J)>said: said=n*4//len(J); print(f'PROGRESS {said*25}%',flush=True)
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','12','-i',f'{T}/%05d.png','-r','24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print('done',out,flush=True)
if __name__=='__main__':
    o=sys.argv[1]
    if sys.argv[2:]: s,i=sys.argv[2].split(':'); pic((int(s),int(i),o))
    elif o.endswith('.mp4'): clip(o)
    else: sheet(o)
