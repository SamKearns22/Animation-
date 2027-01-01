import sys; sys.path.insert(0,'/home/user/Animation-/source')
import blocks_face as BF, blocks_folk as FO
from PIL import Image, ImageDraw
g=dict(skin=(212,212,212),ear=(212,212,212),shade=(176,176,176),line=(120,120,120),hair=(212,212,212),hair_in=(212,212,212),strand=(212,212,212),brow=(110,110,110),iris=(90,90,90))
def head(name):
    if name=='grey':
        P=BF.load(FO.head('man','bald','plain','plain',None,None,1,'grey')); P['col'].update(g); return BF.Face(P)
    return BF.Face(BF.load(name))
def one(F,y,p,r,ex,s=.62):
    im=F.render(y,p,r,ex,s); return im if isinstance(im,Image.Image) else Image.fromarray(im)
def pair(A,B,a,b,gap=14,drop=0,W=520,H=420):
    S=Image.new('RGBA',(W,H),(238,236,230,255)); x=one(A,*a); y=one(B,*b); m=W//2
    S.alpha_composite(y,(m+gap,24+drop)); S.alpha_composite(x,(max(0,m-gap-x.width),24)); return S.convert('RGB')
if __name__=='__main__':
    F=head('grey'); im=one(F,55,0,0,{}); print(im.size)
    C=[('was: wide eyes, side glance',(25,0,-6),dict(smile=.75,lids=2.3,look=(.8,0),brow=.6,worry=.9)),
       ('yaw 45 lids .75',(45,6,8),dict(smile=.5,lids=.75)),('yaw 60 lids .75',(60,8,10),dict(smile=.5,lids=.75)),('yaw 75 lids .7',(75,8,10),dict(smile=.5,lids=.7)),
       ('yaw 60 lids .55 worry',(60,8,10),dict(smile=.6,lids=.55,worry=.35,brow=.2)),('yaw 60 crescent',(60,8,10),dict(smile=.8,lids=.6,squint=1.2,brow=.3)),('yaw 60 pitch 16',(60,16,14),dict(smile=.5,lids=.6,brow=.25,look=(.2,.5))),('yaw 60 nearly shut',(60,12,14),dict(smile=.7,lids=.35,brow=.3))]
    S=Image.new('RGB',(4*520,2*450),(238,236,230)); D=ImageDraw.Draw(S)
    for i,(n,(y,p,r),e) in enumerate(C):
        o={**e}; 
        if 'look' in o: o['look']=(-o['look'][0],o['look'][1])
        S.paste(pair(F,F,(y,p,r,e),(-y,p,-r,o)),(i%4*520,i//4*450+30)); D.text((i%4*520+6,i//4*450+4),n,fill='black',font_size=20)
    S.save('/tmp/fond/p1.jpg',quality=90); print(S.size)
