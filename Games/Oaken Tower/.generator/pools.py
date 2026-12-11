# Shop pools per pack: parses the Ghidra pseudocode of init_itemPools (dec.sh + annot.py + sugar.py first).
# usage: pools.py <data.win>  -> writes pools.json next to this script (read by items.py)
# Object refs become stack slots, arrays are built from puStack argument lists, 5-arg calls = struct(common, rare, epic, legendary).
import re,json,os,sys,struct
d=open(sys.argv[1],'rb').read(); p=8
while d[p:p+4]!=b'OBJT': p+=8+struct.unpack_from('<I',d,p+4)[0]
def oname(i):
    o=struct.unpack_from('<I',d,p+12+4*i)[0]; so=struct.unpack_from('<I',d,o)[0]; return d[so:d.index(b'\0',so)].decode()
objs=[{'name':oname(i)} for i in range(struct.unpack_from('<I',d,p+8)[0])]
W=os.environ.get('OAKEN_WORK',os.path.expanduser('~/tools/oaken-work'))
L=open(W+'/decomp/gml_Script_init_itemPools.d.c').read().splitlines()
var2pool={}
for l in L[:45]:
    m=re.search(r'(\w+)(?:\[0\])? = GLOBAL\.(itemPool\w+);',l)
    if m: var2pool[m.group(1)]=m.group(2)
slot={}; pu={}; last=None; lastval=None; pools={}
for l in L:
    m=re.search(r'uStack_a18 = 0x10000000000([0-9a-f]{4});',l)
    if m: last=('obj',int(m.group(1),16)); continue
    m=re.search(r'uVar1 = FUN_14006c7a0\(\S+?,(0x[0-9a-f]+|\d+)(?:,1)?\)',l)
    if m: last=('obj',int(m.group(1),0)); continue
    m=re.search(r'FUN_14006c7f0\(((?:au|u)Stack_\w+?)(\[0\])?,(&uStack_a18|uVar1)\)',l)
    if m:
        v=last if m.group(3)=='&uStack_a18' else (lastval if lastval else last)
        slot[m.group(1)]=v
        if m.group(1) in var2pool and m.group(3)=='uVar1' and lastval and lastval[0]=='struct':
            pools[var2pool[m.group(1)]]=lastval[1]
        lastval=None; continue
    m=re.search(r'(puStack_[0-9a-f]+) = (auStack_\w+);',l)
    if m: pu[int(m.group(1)[8:],16)]=slot.get(m.group(2)); continue
    m=re.search(r'uVar1 = FUN_140f94520\(param_1,param_2,&\w+,(\w+),.+?,&puStack_([0-9a-f]+)\)',l)
    if m:
        n=int(m.group(1),0); base_=int(m.group(2),16)
        args=[pu.get(base_-8*i) for i in range(n)]
        if n==5 and all(a and a[0]=='arr' for a in args[1:5]):   # arg0 = struct constructor, then 4 rarity arrays
            lastval=('struct',{r:[objs[i]['name'] for i in a[1]] for r,a in zip(['common','rare','epic','legendary'],args[1:5])})
        else:
            lastval=('arr',[a[1] for a in args if a and a[0]=='obj'])
        continue
pools={k[8:]:{r:[o[:-4] if o.endswith('Shop') else o for o in v] for r,v in x.items()} for k,x in pools.items()}  # obj_xShop spawns obj_x
assert len(pools)==16 and all(len(v)==4 for v in pools.values()), pools.keys()
json.dump(pools,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pools.json'),'w'),indent=1)
for p,v in pools.items(): print(p,{k:len(x) for k,x in v.items()})
