import sys; sys.path[:0]=['source','notes/learn/body-kit']
import numpy as np, blocks_body as B, blocks_people as BP, blocks_face as BF
for f in ('first_strike','keyboard_karen','brexit-is-done','christmas_preach'): BP.cast(f)
print('who     | W H W/H | eyes from top % | per head width: eye len, eye open, iris diam, en-en, ex-ex | nose w, eye-nose, nose-mouth, mouth-chin | mouth w, ear len | jaw w at mouth')
for w in ('m_average','w_hourglass','may','blair','harry','ron','boy_8','girl_8','boy_15','girl_15'):
    F=B.face_of(B.CAST[w]); P=F.P; W=2*float(F.hw(np.arange(F.y0,90.)).max()); H=F.y1-F.y0; e=P['eyes']['l'] if isinstance(P['eyes'],dict) and 'l' in P['eyes'] else list(P['eyes'].values())[0] if isinstance(P['eyes'],dict) else P['eyes'][0]; up=np.array(e['up'],float); lo=np.array(e['lo'],float); up[:,0]=abs(up[:,0]); a,b=up[:,0].min(),up[:,0].max(); ey=up[[0,-1],1].mean()
    nx=[q for l in P['nose']['lines'] for q in l['p']]; nw=2*max(abs(q[0]) for q in nx); ny=max(q[1] for q in nx); m=np.array(P['mouth']['ot'],float); ear=np.array(P['ear']['shape'],float)
    print('%-10s| %d %d %.2f | %.0f | %.3f %.3f %.3f %.3f %.3f | %.3f %.3f %.3f %.3f | %.3f %.3f | %.2f'%(w,W,H,H/W,100*(ey-F.y0)/H,(b-a)/W,(lo[:,1].max()-up[:,1].min())/W,2*e['iris'][2]/W,2*a/W,2*b/W,nw/W,(ny-ey)/W,(P['mouth_y']-ny)/W,(F.y1-P['mouth_y'])/W,np.ptp(m[:,0])/W,np.ptp(ear[:,1])/W,2*float(F.hw(P['mouth_y']))/W))
