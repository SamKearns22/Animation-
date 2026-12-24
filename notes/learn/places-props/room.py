import os,sys,time;os.environ['PROPSHEET_OFF']='1'
sys.path.insert(0,'/home/user/Animation-/source')
import places as PL, body as B, house_look
from PIL import Image
def draw(desc,view,look=True):
    img=B.canvas((0,0,0));PL.paint_with(img,desc,view,B.Cam(1.0),0.0,[],layers=('back','mid','front'))
    im=img.convert('RGB').resize((1080,1920),Image.LANCZOS)
    return house_look.apply(im).convert('RGB') if look else im
if __name__=='__main__':
    d=PL.parse(open(sys.argv[2]).read()); ims=[]
    for v in sys.argv[3:]:
        t=time.time();ims.append(draw(d,v));print(v,round(time.time()-t,1),'s')
    h=1300;ims=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
    S=Image.new('RGB',(sum(i.width+8 for i in ims),h),'white');x=0
    for i in ims:S.paste(i,(x,0));x+=i.width+8
    S.save(sys.argv[1],quality=90)
