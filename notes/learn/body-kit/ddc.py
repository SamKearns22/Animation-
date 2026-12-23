# ddc.py OUT.jpg who:view|move:picture[:view:cy:tall] ... : zoom.py with Dumbsday's group C in the cast. ddc.py arms OUT.jpg WHO: flatarms' ten poses. ddc.py face OUT.jpg NAME yaw,yaw..: the bare traced head
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import blocks_dd_c, runpy
a=sys.argv[1:]
if a[0]=='arms': sys.argv=['flatarms.py']+a[1:]; runpy.run_path(H+'/flatarms.py',run_name='__main__')
elif a[0]=='face':
    import blocks_face as BF, numpy as np; from PIL import Image
    F=BF.Face(BF.load(a[2])); I=[Image.fromarray(F.render(float(y),scale=1.5,bg=(222,214,200))[...,:3]) for y in a[3].split(',')]
    o=Image.new('RGB',(sum(i.width for i in I),I[0].height)); x=0
    for i in I: o.paste(i,(x,0)); x+=i.width
    o.save(a[1],quality=92)
else: sys.argv=['zoom.py']+a; runpy.run_path(H+'/zoom.py',run_name='__main__')
