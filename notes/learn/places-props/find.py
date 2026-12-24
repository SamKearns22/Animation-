import sys,json,time;sys.path.insert(0,'/home/user/Animation-/source')
import wikifetch as W
W.GAP=15.0
time.sleep(200)
Q={'radiator':'panel radiator wall room','filing cabinet':'filing cabinet office steel','plant':'potted plant indoor','clock':'wall clock office','pendant lamp':'pendant lamp ceiling shade'}
out={}
for k,q in Q.items():
    try:
        for n in range(5):
            try: out[k]=[str(r) for r in W.search(q,8)]; break
            except Exception:
                if n==4: raise
                time.sleep(300)
    except Exception as e: out[k]=['ERR '+str(e)]; time.sleep(240)
    json.dump(out,open('/tmp/pp/found.json','w'),indent=1)
