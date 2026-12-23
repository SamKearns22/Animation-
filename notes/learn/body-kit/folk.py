# folk.py OUT.jpg [N] [SEED] : N invented people of blocks_folk, front, side and back, heads only (HEAD=1) or whole
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_poses as PO, blocks_folk as FO
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
HD=bool(os.environ.get('HEAD'))
def one(a):
    i,v,sd=a; s=FO.someone(sd*1000+i) if sd<900 else FO.someone(i,**eval(os.environ['HOW'])); G=FL.track(s,[PO.turn(PO.stand(s),v)],view=v)[0]
    if HD: S=FL.Sheet((200,220),(G['sp'][-1][0],G['J']['A'][1]+.06),220/.62,bg=(222,214,200))
    else: S=FL.Sheet((200,420),(G['J']['P'][0],.92),420/2.05,bg=(222,214,200)); FL.shadow(S,G)
    FL.person(S,G); return S.done()
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else 9; sd=int(sys.argv[3]) if len(sys.argv)>3 else 1
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,[(i,v,sd) for v in (('front','right','back') if HD else ('front','right')) for i in range(n)]))
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=90)
