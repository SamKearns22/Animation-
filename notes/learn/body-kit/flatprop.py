# flatprop.py : the torso and head sizes put to Sam (23 Dec) -> /tmp/bk/prop.jpg; option 1 is CAST['burnham']
import sys; H=__import__('os').path.dirname(__import__('os').path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2, numpy as np, blocks_body as B, blocks_flat as FL, blocks_moves as M, blocks_reel as RL, flatclip as C, flatsheet as SH, flat as X
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
b=B.CAST['burnham']
V={'old':dict(b,long=1.,wide=1.,waist=1.,hips=1.,limb=1.,thigh=.405,shin=.405,uarm=.285,farm=.25,neck=84,deep=1.,unit=.00098),'1':b,
 '2':dict(b,unit=.00098,long=1.22,thigh=.363,shin=.363,uarm=.310,farm=.272,neck=68),
 '3':dict(b,unit=.00098,long=1.12,wide=1.10,waist=1.07,hips=1.03,limb=1.,thigh=.383,shin=.383,uarm=.297,farm=.261,neck=74,deep=1.06)}
for n,v in V.items(): B.CAST['b_'+n]=v
W,HH=440,840
def meas(n):
    f=B.frame(); J=B.joints('b_'+n,f); u=J['u']; F=B.face_of(J['s']); head=(F.y1-F.y0)*u; g=min(J['heelL'][1],J['ballL'][1]); top=J['H'][1]+0
    G=FL.flat('b_'+n,f,FL.plan('b_'+n,[f])[0]); hip=J['P'][1]-g; neck=J['at'](.505)[1]-J['P'][1]; sh=abs(G['shL'][0]-G['shR'][0])+2*.046*J['k']
    crown=J['A'][1]+(130-F.y0)*u-g
    return n,f'height {crown:.2f} m = {crown/head:.1f} heads; trunk {neck/crown:.0%}, legs {hip/crown:.0%}, shoulders {sh/head:.2f} heads'
def one(a):
    n,mv,v,i=a; who='b_'+n
    if mv=='stand':
        f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); G=FL.track(who,[f]); g=G[0]; F=[f]
    else:
        d,w,m,F,pr=RL.ready(mv,who); g=FL.track(who,F,view=v)[i]
    s=FL.Sheet((W,HH),(g['J']['P'][0],.93),HH/2.12,bg=SH.BG); FL.shadow(s,g)
    if mv=='sit': X.seat(s,who,F,v)
    return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
if __name__=='__main__':
    for n in V: print(*meas(n))
    print('finished films (the figure guide): 5.9 heads; trunk 39%, legs 44%, shoulders 1.64 heads')
    P=(('stand','front',0),('stand','right',0),('walk_34',None,30),('sit','front',30))
    ns=('old','1','2','3'); J=[(n,*c) for c in P for n in ns]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,J))
    ft=lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z); hd=110
    o=Image.new('RGB',(W*5,HH*4+hd),(250,248,244)); d=ImageDraw.Draw(o)
    for q,(a,c) in enumerate((('BEFORE','the clip you saw'),('1 (my pick)','bigger torso, head a bit smaller'),('2','bigger torso, same head'),('3','torso a tad bigger'),('Finished films','for comparison'))):
        d.text((q*W+16,12),a,font=ft(38),fill=(30,90,50) if q==1 else (40,36,36)); d.text((q*W+16,64),c,font=ft(23),fill=(90,84,80))
    for k,q in enumerate(r): o.paste(Image.fromarray(q),(k%4*W,hd+k//4*HH))
    fl=[SH.film('vetoed',27,(423,480,1080,1734)),SH.film('ad-vanced-notice',11,(40,510,698,1766)),SH.film('milburn',30,(200,400,858,1656)),SH.film('huwbris',12,(300,560,958,1816))]
    for k,q in enumerate(fl): o.paste(q.resize((W,HH)),(4*W,hd+k*HH))
    o.save('/tmp/bk/prop.jpg',quality=92); print(o.size)
