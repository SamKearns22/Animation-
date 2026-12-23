# moveclip.py OUT.mp4 | OUT.jpg [pictures a shot] : stage 6, second part, for Sam: the acts (blocks_acts) moving, numbered from 27, two builds a shot, 12 drawings a second; prints PROGRESS
# moveclip.py OUT.jpg 6 3,8 : only those shots (counted from 0)
import sys, os, subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_acts as AC
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
from actsheet import floor, put, BG
import copy; from stage6 import alive
ft=ImageFont.truetype(H+'/../../../source/fonts/DejaVuSans-Bold.ttf',30); BAR=60
# (words, how the panels lie, [(who, act)], metres tall)
S=[('Running','rows',[('m_heavy','run'),('girl_8','run')],2.15),
   ('Tripping and catching themselves','rows',[('m_average','stumble'),('w_pear','stumble')],2.15),
   ('Leaning on a wall, on a table','rows',[('d_slim','lean_wall'),('m_older','lean_table')],2.05),
   ('Kneeling down','rows',[('m_older','kneel_down'),('d_full','kneel_down')],2.05),
   ('Crouching down','rows',[('girl_8','crouch_down'),('m_heavy','crouch_down')],2.05),
   ('Lying down','rows',[('m_average','lie_down'),('d_slim','lie_down')],2.05),
   ('Getting up off the front','rows',[('m_heavy','get_up'),('girl_8','get_up')],2.05),
   ('Getting up off the back','rows',[('w_pear','rise'),('m_older','rise')],2.05),
   ('Climbing over a wall','rows',[('girl_8','climb_wall'),('m_average','climb_wall')],2.5),
   ('Climbing a ladder','cols',[('m_average','ladder'),('w_pear','ladder')],3.6),
   ('Picking up a box','rows',[('w_pear','pick_up'),('m_older','pick_up')],2.05),
   ('Carrying: a small box, a heavy one','rows',[('girl_8','carry'),('m_heavy','carry_heavy')],2.45)]
def panel(n,who,act,tall,W,HH):
    d=AC.act(act,who)
    if len(d['F'])==1: d['F']=[copy.deepcopy(d['F'][0]) for _ in range(72)]; alive(d['F'],.5)      # held: it breathes and blinks
    G=AC.drawn(who,d['F'],'right'); P=np.array([g['J']['P'][0]*.5+g['J']['at'](.4)[0]*.5 for g in G]); cx=(P.min()+P.max())/2
    return d,G,cx
def shot(a):
    n,want=a; words,lay,folk,tall=S[n]; W,HH=(1080,(1080-BAR)//2-3) if lay=='rows' else (537,1080-BAR); T=tall if lay=='rows' else tall*1.0
    Q=[panel(n,w,ac,tall,W,HH) for w,ac in folk]; N=max(len(q[1]) for q in Q); N=max(N,48); I=list(range(0,N,2))+[N-1]*(6 if words!='Running' else 0)
    if want: I=[I[j] for j in np.linspace(0,len(I)-1,want).round().astype(int)]
    out=[]
    for i in I:
        im=np.full((1080,1080,3),250,np.uint8)
        for m,(d,G,cx) in enumerate(Q):
            j=i%len(G) if words=='Running' else min(i,len(G)-1); k=HH/T; tl=HH/k
            s=FL.Sheet((W,HH),(cx,tl/2-.14),k,bg=BG); floor(s); put(s,d,G[j],j); p=np.array(B.paper(Image.fromarray(s.done())))
            y,x=(BAR+m*(HH+6),0) if lay=='rows' else (BAR,m*(W+6)); im[y:y+HH,x:x+W]=p
        o=Image.fromarray(im); ImageDraw.Draw(o).text((18,12),f'{n+27}  {words}',font=ft,fill=(60,54,50)); out.append(np.array(o))
    return out
if __name__=='__main__':
    out=sys.argv[1]; still=out.endswith('.jpg'); want=int(sys.argv[2]) if len(sys.argv)>2 else (6 if still else 0); pick=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(S))
    q=None if still else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1080','-r','12','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    rows=[]
    with ProcessPoolExecutor(4) as ex:
        for c,r in enumerate(ex.map(shot,[(n,want) for n in pick])):
            print('PROGRESS %d%%'%(100*(c+1)//len(pick)),flush=True)
            if still: rows.append(np.hstack([np.array(Image.fromarray(x).resize((300,300),Image.LANCZOS)) for x in r]))
            else: [q.stdin.write(x.tobytes()) for x in r]
    if still: Image.fromarray(np.vstack(rows)).save(out,quality=90)
    else: q.stdin.close(); q.wait()
