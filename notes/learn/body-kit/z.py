import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from poses import *
def big(a):
    who,(h,p,r,yaw),tall,dy=a; f=B.frame(); f['R'][B.B['head']]=B.Ry(h)@B.Rx(p)@B.Rz(r); f['R'][B.B['neck']]=B.Ry(h*.5)@B.Rx(p*.5)@B.Rz(r*.5)
    J=B.joints(who,f); B.Loose(who).step(J,0); y=J['at'](.505)[1]+dy; cam=B.Cam.round((0,y,0),yaw,tall,(560,560),up=.02); return np.array(B.small(B.draw(cam,[J],bg=(203,208,199)),2))
if __name__=='__main__':
    Q=[('badenoch',(-62,0,0,0),.62,.10),('harry',(-62,0,0,0),.5,.08),('burnham',(0,0,0,0),.36,-.02),('badenoch',(0,0,0,30),.42,-.02),('thor',(0,0,0,35),.55,-.02),('patriot',(0,0,0,90),.6,.08)]
    with ProcessPoolExecutor(4) as ex: a=list(ex.map(big,Q))
    Image.fromarray(np.vstack([np.hstack(a[:3]),np.hstack(a[3:])])).save('/tmp/bk/z.png')
