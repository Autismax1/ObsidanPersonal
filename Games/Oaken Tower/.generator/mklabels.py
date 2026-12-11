# Build the Ghidra label file for ApplyLabels.java from oakenTower.exe:
#   F <hex> gml_*            YYC functions (name-table pointer pairs)
#   L <hex> <var>            variable slots ({char* name, int id} pairs in .data, label on the id)
#   F <hex> <builtin>        runtime builtins (lea rcx,"name"; lea rdx,fn pairs)
#   L <hex> rv_<string>      runtime string RValue constants (nearest preceding literal in init code)
# Usage: python3 -I mklabels.py <oakenTower.exe> <out labels.txt>
import struct, re, sys
d = open(sys.argv[1], 'rb').read()
pe = struct.unpack_from('<I', d, 0x3c)[0]; nsec = struct.unpack_from('<H', d, pe+6)[0]; opt = struct.unpack_from('<H', d, pe+20)[0]
base = struct.unpack_from('<Q', d, pe+24+24)[0]; so = pe+24+opt; secs = {}
for i in range(nsec):
    n, vs, va, rs, ro = struct.unpack_from('<8sIIII', d, so+40*i)[:5]; secs[n.rstrip(b'\0').decode()] = (va, ro, rs)
def off(v):
    for va, ro, rs in secs.values():
        if base+va <= v < base+va+rs: return ro+v-base-va
def va_of(o):
    for va, ro, rs in secs.values():
        if ro <= o < ro+rs: return base+va+o-ro
def cstr(v, mx=120):
    o = off(v)
    if o is None: return None
    e = d.find(b'\0', o, o+mx); s = d[o:e]
    return s.decode() if e > o and all(32 <= c < 127 for c in s) else None
out = []
names = {va_of(m.start()): m.group()[:-1].decode() for m in re.finditer(rb'gml_(?:Script|Object|GlobalScript)_[\x21-\x7e]+?\0', d)}
seen = set()
for i in range(0, len(d)-16, 8):
    p = struct.unpack_from('<Q', d, i)[0]
    if p in names:
        nx = struct.unpack_from('<Q', d, i+8)[0]
        if 0x140001000 <= nx < 0x141600000 and nx not in seen: seen.add(nx); out.append('F %x %s' % (nx, names[p]))
dva, dro, drs = secs['.data']
for o in range(dro, dro+drs-12, 8):
    p, vid = struct.unpack_from('<Qi', d, o)
    if 0x141600000 <= p < 0x141b00000 and -1 <= vid < 200000:  # ids are -1 until the runtime fills them
        s = cstr(p, 64)
        if s and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', s): out.append('L %x %s' % (va_of(o+8), s))
tva, tro, trs = secs['.text']; t = d[tro:tro+trs]
leas = []
for m in re.finditer(rb'[\x48\x4c]\x8d[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]', t):
    i = m.start(); v = base+tva+i+7+struct.unpack_from('<i', t, i+3)[0]; reg = (t[i+2] >> 3) & 7
    leas.append((i, v, reg))
rv = set()
for k, (i, v, reg) in enumerate(leas):
    if 0x141ef0000 <= v < 0x142000000 and v not in rv and k:
        pi, pv, _ = leas[k-1]
        if i-pi < 24 and (s := cstr(pv)) is not None:
            rv.add(v); out.append('L %x rv_%s' % (v, re.sub(r'\W', '_', s)[:40]))
    # builtin registration: lea rcx,"name" ; lea rdx,fn
    if reg == 1 and k+1 < len(leas) and leas[k+1][2] == 2 and leas[k+1][0]-i == 7:
        s = cstr(v, 64); fnv = leas[k+1][1]
        if s and re.fullmatch(r'[A-Za-z_@][A-Za-z0-9_@]*', s) and 0x140001000 <= fnv < 0x141600000 and fnv not in seen:
            seen.add(fnv); out.append('F %x %s' % (fnv, s))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
print(sum(l[0] == 'F' for l in out), 'functions,', sum(l[0] == 'L' for l in out), 'labels', file=sys.stderr)
