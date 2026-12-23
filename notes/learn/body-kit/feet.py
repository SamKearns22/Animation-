# feet.py OUT.jpg [--old] who:view | who:move:picture:view ... : legs and shoes only, close up (N across, CW size, TALL metres shown). --old: the feet as Sam saw them on 23 Dec (blocks_flat at commit a51017f)
import sys, os, subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as NEW, flat as X, blocks_reel as RL
for _g in "abcd": __import__("blocks_dd_"+_g)
from functools import lru_cache
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def before():
    """The drawing code Sam saw the note on, kept as a second module."""
    p='/tmp/bk/blocks_flat_was.py'
    if not os.path.exists(p):
        os.makedirs('/tmp/bk',exist_ok=True); open(p+str(os.getpid()),'w').write(subprocess.check_output(['git','-C',H,'show','a51017f:source/blocks_flat.py'],text=True)); os.replace(p+str(os.getpid()),p)
    sys.path.append('/tmp/bk'); import blocks_flat_was as W; W.GARB,W.HELD,W.KIT=NEW.GARB,NEW.HELD,NEW.KIT; return W
@lru_cache(None)
def got(who,mv,vw,old):
    FL=before() if old else NEW
    if mv in FL.VIEWS:
        f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[mv]),f['R']); return FL,FL.track(who,[f])
    return FL,FL.track(who,RL.ready(mv,who)[3],view=vw)
def cell(a):
    a,old=a; q=(a.split(':')+['']*4); FL,G=got(q[0],q[1],q[3] or None,old); g=G[int(q[2] or 0)]
    W=int(os.environ.get('CW',420)); T=float(os.environ.get('TALL',.46)); x=(g['anL'][0]+g['anR'][0])/2
    s=FL.Sheet((W,W),(x+(.05*g['face'] if g['side'] else 0),T*.42),W/T,bg=(222,214,200)); FL.shadow(s,g); FL._lining(s,g)
    FL._legs(s,g,('LR' if g['near']=='R' else 'RL') if g['side'] else ('LR' if g['J']['anL'][2]<g['J']['anR'][2] else 'RL'))
    return np.array(B.paper(Image.fromarray(s.done())))
if __name__=='__main__':
    old='--old' in sys.argv; A=[a for a in sys.argv[2:] if a!='--old']
    if old: before()
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(cell,[(a,old) for a in A]))
    n=int(os.environ.get('N',6)); r+=[np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
