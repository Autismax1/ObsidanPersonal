# Map runtime-initialised RValue string constants (addr in .data/.bss) -> nearest preceding string literal in init code.
import os; W=os.environ.get('OAKEN_WORK',os.path.expanduser('~/tools/oaken-work'))
import struct,re,json
d=open(W+'/oakenTower.exe','rb').read()
base=0x140000000; tva,tro,trs=0x1000,1024,23077376; rva,rro,rrs=23085056,23078400,4801536
t=d[tro:tro+trs]
def cstr(v):
    o=v-base-rva+rro
    if not (rro<=o<rro+rrs): return None
    e=d.find(b'\0',o,o+200); s=d[o:e]
    return s.decode() if e>o and all(32<=c<127 for c in s) else None
lastlea={}  # position -> string
leas=[]
for m in re.finditer(rb'[\x48\x4c]\x8d[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]',t):
    i=m.start(); v=base+tva+i+7+struct.unpack_from('<i',t,i+3)[0]
    s=cstr(v)
    if s is not None: leas.append((i,s))
import bisect
pos=[p for p,_ in leas]
res={}
for m in re.finditer(rb'[\x48\x4c]\x8d[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]',t):
    i=m.start(); v=base+tva+i+7+struct.unpack_from('<i',t,i+3)[0]
    if not (0x141ef0000<=v<0x142000000): continue
    k=bisect.bisect_left(pos,i)-1
    if k>=0 and i-pos[k]<24 and v not in res: res[v]=leas[k][1]
json.dump({hex(k):v for k,v in res.items()},open(W+'/rvmap.json','w'))
print(len(res), res.get(0x141f10b50))
