# ddc_poses.py OUT.jpg WHO [x0 y0 x1 y1 crop, metres round the hips' line] : arms up front, side, back; one arm out; sat facing us with both arms up; sat; a point; walking to us
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import numpy as np, blocks_dd_c, blocks_body as B, blocks_flat as FL, blocks_reel as RL, flat as X
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
WHO=sys.argv[2]
def stood(v,hands):
    f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(WHO,f)),0]; J=B.joints(WHO,f)
    for sd,(x,y,z) in hands.items(): B.put(f,WHO,sd,J['sh'+sd]+np.array([B.SG[sd]*x,y,z])*J['k'])
    f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); return FL.track(WHO,[f])[0],None
def one(a):
    n,*q=a
    if n=='up': g,F=stood(q[0],dict(L=(.16,.50,.05),R=(.16,.50,.05)))
    elif n=='out': g,F=stood(q[0],dict(L=(.52,.06,.05),R=(.10,.10,.38)))
    else:
        d,w,m,F,p=RL.ready(n,WHO); F=F[:q[1]+1]
        if len(q)>2:
            for f in F:
                J=B.joints(WHO,f)
                for sd in 'LR': B.put(f,WHO,sd,J['sh'+sd]+J['R'][B.B['chest']]@np.array([B.SG[sd]*.18,.50,.06])*J['k'])
        g=FL.track(WHO,F,view=q[0])[-1]
    s=FL.Sheet((560,800),(g['J']['P'][0],1.0),800/2.15,bg=(222,214,200)); FL.shadow(s,g)
    if n=='sit': X.seat(s,WHO,F,q[0])
    return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
P=[('up','front'),('up','right'),('up','back'),('out','front'),('sit','front',30),('sit','front',30,1),('point',None,18),('walk_front',None,8)]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,P))
    Image.fromarray(np.vstack([np.hstack(r[:4]),np.hstack(r[4:])])).save(sys.argv[1],quality=92)
