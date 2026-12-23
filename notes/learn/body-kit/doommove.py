# doommove.py OUT.jpg|OUT.mp4 [MOVE ...] : Doom's arm moves: a strip of pictures (jpg: 8 a move) or a clip (mp4). VIEW=front|right|back, TALL, CY
import sys, os, subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source']
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_dd_d as D
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
b='both'
MOVES=dict(                                             # name: (keys as V2 times them, seconds)
    drop=([(0,b,'grand'),(1.0,b,'grand'),(1.55,b,'hang'),(1.9,b,'rest')],2.8),
    shrug_slap=([(.4,b,'rest'),(.75,b,'up'),(1.7,b,'up'),(2.0,b,'slap'),(2.8,b,'slap'),(3.3,b,'rest')],3.8),
    wave=([(.4,'R','rest'),(.8,'R','wave_in'),(1.05,'R','wave_out'),(1.6,'R','rest'),(1.6,'L','rest'),(2.1,b,'open'),(3.2,b,'open')],3.4),
    palms=([(.4,b,'rest'),(.8,b,'palms'),(1.7,b,'palms'),(2.2,b,'rest')],2.8),
    jab=([(.4,'R','rest'),(.75,'R','fist'),(.9,'R','jab'),(1.9,'R','jab'),(2.4,'R','rest')],2.8),
    chest=([(.4,'R','rest'),(.9,'R','chest'),(1.9,'R','chest'),(2.4,'R','rest')],2.8),
)
V=os.environ.get('VIEW','front'); TALL=float(os.environ.get('TALL',2.5)); CY=float(os.environ.get('CY',1.95))
def frames(m):
    k,T=MOVES[m]; F=D.perform(k,int(T*24),yaw=FL.VIEWS[V]); return FL.track('dd_doom',F)
def one(a):
    g,sz=a; s=FL.Sheet((sz[0]+80,sz[1]+80),(0,CY),sz[1]/TALL,bg=(222,214,200)); return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))[40:-40,40:-40]
if __name__=='__main__':
    out,mv=sys.argv[1],sys.argv[2:] or list(MOVES)
    if out.endswith('mp4'):
        sz=(720,960); A=[(g,sz) for m in mv for g in frames(m)]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%sz,'-r','24','-i','-','-pix_fmt','yuv420p','-crf','18',out],stdin=subprocess.PIPE)
        with ProcessPoolExecutor(4) as ex:
            for i,f in enumerate(ex.map(one,A,chunksize=4)):
                p.stdin.write(f.tobytes())
                if i%(len(A)//4)==0: print('PROGRESS %d%%'%(100*i//len(A)),flush=True)
        p.stdin.close(); p.wait()
    else:
        N=int(os.environ.get('N',8)); A=[]
        for m in mv:
            G=frames(m); t0=float(os.environ.get('T0',0)); t1=float(os.environ.get('T1',len(G)/24-.05)); A+=[(G[int(q*24)],(400,520)) for q in np.linspace(t0,t1,N)]
        with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,A))
        Image.fromarray(np.vstack([np.hstack(r[k:k+N]) for k in range(0,len(r),N)])).save(out,quality=92)
