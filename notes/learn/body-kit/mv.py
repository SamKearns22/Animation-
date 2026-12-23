# mv.py OUT move:who[:n] ... : strips of the trial's moves on the new people
import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','source'))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_reel as RL, blocks_moves as M, blocks_body as B
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
S=(300,430)
def one(a):
    spec,n=a; name,who=spec.split(':')[:2]
    d,who,m,F,pr=RL.ready(name,who)
    Js=M.loosen(who,F); cam=RL.cams(d,F,S)
    im=Image.new('RGB',(S[0]*n,S[1]))
    for c,i in enumerate(np.linspace(0,len(F)-1,n).round().astype(int)):
        im.paste(B.small(M._pic(cam(i),[Js[i]],pr(i) if callable(pr) else (pr or []),None)),(c*S[0],0))
    return np.array(im)
if __name__=='__main__':
    n=8
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,[(s,n) for s in sys.argv[2:]]))
    Image.fromarray(np.vstack(r)).save(sys.argv[1],quality=90); print(np.vstack(r).shape)
