import pefile, capstone, sys, pickle
DLL="/mnt/games/Launchers/Steam/steamapps/common/BloonsTD6/GameAssembly.dll"
pe=pefile.PE(DLL, fast_load=True)
data=open(DLL,'rb').read()
def off(rva): return pe.get_offset_from_rva(rva)
md=capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64); md.detail=False
def dis(rva, n=400):
    code=data[off(rva):off(rva)+n*8]
    out=[]
    for i in md.disasm(code, 0x180000000+rva):
        out.append(i)
        if i.mnemonic=="int3" and len(out)>3: break
        if len(out)>=n: break
    return out
if __name__=='__main__':
    for i in dis(int(sys.argv[1],16), int(sys.argv[2]) if len(sys.argv)>2 else 400):
        print(hex(i.address), i.mnemonic, i.op_str)
