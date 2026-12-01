import re,pickle,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from extract import extract
addr=pickle.load(open('out/addr.pkl','rb'))
lines=open('out/load_annot.asm').read().splitlines()
# generic helpers (Create_Records<T>, CreateArraySet<T>, LinkArray<T> ...) have no metadata address: classify by reads
SIG={('I',):'create_records',('I','I'):'create_sized',('I','I','I'):'link',('I','I','I','S','I'):'link_dict'}
G={}
calls=collections.Counter(int(m.group(1),16) for l in lines for m in [re.search(r'call (0x[0-9a-f]+)   ; \?$',l)] if m)
for a,n in calls.items():
    if n<2 and a not in G:
        pass
    try:
        _,passes=extract(a-0x180000000,set())
    except Exception:
        continue
    sig=tuple(r['k'] for p in passes for r in p)
    if sig in SIG: G[a]=SIG[sig]
print('helpers',{hex(a):k for a,k in G.items()})
ops=[]
for l in lines:
    m=re.search(r'call (0x[0-9a-f]+)',l)
    if not m: continue
    a=int(m.group(1),16)
    if a in G: ops.append((G[a],))
    else:
        n=[x for x in addr.get(a,[]) if x.startswith('GameModelLoader.')]
        if n:
            n=n[0].split('.',1)[1]
            if n.startswith('Set_v_') or n.startswith('Read_'): ops.append(('call',n))
pickle.dump(ops,open('out/loadops.pkl','wb'))
import collections; print(collections.Counter(o[0] if o[0]!='call' else o[1][:6] for o in ops)); print(ops[:5], ops[-5:])
