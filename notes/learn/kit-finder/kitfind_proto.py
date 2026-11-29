# PROTOTYPE for measurement only (R16 chat 4): one index over every shared file's defs and MAP lines.
import ast, glob, os, re, math, sys, collections
STOP=set('the a an of to in on and or for with by from is are be as at its it this that one each his her their who what how does run set alone all'.split())
def stem(w):
    for suf in ('ing','ed','es','s'):
        if w.endswith(suf) and len(w)-len(suf)>=4: return w[:-len(suf)]
    return w
def words(t): return [stem(w) for w in re.findall(r'[a-z]{3,}', t.lower().replace('_',' ')) if w not in STOP]
films={os.path.basename(p)[:-3] for p in glob.glob('notes/*.md')}
def is_film(f):
    b=os.path.basename(f)[:-3]
    return any(b==x or b.startswith(x+'_') for x in films)
docs=[]
for f in sorted(x for x in glob.glob('source/*.py') if 'kittests' not in x):
    try: src=open(f).read(); tree=ast.parse(src)
    except Exception: continue
    mod=ast.get_docstring(tree) or ''
    maplines={}
    for line in mod.splitlines():
        m=re.match(r'\s*([A-Za-z_][\w.]*)\s*(\(|\.\.\.|\s{2})',line)
        if m: maplines.setdefault(m.group(1).split('.')[-1].split('(')[0],[]).append(line)
    fw=words(os.path.basename(f)[:-3])
    docs.append((f,0,'(file)',fw*3+words(mod[:600]),is_film(f)))
    for n in ast.walk(tree):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)):
            d=(ast.get_docstring(n) or '')[:400]
            w=words(n.name)*3+fw*2+words(d)+words(' '.join(maplines.get(n.name,[])))
            docs.append((f,n.lineno,n.name,w,is_film(f)))
df=collections.Counter(); [df.update(set(d[3])) for d in docs]; N=len(docs)
def find(q,n=5):
    qw=set(words(q)); out=[]
    for f,ln,name,w,film in docs:
        c=collections.Counter(w); s=sum(math.log(N/df[x])*(1+math.log(c[x])) for x in qw if c[x])
        if film: s*=0.6
        if s: out.append((s,f'{f}:{ln}',name))
    out.sort(reverse=True); return out[:n]
if __name__=='__main__':
    for s,w,name in find(' '.join(sys.argv[1:])): print(f'{s:5.1f} {w} {name}')
