import sys,pickle,struct
import os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pemem import *
r=pickle.load(open('out/meta.pkl','rb'))
_tf=int(json.load(open('out/registration.json'))['types_field'],16)
# Il2CppMetadataRegistration: typesCount, types, methodSpecsCount, methodSpecs, fieldOffsetsCount, fieldOffsets
TYPES_PTR=q(_tf+8); FOFF=q(_tf+0x28)
fstart={}
for i,f in enumerate(r['fields']): fstart.setdefault(f['declaring_type'],i)
def type_attrs(ti):
    p=q(TYPES_PTR+8*ti); bits=struct.unpack_from('<I',data,fo(p+8))[0]
    return bits&0xffff, (bits>>16)&0xff
def fields(tdi):
    """[(offset,name,typename,static)] for instance+static fields of type def index"""
    s=fstart.get(tdi); 
    if s is None: return []
    out=[]; arr=q(FOFF+8*tdi); i=s; k=0
    while i<len(r['fields']) and r['fields'][i]['declaring_type']==tdi:
        attrs,_=type_attrs(r['field_types'][i]['type'])
        off=d(arr+4*k) if arr else None
        out.append((off,r['fields'][i]['name'],r['field_types'][i]['name'],bool(attrs&0x10)))
        i+=1;k+=1
    return out
if __name__=='__main__':
    T=r['types']
    for n in sys.argv[1:]:
        for ti,t in enumerate(T):
            if t['name']==n: print(n,t['namespace']); [print('  ',hex(o) if o is not None else o,nm,ty,'STATIC' if st else '') for o,nm,ty,st in fields(ti)]
