import sys, math; sys.path.insert(0,'/home/user/Animation-/source')
import numpy as np
from PIL import Image
import blocks_people as P, blocks_poses as PO, blocks_face as BF, blocks_flat as FL
P.cast('this_again')
W,H,PX=620,760,1500
def head(who,body=0.,part=0.,side=0,ex=None):
    f=PO.stand(who); f['ex']=ex or {}; view='front'
    was=FL.INWARD,FL.SHOULDERS,FL.HIPS,BF.TURNED
    if side: view='right' if side>0 else 'left'; f=PO.turn(f,view)
    elif part:
        v=abs(body) or 1.; c=math.cos(math.radians(27*v)); FL.INWARD,FL.SHOULDERS,FL.HIPS,BF.TURNED=27.*v,(c,c),c,27.*abs(part)
        f['head_part']=abs(part)
        if body: f['turned']=body
        else: f['head_turn']=math.copysign(1,part)
    S=FL.Sheet((W,H),(0,P.tall(who)-.19),PX,bg=(214,208,196)); g=FL.track(who,[f],view=view)[0]; FL.person(S,g)
    FL.INWARD,FL.SHOULDERS,FL.HIPS,BF.TURNED=was
    im=S.done(); return im if isinstance(im,Image.Image) else Image.fromarray(np.asarray(im)[...,:3])
