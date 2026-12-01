"""Decode BTD6 sim_model using recipes from GameModelLoader."""
import struct,pickle,sys
class R:
    def __init__(s,b): s.b=b; s.p=0
    def I(s): v=struct.unpack_from('<i',s.b,s.p)[0]; s.p+=4; return v
    def F(s): v=struct.unpack_from('<f',s.b,s.p)[0]; s.p+=4; return v
    def B(s): v=s.b[s.p]; s.p+=1; assert v in(0,1),('bool',s.p,v); return bool(v)
    def u16(s): v=struct.unpack_from('<H',s.b,s.p)[0]; s.p+=2; return v
    def S(s):
        n=0;sh=0
        while True:
            c=s.b[s.p]; s.p+=1; n|=(c&0x7f)<<sh; sh+=7
            if c<0x80: break
        v=s.b[s.p:s.p+n].decode('utf-8'); s.p+=n; return v
def nstr(r):
    return None if r.B() else r.S()
ELEM={'Int32':lambda r:r.I(),'Single':lambda r:r.F(),'String':nstr,'Vector3':lambda r:(r.F(),r.F(),r.F()),
 'Bounds':lambda r:(r.I(),r.I()),'TargetType':lambda r:(r.S(),r.B()),'TowerTypeImmunity':lambda r:(r.S(),r.I()),
 'Keyframe':lambda r:tuple(r.F() for _ in range(6)),'PrefabReference':lambda r:r.S(),'SpriteReference':lambda r:r.S(),
 'AudioClipReference':lambda r:r.S(),'TowerSet':lambda r:r.I(),'AreaType':lambda r:r.I()}
LAST=[]
def decode(path,recipes,ops,trace=False):
    r=R(open(path,'rb').read())
    total=r.I(); m=[None]*total; types=[None]*total; mi=1
    def new(o,t):
        nonlocal mi; m[mi]=o; types[mi]=t; mi+=1
    for op in ops:
        if op[0]=='create_records':
            for _ in range(r.I()): new({},None)
        elif op[0]=='create_sized':  # arrays, lists (capacity) and dictionaries
            for _ in range(r.I()): n=r.I(); new({'_len':n,'_items':[None]*n},'collection')
        elif op[0]=='link':
            for _ in range(r.I()):
                a=m[r.I()]; a['_items']=[r.I() for _ in range(a['_len'])]
        elif op[0]=='link_dict':
            for _ in range(r.I()):
                a=m[r.I()]; a.pop('_items',None); a['_dict']={r.S():r.I() for _ in range(r.I())}
        elif op[1].startswith('Read_a_'):
            el=ELEM[op[1][7:-6]]
            for _ in range(r.I()):
                n=r.I(); new({'_prim':[el(r) for _ in range(n)]},op[1][7:-6]+'[]')
        elif op[1]=='Read_l_Single_List':
            for _ in range(r.I()):
                n=r.I(); new({'_prim':[r.F() for _ in range(n)]},'List<float>')
        elif op[1]=='Read_String_v_Single_Dictionary':
            for _ in range(r.I()):
                n=r.I(); new({'_dict':{nstr(r):r.F() for _ in range(n)}},'Dict<string,float>')
        elif op[1]=='Read_String_v_String_Dictionary':
            for _ in range(r.I()):
                n=r.I(); new({'_dict':{nstr(r):nstr(r) for _ in range(n)}},'Dict<string,string>')
        elif op[1].startswith('Set_v_'):
            start=r.I(); cnt=r.I()
            tname=op[1][6:-7]
            chain=[]; n=op[1]
            while n: chain.append(n); n=recipes[n]['parent']
            for i in range(start,start+cnt): types[i]=tname
            for n in reversed(chain):
              for pi,rec in enumerate(recipes[n]['passes']):
                LAST.append((op[1],n,start,cnt,r.p))
                for i in range(start,start+cnt):
                    o=m[i]; pend=None
                    for k,rd in enumerate(rec):
                        if pend is not None:
                            skip=pend; pend=None
                            if skip: continue
                        kind=rd['k']
                        v=getattr(r,kind)()
                        if 'cond' in rd:
                            pend = (rd['cond']=='read_if_true') != v  # skip next read?
                            o.setdefault('_c',[]).append((n,k,v)); continue
                        key=(n[6:-7], rd.get('off'), pi, k)
                        if rd.get('ref'): assert 0<=v<total,('badref',n,k,v,r.p)
                        o[key]=('ref',v) if rd.get('ref') else v
        else: raise Exception(op)
        if trace: print(op, r.p)
    return r,m,types,mi,total
if __name__=='__main__':
    recipes=pickle.load(open('out/recipes.pkl','rb')); ops=pickle.load(open('out/loadops.pkl','rb'))
    try:
        r,m,types,mi,total=decode('out/sim_model.bin',recipes,ops)
        print('end',r.p,len(r.b),'records',mi,total)
        assert r.p==len(r.b)-4 and mi==total, 'decoder out of sync'
        pickle.dump((m,types),open('out/decoded.pkl','wb'))
    except Exception as e:
        import traceback; traceback.print_exc()
