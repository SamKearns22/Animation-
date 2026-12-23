# walkskirt.py OUT.jpg WHO,WHO VIEW,VIEW [N pictures] : people walking (the calm walk), N pictures of one stride a row, legs shown
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_reel as RL
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
N=int(sys.argv[4]) if len(sys.argv)>4 else 6
def row(a):
    w,v=a; F=RL.ready('walk_side' if v=='right' else 'walk_back' if v=='back' else 'walk_front',w)[3]; G=FL.track(w,F,view=v); out=[]
    for i in np.linspace(12,12+26,N).astype(int):
        g=G[min(i,len(G)-1)]; s=FL.Sheet((300,380),(g['J']['P'][0],float(os.environ.get('CY',.62))),380/float(os.environ.get('TALL',1.35)),bg=(222,214,200)); FL.shadow(s,g); out.append(np.array(B.paper(Image.fromarray(FL.person(s,g).done()))))
    return np.hstack(out)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(row,[(w,v) for w in sys.argv[2].split(',') for v in sys.argv[3].split(',')]))
    Image.fromarray(np.vstack(r)).save(sys.argv[1],quality=92)
