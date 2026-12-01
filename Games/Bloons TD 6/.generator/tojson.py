import sys,pickle,json,struct
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import fields, r as META
rec=pickle.load(open('out/recipes.pkl','rb'))
m,types=pickle.load(open('out/decoded.pkl','rb'))
T=META['types']
byname={}
for i,t in enumerate(T): byname.setdefault(t['name'],[]).append(i)
# per recipe: (pass,k) -> field name
names={}; bad=[]
for fn,v in rec.items():
    cls=fn[6:-7]
    offs={r['off'] for r in v['reads'] if 'off' in r}
    cands=[]
    for ti in byname.get(cls,[]):
        fl=[f for f in fields(ti) if not f[3]]
        fo={f[0] for f in fl}
        cands.append((len(offs-fo),ti,fl))
    if not cands: bad.append(('notype',cls)); continue
    cands.sort(key=lambda x:x[0]); miss,ti,fl=cands[0]
    if miss: bad.append(('offmiss',cls,miss))
    fl=sorted(fl,key=lambda f:f[0]); byoff={f[0]:f for f in fl}
    mp={}; lastoff=-1
    for pi,ps in enumerate(v['passes']):
        pend=False
        for k,rd in enumerate(ps):
            if 'cond' in rd: continue
            if 'fname' in rd:
                f=next((x for x in fl if x[1]==rd['fname']),(lastoff,rd['fname']))
            elif 'off' in rd and rd['off'] in byoff: f=byoff[rd['off']]
            else:
                nxt=[f for f in fl if f[0]>lastoff and f[1] not in mp.values()]
                if not nxt: bad.append(('noname',cls,k)); continue
                f=nxt[0]
            mp[(cls,rd.get('off'),pi,k)]=f[1]; lastoff=f[0]
    names[cls]=mp
print('issues',len(bad),bad[:15])
def conv(i,depth=0,seen=None):
    o=m[i]
    if o is None: return None
    if '_prim' in o: return o['_prim']
    if '_items' in o: return [ref(x) for x in o['_items']]
    if '_dict' in o: return {k:(ref(x) if isinstance(x,int) and types[i] not in('Dict<string,float>',) and not isinstance(x,float) else x) for k,x in o['_dict'].items()}
    out={'$type':types[i]}
    for key,val in o.items():
        if key=='_c': continue
        nm=names.get(key[0],{}).get(key, f'{key[0]}_{key[3]}')
        out[nm]=ref(val[1]) if isinstance(val,tuple) and val and val[0]=='ref' else val
    return out
memo={}
def ref(i):
    if i==0: return None
    return {'$ref':i}
flat={i:conv(i) for i in range(1,len(m))}
json.dump(flat,open('out/flat.json','w'))
root=struct.unpack('<i',open('out/sim_model.bin','rb').read()[-4:])[0]
print('root',root, list(flat[root].items())[:30])
