import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from heads import *
import math
P.cast('this_again')
def whole(who,h,turned=0.,w=620,H_=900,px=520,y=.78,**k):
    f=PO.sit(who,h=h,**k); was=FL.INWARD,FL.SHOULDERS,FL.HIPS
    if turned:
        v=abs(turned); c=math.cos(math.radians(27*v)); FL.INWARD,FL.SHOULDERS,FL.HIPS=27.*v,(c,c),c; f['turned']=turned
    S=FL.Sheet((w,H_),(0,y),px,bg=(214,208,196)); g=FL.track(who,[f],view='front')[0]; FL.person(S,g); FL.INWARD,FL.SHOULDERS,FL.HIPS=was
    im=S.done(); return im if isinstance(im,Image.Image) else Image.fromarray(np.asarray(im)[...,:3])
if __name__=='__main__':
    A=[whole('hegseth',None,y=.70),whole('hegseth',.46,-.5,y=.7),whole('hegseth',.81,y=.95),whole('hegseth',.81,-.5,y=.95)]
    S=Image.new('RGB',(620*4,900))
    for i,a in enumerate(A): S.paste(a,(620*i,0))
    S.save('/tmp/sit.png')
