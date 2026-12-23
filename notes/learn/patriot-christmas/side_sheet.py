import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import patriot_christmas_cast as C
from PIL import Image
B=C.B;C.cast()
names=sys.argv[2].split(',');yaws=[int(v) for v in sys.argv[3].split(',')]
S=Image.new('RGB',(400*len(yaws),470*len(names)))
for r,n in enumerate(names):
    for c,y in enumerate(yaws):
        im=B.canvas((232,228,220));sp,j=C.who(n)
        k=1.6*1.0
        ppm=k/0.00152*1.75/sp['height']
        C.V.person(im,B.Cam(1.0,540,960),540,900,k,sp,0.0,y,j)
        S.paste(im.convert('RGB').crop((340,460,740,930)),(c*400,r*470))
S.save(sys.argv[1])
