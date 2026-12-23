# flat.py still OUT.jpg            : the flat person standing, front, side, back, beside the solid one
# flat.py at OUT.jpg move:who:picture ... : single pictures of a move, flat above, solid below, enlarged
import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','source'))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_reel as RL, blocks_moves as M, blocks_body as B, blocks_flat as FL
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
SZ=(420,840)
def ground(J): return min(J['ballL'][1],J['ballR'][1],J['heelL'][1],J['heelR'][1])
def stand(a):
    who,v,solid=a; f=B.frame(); f['root']=f['root']-[0,ground(B.joints(who,f)),0]
    f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R'])
    if solid: return np.array(B.small(B.draw(B.Cam.round((0,.92,0),0,2.05,SZ,ss=2),[B.joints(who,f)],bg=(203,208,199)),2))
    S=FL.Sheet(SZ,(0,.92),SZ[1]/2.05); G=FL.flat(who,f,FL.plan(who,[f])[0]); FL.shadow(S,G); return FL.person(S,G).done()
def one(a):
    mv,who,i,vw=(a+':').split(':')[:4]; i=int(i); vw=vw or None; d,w,m,F,pr=RL.ready(mv,who); sz=(520,800)
    G=FL.track(who,F,view=vw)[i]; S=FL.Sheet(sz,(G['J']['P'][0],.90),sz[1]/2.0); FL.shadow(S,G)
    if mv=='sit': seat(S,who,F,vw)
    a=FL.person(S,G).done()
    b=np.array(B.small(M._pic(RL.cams(dict(d,tall=2.0,travel=1),F,sz)(i),[M.loosen(who,F[:i+1])[i]],pr(i) if callable(pr) else (pr or []),None))); return np.vstack([a,b])
def seat(S,who,F,vw=None):
    k=int(np.argmin([f['root'][1] for f in F])); G=FL.track(who,F,view=vw)[k]; FL.chair(S,G['hipR'][0]+.03*G['face'] if G['side'] else (G['hipR'][0]+G['hipL'][0])/2,G['hipR'][1]-.086*G['k'],G['face'],front=not G['side'])
if __name__=='__main__':
    c,out=sys.argv[1:3]
    with ProcessPoolExecutor(4) as ex:
        if c=='still': who=(sys.argv[3:] or ['burnham'])[0]; r=list(ex.map(stand,[(who,v,0) for v in ('front','right','back','left')])); r=[np.hstack(r)]
        else: r=list(ex.map(one,sys.argv[3:])); r=[np.hstack(r)]
    Image.fromarray(np.vstack(r)).save(out,quality=92); print(np.vstack(r).shape)
