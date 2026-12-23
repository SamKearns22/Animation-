import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','source')); sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_moves as M, math
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def tube(pts,r,col,near=.06,flat=None):
    m=B.Mesh(); m.tube(np.array(pts,float),np.array(r,float),col,'prop',20,flat=flat); m.near=near; return m
def box(c,ax,h,col,near=.06):
    m=B.Mesh(); c=np.array(c,float)
    X=[np.array(a,float)*k for a,k in zip(ax,h)]
    P=lambda s: [c+X[1]*s+a*X[0]+b*X[2] for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    m.grid([[c-X[1]]*4,P(-1),P(1),[c+X[1]]*4],col,'prop'); m.near=near
    for s in (-1,1): m.line(np.array(P(s)+P(s)[:1]),.9)
    for i in range(4): m.line(np.array([P(-1)[i],P(1)[i]]),.9)
    return m
def pose(name):
    pr=[]; st=dict(root=(0,.94,0))
    if name=='burnham':    # arms folded
        f=M.pose(**st,spine=(-2,-2,0),legL=(2,-3),legR=(-1,-4),armL=(20,80),armR=(20,80)); J=B.joints(name,f)
        B.put(f,name,'R',B.on_body(J,.125,.285,.062),pole=J['R'][2]@np.array([-1,-.9,.25])); B.put(f,name,'L',B.on_body(J,-.150,.315,.105),pole=J['R'][2]@np.array([1,-.9,.25]))
        f['face'].update(brow=.3,mc=.05,lookx=.5)
    elif name=='badenoch':  # hand to chin, the other arm across
        f=M.pose(**st,spine=(0,0,2),head=(4,8),legL=(4,-2),legR=(-3,-8),armL=(20,80),armR=(20,100)); J=B.joints(name,f)
        B.put(f,name,'L',B.on_body(J,-.09,.20,.07),pole=J['R'][2]@np.array([1,-.6,.1])); B.put(f,name,'R',B.on_head(J,(-22,F1(name)+30,20)),pole=J['R'][2]@np.array([-.3,-1,.4]))
        f['face'].update(brow_in=-.6,lookx=-.6,open=.85)
    elif name=='farage':  # a pint, raised; the other hand on his hip
        f=M.pose(**st,spine=(-4,-3,-4),head=(-4,6),legL=(3,-2),legR=(-2,-6),armL=(10,60),armR=(30,100)); J=B.joints(name,f)
        t=J['at'](.40)+J['R'][2]@np.array([-.24,.02,.30]); J=B.put(f,name,'R',t,pole=J['R'][2]@np.array([-.6,-1,0])); B.put(f,name,'L',J['at'](.03)+J['R'][0]@np.array([.215,.02,.03]),pole=np.array([1,.1,-.5]))
        u=np.array([0,1.,0]); pr=[tube([t-u*.075,t-u*.07,t+u*.045,t+u*.05],[.030,.033,.040,.040],(206,140,40)),tube([t+u*.045,t+u*.05,t+u*.082,t+u*.085],[.041,.043,.044,.040],(246,238,220))]
        f['face'].update(mc=.17,mw=.34,mo=.5,teeth=1.2,squint=.8,open=.8)
    elif name=='thor':   # the hammer held out
        f=M.pose(**st,spine=(-3,-4,-6),head=(0,-10),legL=(8,-3),legR=(-6,-10),splay=(14,14),armL=(6,24),armR=(60,40),out=(10,20)); J=B.joints(name,f)
        t=J['at'](.40)+np.array([-.34,.06,.40]); J=B.put(f,name,'R',t,pole=np.array([-1,-.7,0])); a=B.unit(np.array([-.28,1,.10]))
        pr=[tube([t-a*.13,t-a*.12,t+a*.17],[.016,.017,.017],(104,70,46)),box(t+a*.24,(B.unit(np.cross(a,(0,0,1))),a,B.unit(np.cross(B.unit(np.cross(a,(0,0,1))),a))),(.135,.072,.075),(160,164,172))]
        f['face'].update(brow_in=-.6)
    elif name=='harry':   # wand out
        f=M.pose(**st,spine=(3,3,4),twist=22,head=(0,-12),legL=(14,-4),legR=(-14,-16),armL=(-14,30),armR=(80,86),out=(14,6),footR=10); J=B.joints(name,f); t=J['palmR']; a=B.unit(t-J['shR']); 
        pr=[tube([t-a*.05,t-a*.04,t+a*.06,t+a*.27],[.008,.011,.008,.004],(112,74,44))]; f['face'].update(open=1.15,brow=.5,mo=.3)
    elif name=='ron':   # both hands round a stack of books
        f=M.pose(**st,spine=(-5,-4,-3),head=(6,4),legL=(2,-4),legR=(0,-4),armL=(20,80),armR=(20,80)); J=B.joints(name,f); c=J['at'](.22)+J['R'][2]@np.array([0,0,.30])
        for s,sd in ((1,'L'),(-1,'R')): B.put(f,name,sd,c+np.array([s*.150,-.02,0]),pole=np.array([s,-1,-.3]))
        ax=np.eye(3); pr=[box(c+[0,-.06+.045*i,0.004*(i%2)],ax,(.135-.012*(i%2),.021,.095),q,0.) for i,q in enumerate(((120,40,44),(48,82,70),(160,120,60),(60,62,110)))]
        f['face'].update(brow_in=.7,brow=.3,mc=-.04)
    else:                  # hands on hips
        f=M.pose(**st,spine=(-3,-3,0),legL=(4,-2),legR=(-3,-4),splay=(12,12),armL=(10,60),armR=(10,60),out=(30,30)); J=B.joints(name,f)
        for s,sd in ((1,'L'),(-1,'R')): B.put(f,name,sd,J['at'](-.015)+J['R'][0]@np.array([s*.245,0,.03]),pole=np.array([s,.1,-.45]))
        f['face'].update(lookx=.7,brow=.3)
    F=M.on_floor(name,f) if hasattr(M,'on_floor') else f
    J=B.joints(name,F); dy=min(J[a+q][1] for a in ('ball','heel') for q in 'LR')
    F['root']=J['P']-[0,dy,0]
    for m in pr:
        m.P=[p-[0,dy,0] for p in m.P]; m.st=[(a-[0,dy,0],w,c) for a,w,c in m.st]
    return F,pr
def F1(n): return B.face_of(B.CAST[n]).y1
def one(a):
    who,yaw,S=a; f,pr=pose(who); J=B.joints(who,f); B.Loose(who).step(J,0)
    cam=B.Cam.round((0,.93,0),yaw,2.02,S,up=.06); return np.array(B.small(B.draw(cam,[J],bg=(203,208,199),props=pr),2))
def nod(a):
    who,(h,p,r,yaw),S=a; f=B.frame(); H=B.Ry(h)@B.Rx(p)@B.Rz(r); f['R'][B.B['head']]=H; f['R'][B.B['neck']]=B.Ry(h*.5)@B.Rx(p*.5)@B.Rz(r*.5)
    J=B.joints(who,f); B.Loose(who).step(J,0); y=J['at'](.505)[1]+.14*J['k']; cam=B.Cam.round((0,y,0),yaw,.66*J['k']**.6,S,up=.02); return np.array(B.small(B.draw(cam,[J],bg=(203,208,199)),2))
if __name__=='__main__':
    W=['burnham','badenoch','farage','thor','harry','ron','patriot']
    with ProcessPoolExecutor(4) as ex:
        a=ex.map(one,[(w,y,(300,560)) for y in (18,-50) for w in W]); b=ex.map(nod,[(w,q,(300,300)) for q in ((0,24,0,25),(0,-26,0,60),(-62,0,0,0),(0,0,20,0)) for w in W]); a,b=list(a),list(b)
    im=np.vstack([np.hstack(a[i:i+7]) for i in (0,7)]+[np.hstack(b[i:i+7]) for i in (0,7,14,21)]); Image.fromarray(im).save('/tmp/bk/poses.jpg',quality=90); print(im.shape)
