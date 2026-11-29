import sys; sys.path.insert(0,sys.argv[1]); import kitfind_proto as K
exec(open(sys.argv[1]+'/qs.py').read())
for name,Q in (('first 20',Q1),('held-out 7',Q2)):
    t1=t3=0
    for q,want in Q:
        files=[w.split(':')[0].split('/')[-1] for s,w,_ in K.find(q,5)]
        h1=bool(files) and want in files[0]; h3=any(want in f for f in files[:3]); t1+=h1; t3+=h3
        if not h3: print('  MISS',want,'|',', '.join(files[:3]))
    print(f'{name}: top1 {t1}/{len(Q)}  top3 {t3}/{len(Q)}')
print('index entries',len(K.docs))
