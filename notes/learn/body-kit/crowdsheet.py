# crowdsheet.py OUT.jpg [names] : one picture of each kind of crowd (blocks_crowd), 2 wide
import sys, os, time; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import numpy as np, blocks_crowd as CR, blocks_body as B
from PIL import Image
Z=(960,620)
KIND=dict(cheer=lambda:CR.crowd(26,dict(cheer=.7,clap=.2,phone=.1),4,size=Z), watch=lambda:CR.crowd(24,dict(watch=.8,phone=.2),6,view='back',size=Z,foot=1.15,tall=2.2), jeer=lambda:CR.crowd(22,dict(jeer=.6,chant=.4),8,size=Z),
          dance=lambda:CR.crowd(16,'dance',11,size=Z,rows=3,apart=.95), street=lambda:CR.street(9,3,size=Z), seats=lambda:CR.seats(18,None,9,size=Z), wait=lambda:CR.crowd(20,'watch',14,size=Z,rows=3))
if __name__=='__main__':
    w=sys.argv[2:] or list(KIND); r=[]
    for k in w:
        t=time.time(); im=CR.still(KIND[k](),1.); print(k,round(time.time()-t,1)); r.append(np.array(B.paper(Image.fromarray(im))))
    r+=[np.full_like(r[0],200)]*(len(r)%2); Image.fromarray(np.vstack([np.hstack(r[k:k+2]) for k in range(0,len(r),2)])).save(sys.argv[1],quality=90)
