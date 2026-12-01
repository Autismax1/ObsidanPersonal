import pefile,struct
DLL="/mnt/games/Launchers/Steam/steamapps/common/BloonsTD6/GameAssembly.dll"
pe=pefile.PE(DLL, fast_load=True); data=open(DLL,'rb').read(); BASE=0x180000000
def fo(va): return pe.get_offset_from_rva(va-BASE)
def q(va): return struct.unpack_from('<Q',data,fo(va))[0]
def d(va): return struct.unpack_from('<i',data,fo(va))[0]
