# at.py OUT.jpg move:who:picture ... [--full] : single pictures of a move, enlarged
import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','source'))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_reel as RL, blocks_moves as M, blocks_body as B
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a):
    mv,who,i=a.split(':'); i=int(i); d,w,m,F,pr=RL.ready(mv,who); L=B.Loose(who)
    for q in range(i+1): J=B.joints(who,F[q]); L.step(J,q/24)
    return np.array(B.small(M._pic(RL.cams(d,F,(640,800))(i),[J],pr(i) if callable(pr) else (pr or []),None)))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[2:]))
    n=4; r+=[r[0]*0+255]*(-len(r)%n); Image.fromarray(np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)])).save(sys.argv[1],quality=92)
