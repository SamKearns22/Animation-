import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; ROOT=sys.argv[1]; sys.path[:0]=[ROOT+'/source',ROOT+'/notes/learn/body-kit']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_people as BP, blocks_face as BF, blocks_side as SD, rustic
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
for f in ('first_strike','keyboard_karen','brexit-is-done'): BP.cast(f)
rustic.ON[0]=False; t=np.radians(27); W,H,K=470,540,1.45
def place(d,im):
    c=np.full((H,W,3),(222,214,200),np.float32); s=K/d.scale; M=np.float32([[s,0,W/2+d.box[0]*K],[0,s,330+d.box[1]*K]]); q=cv2.warpAffine(im.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA); a=q[...,3:4]/255.
    return (c*(1-a)+q[...,:3]*a).astype(np.uint8)
def zs(sd,y):
    o=[]
    for p in [np.asarray(sd.skull,float)[:,:2]]+[np.asarray(h[1],float)[:,:2] for h in sd.hair]:
        P=np.vstack([p,p[:1]])
        for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]):
            if (y0-y)*(y1-y)<0: o.append(x0+(x1-x0)*(y-y0)/(y1-y0))
    return (min(o),max(o)) if o else None
def one(w):
    s=B.CAST[w]; F=B.face_of(s); ex=B.acting(s,B.frame()['face'])
    mk=lambda **k:BF.Draw(F,0,0,0,ex,2.2,None,0,None,hang=np.eye(3),line=3.,**k)
    d0=mk(R=np.eye(3)); f=np.array(d0.run()); d1=mk(R=np.eye(3),turned=1); o=np.array(d1.run()); M=np.diag([1.,-1.,1.]); d2=mk(R=M@B.Ry(27)@M); tr=np.array(d2.run()); sd=SD.Draw(F,1.,0.,ex,2.2,3.); si=np.array(sd.run()); sd.scale=2.2
    a=f[...,3]>128; L=[];R=[]
    for y in np.arange(-215,F.y1,6.):
        j=int((y-d0.box[1])*d0.scale); z=zs(sd,y)
        if z is None or not 0<=j<a.shape[0] or not a[j].any(): continue
        x=np.nonzero(a[j])[0]; hw=(x[-1]-x[0])/2/d0.scale
        if y>-20: hw=min(hw,float(F.hw(y)))
        c=((z[0]+z[1])/2+90)*np.sin(t); h=np.hypot(hw*np.cos(t),(z[1]-z[0])/2*np.sin(t)); L.append((c-h,y)); R.append((c+h,y))
    P=np.array(L+R[::-1]); q=np.round(np.c_[W/2+P[:,0]*K,330+P[:,1]*K]*16).astype(np.int32)
    i0,i1=place(d0,f),place(d1,o); i2=i1.copy(); cv2.polylines(i2,[q],True,(220,0,0),2,cv2.LINE_AA,4); i3=place(d2,tr); 
    return np.hstack([i0,i2,i3,place(sd,si)])
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[3].split(',')))
    Image.fromarray(np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)])).save(sys.argv[2])
