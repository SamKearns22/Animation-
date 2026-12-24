import os,sys,time,re;os.environ['PROPSHEET_OFF']='1'
sys.path.insert(0,'/home/user/Animation-/source');os.chdir('/home/user/Animation-')
import film_plan as FP, house_look
from PIL import Image
def stills(places,ts,plan=None):
    F=FP.Film('engine-proof',places=places,plan=plan); out=[]
    for t in ts:
        a=time.time();im=F.paint(F.state(t),t).convert('RGB').resize((1080,1920),Image.LANCZOS);out.append(house_look.apply(im).convert('RGB'));print(t,round(time.time()-a,1))
    return out
