# flatarms.py OUT.jpg : the shoulders and arms close up, ten poses
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2, numpy as np, blocks_body as B, blocks_flat as FL, blocks_reel as RL, flatclip as C, flatsheet as SH, flat as X
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
W,HH=620,760; WHO=(sys.argv[2:] or ['burnham'])[0]
def one(a):
    mv,v,i=a; who=WHO
    if mv=='stand':
        f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track(who,[f])[0]; F=[f]
    else: d,w,m,F,pr=RL.ready(mv,who); g=FL.track(who,F,view=v)[i]
    s=FL.Sheet((W,HH),(g['J']['P'][0],g['J']['at'](.22)[1]),HH/1.02,bg=SH.BG); FL.shadow(s,g)
    if mv=='sit': X.seat(s,who,F,v)
    return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
P=[('stand','front',0),('stand','right',0),('stand','back',0),('walk_front',None,8),('walk_front',None,20),('walk_34',None,30),('sit','front',30),('sit',None,30),('aside','front',26),('point',None,18)]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,P))
    np.save(sys.argv[1]+'.npy',np.array(r))
    o=Image.new('RGB',(W*5,HH*2))
    for k,q in enumerate(r): o.paste(Image.fromarray(q),(k%5*W,k//5*HH))
    o.save(sys.argv[1],quality=92)
