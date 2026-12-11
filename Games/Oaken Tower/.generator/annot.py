# Annotate DAT_ addresses in decompiled C with their double / string value (YYC RValue constants).
import os; W=os.environ.get('OAKEN_WORK',os.path.expanduser('~/tools/oaken-work'))
import re,struct,sys
d=open(W+'/oakenTower.exe','rb').read()
base=0x140000000; secs=[(0x1000,1024,23077376),(23085056,23078400,4801536),(27889664,27879936,1015296)]
def off(v):
    for va,ro,rs in secs:
        if base+va<=v<base+va+rs: return ro+v-base-va
def val(a):
    o=off(a)
    if o is None: return None
    q=struct.unpack_from('<Q',d,o)[0]; f=struct.unpack_from('<d',d,o)[0]
    if 0x141000000<q<0x141a00000:
        so=off(q); e=d.find(b'\0',so,so+80)
        if e>so: 
            s=d[so:e]
            if all(32<=c<127 for c in s): return '"%s"'%s.decode()
    if f==f and abs(f)<1e9 and (f==0 or abs(f)>1e-6): return repr(f)
    return None
for p in sys.argv[1:]:
    t=open(p).read()
    t=re.sub(r'(_?DAT_|uRam0*)(14[0-9a-f]{7})\b',lambda m:m.group(0)+('/*%s*/'%v if (v:=val(int(m.group(2),16))) else ''),t)
    open(p,'w').write(t)
# second pass: runtime string constants and hex-encoded doubles
import json
rv={int(k,16):v for k,v in json.load(open(W+'/rvmap.json')).items()}
def dbl(m):
    q=int(m.group(1),16); f=struct.unpack('<d',struct.pack('<Q',q))[0]
    return m.group(0)+('/*%g*/'%f if q>=0x3f00000000000000 and f==f and abs(f)<1e8 else '')
for p in sys.argv[1:]:
    t=open(p).read()
    t=re.sub(r'(?<![0-9a-fA-F])(?:_?DAT_|uRam0*)(14[0-9a-f]{7})\b(?!/\*)',lambda m:m.group(0)+('/*"%s"*/'%rv[int(m.group(1),16)] if int(m.group(1),16) in rv else ''),t)
    t=re.sub(r'0x([0-9a-f]{16})\b(?!/\*)',dbl,t)
    open(p,'w').write(t)
