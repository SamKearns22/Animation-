import sys; import os; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs('/tmp/clipping',exist_ok=True); sys.path[:0]=[H,os.path.join(H,'..','..','..','source')]
import time,traceback, clip_probe as F, cover, world, clipcheck
print('cast',F.WHO)
for s,a,b in F.SHOTS:
    t0=time.time(); im=F.picture(a+.5); im.convert('RGB').resize((540,960)).save(f'/tmp/clipping/{s}.png'); print(s,round(time.time()-t0,2),'s')
for n,f in (('COVER',lambda:cover.cover_faults(F,[.25,.75,1.25,1.75,2.25,2.75,3.25,3.75],pool=False)),('SOLID ROOM',lambda:world.stamp_lines(F,[.5,1.5,2.5,3.5],out='/tmp/clipping/w')),('CLIPCHECK',lambda:clipcheck.run(F))):
    try: r=f()
    except BaseException as e: print(n,'CRASH',repr(e)[:300]); traceback.print_exc(limit=-2); continue
    print('==',n)
    for x in (r if isinstance(r,tuple) else (r,)):
        print('  -',[str(q)[:260] for q in x])
