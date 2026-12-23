# walkclip.py OUT.mp4|OUT.jpg [WHO,WHO]: the walk towards us, before (the pushed one) on the left and now (Move.plain) on the right, one person a row
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_reel as RL
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from sevenclip import back, ft
W,HH,TALL=540,640,2.16; MV=os.environ.get('MOVE','walk_front')
def old(): w=RL.ahead(RL.move('walk')); c=w.cut(.3,2.5); return RL.join(c,c,.3).turn(RL.VIEWYAW if hasattr(RL,'VIEWYAW') else 0).place(0,0).push(1.12,win=1.6)
@lru_cache(None)
def track(who,now):
    d=RL.MOVES[MV](); m=d['m'] if now else old(); return FL.track(who,RL.fit(who,m,speed=.55))
def cell(a):
    who,now,i=a; G=track(who,now); g=G[min(i,len(G)-1)]; x=float(np.mean([q['J']['P'][0] for q in G]))
    s=FL.Sheet((W,HH),(x,.97),HH/TALL,bg=(222,214,200)); FL.shadow(s,g); im=B.paper(Image.fromarray(FL.person(s,g).done())); d=ImageDraw.Draw(im); d.text((16,12),'Now' if now else 'Before',font=ft(30),fill=(60,54,50)); return np.array(im)
if __name__=='__main__':
    out=sys.argv[1]; WHO=(sys.argv[2:] or ['burnham,patriot'])[0].split(',')
    n=min(len(track(w,k)) for w in WHO for k in (0,1)); at=list(range(0,n,2)) if out.endswith('.mp4') else list(np.linspace(8,n-8,7).astype(int))
    J=[(w,k,i) for i in at for w in WHO for k in (0,1)]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(cell,J,chunksize=4))
    p=2*len(WHO); fr=[np.vstack([np.hstack(r[a+q:a+q+2]) for q in range(0,p,2)]) for a in range(0,len(r),p)]
    if out.endswith('.jpg'): o=np.vstack([np.hstack([f[:HH,k*W+60:(k+1)*W-60] for f in fr]) for k in (0,1)]); Image.fromarray(o).save(out,quality=92)
    else:
        import subprocess
        h,w=fr[0].shape[:2]; q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','12','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for f in fr*2: q.stdin.write(f.tobytes())
        q.stdin.close(); q.wait()
    print(out,len(fr))
