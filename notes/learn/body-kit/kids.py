import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; ROOT=sys.argv[1]; sys.path[:0]=[ROOT+'/source',ROOT+'/notes/learn/body-kit']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, bodyaudit as A, blocks_people as BP, rustic; from PIL import Image
from concurrent.futures import ProcessPoolExecutor
for f in ('first_strike','keyboard_karen','brexit-is-done','christmas_preach'): BP.cast(f)
def one(a):
    w,v,c,t,W,H=a; rustic.ON[0]=True; G=A.stand(w,v); y=FL._on(G,B.COLLAR)[0][1]+.13 if c is None else c; S=FL.Sheet((W,H),(G['J']['P'][0],y),H/t,bg=(222,214,200)); FL.shadow(S,G); FL.person(S,G); return S.done()
P=sys.argv[3].split(',')
if __name__=='__main__':
    q=[(w,v,.66,1.62,300,700) for w in P for v in ('front','turn','side')]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,q)); h=list(ex.map(one,[(w,'front',None,.36,900//3*1,360) for w in P]))
    rows=[np.hstack(r[i:i+9]) for i in range(0,len(r),9)]; 
    hh=np.hstack(h); W=max(rows[0].shape[1],hh.shape[1]); pad=lambda a:np.pad(a,((0,0),(0,W-a.shape[1]),(0,0)),constant_values=255)
    Image.fromarray(np.vstack([pad(a) for a in rows]+[pad(hh)])).save(sys.argv[2])
