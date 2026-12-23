# dd.py OUT.jpg [who:pose:view[:cy:tall] ...] | dd.py OUT.jpg WHO : Dumbsday's people: stand, up (both arms), upR, point, across, low. CW, CH, N: cell size, how many across
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
CW,CH,N=(int(os.environ.get(k,d)) for k,d in (('CW',430),('CH',800),('N',6)))
ARM=dict(stand={},up=dict(L=(60,70),R=(60,70)),upR=dict(R=(62,85)),point=dict(R='fwd'),across=dict(L='cross'),low={},side=dict(R=(4,4)))
def frame(pose):
    f=B.frame()
    for sd,a in ARM[pose].items():
        g=B.SG[sd]
        if a=='fwd': u=w=B.Ry(-g*84)@B.Rz(0)
        elif a=='cross': u,w=B.Rz(-g*62)@B.Ry(-g*50),B.Ry(-g*150)@B.Rz(g*4)
        else: u,w=B.Rz(g*a[0]),B.Rz(g*a[1])
        for n,q in (('uarm',u),('farm',w),('hand',w)): f['R'][B.B[n+sd]]=q
    return f
def one(a):
    who,pose,v,cy,tall=(a.split(':')+['.95','2.1'][len(a.split(':'))-3:])[:5]
    f=frame(pose); J=B.joints(who,f); f['root']=f['root']-[0,min(J[q+s][1] for q in('ball','heel') for s in 'LR'),0]
    f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); G=FL.track(who,[f])[0]
    S=FL.Sheet((CW,CH),(G['J']['P'][0],float(cy)),CH/float(tall),bg=(222,214,200)); FL.shadow(S,G)
    return np.array(B.paper(Image.fromarray(FL.person(S,G).done())))
if __name__=='__main__':
    q=sys.argv[2:]; q=[f'{q[0]}:{p}' for p in ('stand:front','stand:right','stand:back','upR:front','point:right','across:front')] if len(q)==1 and ':' not in q[0] else q
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,q))
    n=min(N,len(r)); r+=[np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
