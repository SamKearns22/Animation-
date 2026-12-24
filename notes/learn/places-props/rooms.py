import sys;sys.path.insert(0,'/home/user/Animation-/source')
import places as PL, body as B, house_look
from PIL import Image
from multiprocessing import Pool
D=PL.parse(open('/home/user/Animation-/story/ready-places.txt').read())
def one(v):
    im=B.canvas((0,0,0));PL.paint_with(im,D,v,B.Cam(1.0),0.0,[],layers=('back','mid','front'))
    im=house_look.apply(im.convert('RGB').resize((1080,1920),Image.LANCZOS)).convert('RGB'); im.save(f'/tmp/pp/room_{v}.png'); return v
if __name__=='__main__':
    V=list(D['views']); print(V)
    with Pool(4) as p: print(p.map(one,V))
    W=720;S=Image.new('RGB',(W*4,2*1280),'white')
    for n,v in enumerate(V[:8]): S.paste(Image.open(f'/tmp/pp/room_{v}.png').resize((W-8,1272),Image.LANCZOS),(n%4*W,n//4*1280))
    S.save('/tmp/pp/rooms.jpg',quality=88)
