import sys; sys.path.insert(0,'source')
from PIL import Image
import cloth_practice as CP, sitting as S, views as V, people_parts as PPt
B=PPt.B; B.SS=1
men=CP.people()
seat=S.Seat('office')
out=Image.new('RGBA',(1080,1920),(232,230,226,255))
for i,(hy,hx) in enumerate([(None,None),(-200,150),(-260,110),(-180,230)]):
    sp=dict(men[i%2], seat_solid='body')
    base=S.spec_upright(sp,seat)
    if hy is not None:
        base=dict(base, arms={s:S.arm_free((hx,hy,20.0),(1.0,0.2,-0.3),'palm') for s in 'LR'})
    j=S.realize(sp,seat,base)
    print(i, j['_faults'], {k:j[k] for k in ('shR','elR','wrR','hipR','footR')})
    V.person(out,B.Cam(1.0,540,960),140+i*270,500,0.30,sp,0.0,0.0,j)
out.convert('RGB').save('notes/learn/coaster/riders-arms-up-full.png')
