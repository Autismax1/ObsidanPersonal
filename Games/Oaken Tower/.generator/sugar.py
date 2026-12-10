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
