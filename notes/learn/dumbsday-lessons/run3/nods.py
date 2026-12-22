import sys,os; sys.path.insert(0,'/home/user/Animation-/source'); os.chdir('/home/user/Animation-')
from PIL import Image
import dumbsday as d, dumbsday_heads as DH, people_parts as PP, house_look
who=sys.argv[1]; B,V=PP.B,PP.V; B.SS=2
sp=d.state(who,63.1); sp=dict(sp,lid4=.12,blink=False)
s=Image.new('RGB',(300*8,300)); c=0
j0,_=d.pose_of('steve',66.0)
for yaw in (0,35):
    for nod in (-1.0,0.0,1.7,3.0):
        j=dict(j0); j['nod']=nod; j['lean']=0
        im=Image.new('RGBA',(2160,3840),(214,216,210,255))
        V.person(im,d.SFLAT,540,900,1.6,sp,0.0,0,j,head_yaw=yaw)
        s.paste(im.crop((500,560,1660,1720)).convert('RGB').resize((300,300),Image.LANCZOS),(c*300,0)); c+=1
s.save(f'/tmp/claude-0/look/nod_{who}.png')
