# mean per-drawing change inside boxes on the clean 1080 video, 12 drawings a second
import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
V='/home/user/Animation-/source/data/dumbsday-final4-clean.mp4'
def grab(a,b,fps=12,w=540,h=960):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a+0.05),'-to',str(b-0.05),'-i',V,'-vf',f'fps={fps},scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(np.int16)
S=dict(thor=(12.25,20.41),cyclops=(20.42,24.33),reed=(24.34,31.33),Dmid=(31.34,46.9),L7=(46.92,52.4),samw=(52.42,57.83),D=(57.84,62.83),L10=(62.84,68.33),Dclose=(68.34,72.4),L1=(0,6.5),D1=(6.5,12.2))
with ThreadPoolExecutor(4) as ex: fr=dict(zip(S,ex.map(lambda k:grab(*S[k]),S)))
for k,f in fr.items():
    d=np.abs(np.diff(f,axis=0))>12
    whole=d.mean((1,2))
    print(k,len(f),'drawings; share of picture changing per drawing: median %.3f%%, max %.2f%%; drawings with <0.1%% changing: %d%%'%(100*np.median(whole),100*whole.max(),100*(whole<0.001).mean()))
np.savez_compressed('fr.npz',**{k:v.astype(np.uint8) for k,v in fr.items()})
