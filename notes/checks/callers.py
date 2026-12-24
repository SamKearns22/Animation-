import csv,re,os,glob,collections
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))+'/'
rows=[r for r in csv.reader(open(R+'notes/checks/audit.tsv'),delimiter='\t')][1:]
files={}
for p in glob.glob(R+'source/**/*.py',recursive=True)+glob.glob(R+'.claude/hooks/*')+glob.glob(R+'notes/learn/**/*.py',recursive=True):
  if os.path.isfile(p): files[p[len(R):]]=open(p,errors='replace').read()
idx=collections.defaultdict(lambda: collections.defaultdict(int))
for f,s in files.items():
  s2=re.sub(r'""".*?"""','',s,flags=re.S)
  s2=re.sub(r'(?m)#.*$','',s2)
  for w in re.findall(r'[A-Za-z_]\w+',s2): idx[w][f]+=1
  for w in re.findall(r'def (\w+)',s2): idx[w][f]-=1
films=set()
for f,s in files.items():
  if f.startswith('source/') and re.search(r'^SHOTS\s*=',s,re.M): films.add(f)
out=[]
for r in rows:
  if r[0] not in('shared check','film only','cast sheet','handover','pre-flight','critique','body check','cost','proposal route','watcher','render lock'): continue
  fn=r[1].split('.')[-1].split('(')[0].split()[0]
  u={f:n for f,n in idx[fn].items() if n>0}
  t=[f for f in u if 'kittests' in f]; l=[f for f in u if 'learn/' in f]
  live=[f for f in u if f not in t and f not in l]
  out.append((r[0],r[1],len(live),len(t),','.join(os.path.basename(x) for x in live)[:110],r[4] if len(r)>4 else ''))
for o in out:
  if o[2]==0: print('DEAD?',*o[:2],'tests',o[3],sep='\t')
import json
print(len(out))
