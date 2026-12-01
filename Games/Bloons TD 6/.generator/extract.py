"""Turn GameModelLoader.Set_v_<Type>_Fields machine code into a read recipe."""
import re,pickle,sys
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from x86dis import dis
from pemem import q
import json
STRLITS=json.load(open("out/strlits.json"))
K={0x1c8:'B',0x1d8:'u8',0x1e8:'i8',0x1f8:'ch',0x208:'i16',0x218:'u16',0x228:'I',0x238:'u32',0x248:'i64',0x258:'u64',0x268:'F',0x278:'D',0x288:'dec',0x298:'S'}
MEMOFF=re.compile(r'^(\w+), qword ptr \[(\w+) \+ (0x[0-9a-f]+)\]$')
STORE=re.compile(r'(?:byte|word|dword|qword) ptr \[(\w+) \+ (0x[0-9a-f]+)\], (\w+)$')
def calls_target(i):
    m=re.match(r'^(0x[0-9a-f]+)$',i.op_str); return int(m.group(1),16) if m else None
def extract(rva, setv_addrs):
    ins=dis(rva,8000)
    reads=[]; parent=None; unknown_calls=[]
    n=len(ins)
    for k,i in enumerate(ins):
        if i.mnemonic=='call':
            t=calls_target(i)
            if t in setv_addrs and parent is None and not reads: parent=t
            elif t==0x180003f20:
                # slot helper: ecx=slot set just before
                for j in range(k-1,max(k-4,-1),-1):
                    m=re.match(r'ecx, (0x[0-9a-f]+|\d+)$',ins[j].op_str)
                    if ins[j].mnemonic=='mov' and m: reads.append({'k':K[0x138+int(m.group(1),0)*16],'at':i.address,'idx':k}); break
            continue
        if i.mnemonic!='mov': continue
        m=MEMOFF.match(i.op_str)
        if not m: continue
        off=int(m.group(3),16)
        if off not in K: continue
        reg,base=m.group(1),m.group(2)
        # require: mov x,[base+off+8] and call reg within 3
        ok=False
        for j in range(k+1,min(k+4,n)):
            if ins[j].mnemonic=='call' and ins[j].op_str==reg: ok=True; callk=j; break
        if not ok: continue
        if not any(MEMOFF.match(ins[j].op_str) and MEMOFF.match(ins[j].op_str).group(3)==hex(off+8) for j in range(k+1,callk)): continue
        reads.append({'k':K[off],'at':ins[callk].address,'idx':callk})
    # classify each read: store offset, ref, conditional
    for ri,r in enumerate(reads):
        k=r['idx']; end=reads[ri+1]['idx'] if ri+1<len(reads) else n
        seg=ins[k+1:end]
        if r['k']=='B' and seg and seg[0].mnemonic=='test' and seg[0].op_str=='al, al' and len(seg)>1 and seg[1].mnemonic in('je','jne'):
            tgt=int(seg[1].op_str,16)
            nxt=reads[ri+1]['at'] if ri+1<len(reads) else None
            # find which path reaches next read: if jump target <= nxt and fallthrough has jmp past -> read when jump taken
            fall=[x for x in seg[2:] if x.address<tgt]
            jmp_in_fall=any(x.mnemonic=='jmp' for x in fall)
            taken_reads = jmp_in_fall  # fallthrough skips, jump target leads to read
            jne=seg[1].mnemonic=='jne'
            r['cond']='read_if_true' if (jne==taken_reads) else 'read_if_false'
            continue
        if r['k']=='I':
            if any('rax*8 + 0x20]' in x.op_str for x in seg[:12]): r['ref']=True
        for x in seg:
            m=STORE.search(x.op_str)
            if x.mnemonic in('mov','movss','movsd') and m and m.group(1) not in('rsp','rbp','rdi') :
                r['off']=int(m.group(2),16); r['base']=m.group(1); break
            if x.mnemonic=='call' and calls_target(x) not in (None,0x1803f14b0,0x1803f14d0,0x1803f2380): r.setdefault('calls',[]).append(calls_target(x))
    if not setv_addrs:  # helper mode: flat read list only
        return parent,[[{k:v for k,v in r.items() if k!='idx'} for r in reads]]
    back=[(int(i.op_str,16),i.address) for i in ins if i.mnemonic.startswith('j') and i.op_str.startswith('0x') and int(i.op_str,16)<i.address]
    clean=[{k:v for k,v in r.items() if k not in('idx',)} for r in reads]
    loops=sorted({(s0,e) for s0,e in back if any(s0<=r['at']<=e for r in clean)})
    passes=[[r for r in clean if s0<=r['at']<=e] for s0,e in loops] or [clean]
    assert sum(map(len,passes))==len(clean)
    # reflection-set fields: names from GetField string literals loaded before the first loop
    first=loops[0][0] if loops else 1<<62
    lits=[]
    for i in ins:
        if i.address>=first: break
        mm=re.match(r'^r\w+, qword ptr \[rip \+ (0x[0-9a-f]+)\]$',i.op_str)
        if i.mnemonic=='mov' and mm:
            v=q(i.address+i.size+int(mm.group(1),16))
            if v>>29==5 and v&1: lits.append(STRLITS[(v&0x1fffffff)>>1])
    refl=[x for x in clean if 'cond' not in x and 'off' not in x]
    if refl and len(refl)==len(lits):
        for x,nm in zip(refl,lits): x['fname']=nm
    elif refl: print('refl mismatch',hex(rva),len(refl),lits)
    return parent,passes
if __name__=='__main__':
    addr=pickle.load(open('out/addr.pkl','rb'))
    setv={a for a,v in addr.items() if any('GameModelLoader.Set_v_' in x for x in v)}
    name={a:[x for x in v if 'GameModelLoader.' in x][0].split('.',1)[1] for a,v in addr.items() if a in setv}
    res={}
    for a in sorted(setv):
        p,rs=extract(a-0x180000000,setv)
        res[name[a]]={'parent':name.get(p),'passes':rs,'reads':[x for ps in rs for x in ps],'addr':a}
    pickle.dump(res,open('out/recipes.pkl','wb'))
    import collections
    c=collections.Counter(r['k']+('R' if r.get('ref') else '')+(r.get('cond','')) for v in res.values() for r in v['reads']); print(c)
    print(len(res), sum(1 for v in res.values() if v['parent']))
