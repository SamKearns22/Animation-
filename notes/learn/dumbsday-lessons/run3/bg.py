import numpy as np
z=np.load('fr.npz')
# boxes at 540x960 of silent people behind the speaker in the close-ups (heads+chest)
B={'thor':{'cyclops':(0,60,110,330),'shangchi':(430,60,540,330)},'reed':{'yelena':(180,100,300,380),'shangchi':(0,50,85,400)},
   'samw':{'thor':(0,0,160,300),'shangchi':(200,0,350,170),'yelena':(400,0,540,300)},'cyclops':{'nightcrawler head':(225,820,390,960)}}
for s,d in B.items():
    f=z[s].astype(np.int16)
    for n,(x0,y0,x1,y1) in d.items():
        c=f[:,y0:y1,x0:x1]; m=(np.abs(np.diff(c,axis=0))>12).mean((1,2))
        print(s,n,'still drawings (under 0.2%% of the box changes): %d%% of %d; total drift first-to-last %.1f%%'%(100*(m<.002).mean(),len(m),100*(np.abs(c[-1]-c[0])>12).mean()))
