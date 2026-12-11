# Shrink YYC pseudocode: drop refcount noise, name global/self variable access.
import re,sys
for p in sys.argv[1:]:
    out=[]
    for l in open(p):
        if re.search(r'yy_free\(|& 0x46U\) != 0\) \{$|^\s*\}$|uStack_\w+ = 0xffffff;|= 0;$|^\s*undefined|^\s*(u?int|char|byte|double|longlong|ulonglong|bool) \w+;',l) : continue
        l=re.sub(r'\(\w+ \*\)\(\*\*\(code \*\*\)\(\*DAT_141ba3b50 \+ 8\)\)\(DAT_141ba3b50,v_(\w+)\)',r'GLOBAL.\1',l)
        l=re.sub(r'\(\*\*\(code \*\*\)\(\*DAT_141ba3b50 \+ 8\)\)\(DAT_141ba3b50,v_(\w+)\)',r'GLOBAL.\1',l)
        l=re.sub(r'CONCAT44\(\w+,v_(\w+)\)',r'@\1',l)
        out.append(l)
    open(p.replace('.c','.s.c'),'w').writelines(out)
# second pass (*.s.c -> *.d.c): name RValue helpers, drop stack-frame and refcount lines
H={'FUN_14006cbd0':'RV_MUL','FUN_140071050':'RV_ADD','FUN_14006c610':'RV_ASSIGN','FUN_14006c440':'RV_COPY','FUN_140fba670':'RV_CMP'}
for p in sys.argv[1:]:
    p=p.replace('.c','.s.c'); out=[]
    for l in open(p):
        if re.search(r'FUN_140f917e0|FUN_140f91730|uStack_38 = |FUN_14006c4e0|& 0x46U\) [!=]= 0\)|^\s*(else )?\{?\s*$',l): continue
        for k,v in H.items(): l=l.replace(k,v)
        l=re.sub(r'\(\*\*\(code \*\*\)\(\*param_1 \+ 8\)\)\(param_1,v_(\w+)\)',r'self.\1',l)
        l=re.sub(r'\(\*\*\(code \*\*\)\(\*param_1 \+ 0x10\)\)\(param_1,v_(\w+)\)',r'&self.\1',l)
        out.append(l)
    open(p.replace('.s.c','.d.c'),'w').writelines(out)
