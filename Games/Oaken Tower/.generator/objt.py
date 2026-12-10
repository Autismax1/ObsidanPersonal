# List GameMaker object names by index from data.win OBJT chunk.
import struct,sys
d=open(sys.argv[1],'rb').read()
p=8
while p<len(d):
    n=d[p:p+4]; sz=struct.unpack_from('<I',d,p+4)[0]
    if n==b'OBJT':
        c=struct.unpack_from('<I',d,p+8)[0]
        for i in range(c):
            o=struct.unpack_from('<I',d,p+12+4*i)[0]; so=struct.unpack_from('<I',d,o)[0]
            e=d.index(b'\0',so); print(i,d[so:e].decode())
        break
    p+=8+sz
