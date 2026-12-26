from PIL import Image, ImageDraw, ImageFont
import subprocess
A='/home/user/Animation-/animations/'; W,H=640,690
def fr(n,t,box):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',A+n+'.mp4','-frames:v','1','/tmp/rustic/x.png'],check=True)
    return Image.open('/tmp/rustic/x.png').convert('RGB').crop(box).resize((W,H),Image.LANCZOS)
def b(x,y,w): return (x,y,x+w,int(y+w*H/W))
top=[fr('milburn-vertical',26,b(330,560,470)),fr('ad-vanced-notice-vertical',12,b(150,500,420)),fr('the-patriots-2-vertical',38,b(75,380,420))]
C={'Burnham':(150,270),'Rayner':(150,290),'K':(150,300)}
def row(k): return [Image.open(f'/tmp/rustic/{n}_{k}.png').convert('RGB').crop(b(x,y,780)).resize((W,H),Image.LANCZOS) for n,(x,y) in C.items()]
R=[('The look you miss: Milburn, Ad-Vanced Notice, Patriots 2',top),('Today',row(0)),('1  Same drawing, rougher line and paper',row(1)),('2  1, and calmer eyes, scissor-cut edges',row(2))]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44); g=10; b_=76
S=Image.new('RGB',(3*W+2*g,len(R)*(H+b_)),(250,243,232)); d=ImageDraw.Draw(S); y=0
for t,r in R:
    d.text((18,y+12),t,font=F,fill=(24,20,22)); y+=b_
    for i,im in enumerate(r): S.paste(im,(i*(W+g),y))
    y+=H
S.save('/tmp/rustic/rustic-look-test.jpg',quality=92); print(S.size)
