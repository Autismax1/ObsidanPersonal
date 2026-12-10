# Map YYC gml_* name strings to function addresses via pointer tables in the PE.
import struct,sys,re,json
d=open(sys.argv[1],'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]; nsec=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
base=struct.unpack_from('<Q',d,pe+24+24)[0]; so=pe+24+opt; secs=[]
for i in range(nsec):
    n,vs,va,rs,ro=struct.unpack_from('<8sIIII',d,so+40*i)[:5]; secs.append((n.rstrip(b'\0').decode(),va,vs,ro,rs))
def off2va(o):
    for n,va,vs,ro,rs in secs:
        if ro<=o<ro+rs: return base+va+o-ro
def va2off(v):
    for n,va,vs,ro,rs in secs:
        if base+va<=v<base+va+rs: return ro+v-base-va
print(secs,hex(base),file=sys.stderr)
names={}
for m in re.finditer(rb'gml_(Script|Object|GlobalScript)_[\x21-\x7e]+?\0',d):
    names[off2va(m.start())]=m.group()[:-1].decode()
out={}
for i in range(0,len(d)-16,8):
    p=struct.unpack_from('<Q',d,i)[0]
    if p in names:
        nxt=struct.unpack_from('<Q',d,i+8)[0]
        out.setdefault(names[p],[]).append((hex(off2va(i)),hex(nxt)))
json.dump(out,open(sys.argv[2],'w'),indent=0)
print(len(names),len(out),file=sys.stderr)
