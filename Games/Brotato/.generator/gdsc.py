# Minimal Godot 3.x GDScript bytecode (GDSC v13) -> approximate source text.
# shortcut: decodes constants of simple types only (nil/bool/int/float/string/vectors/color); others print as <variant T>.
import struct, sys

TK = ("", "", "", "self", "", "", "in", "==", "!=", "<", "<=", ">", ">=", "and", "or", "not",
      "+", "-", "*", "/", "%", "<<", ">>", "=", "+=", "-=", "*=", "/=", "%=", "<<=", ">>=", "&=", "|=", "^=",
      "&", "|", "^", "~", "if", "elif", "else", "for", "while", "break", "continue", "pass", "return", "match",
      "func", "class", "class_name", "extends", "is", "onready", "tool", "static", "export", "setget", "const", "var",
      "as", "void", "enum", "preload", "assert", "yield", "signal", "breakpoint", "remote", "sync", "master", "slave",
      "puppet", "remotesync", "mastersync", "puppetsync", "[", "]", "{", "}", "(", ")", ",", ";", ".", "?", ":", "$",
      "->", "\n", "PI", "TAU", "_", "INF", "NAN", "<err>", "", "")
TYPES = ("null", "bool", "int", "float", "String", "Vector2", "Rect2", "Vector3", "Transform2D", "Plane", "Quat",
         "AABB", "Basis", "Transform", "Color", "NodePath", "RID", "Object", "Dictionary", "Array", "PoolByteArray",
         "PoolIntArray", "PoolRealArray", "PoolStringArray", "PoolVector2Array", "PoolVector3Array", "PoolColorArray")
FUNCS = ("sin cos tan sinh cosh tanh asin acos atan atan2 sqrt fmod fposmod posmod floor ceil round abs sign pow log exp "
         "is_nan is_inf is_equal_approx is_zero_approx ease decimals step_decimals stepify lerp lerp_angle inverse_lerp "
         "range_lerp smoothstep move_toward dectime randomize randi randf rand_range seed rand_seed deg2rad rad2deg "
         "linear2db db2linear polar2cartesian cartesian2polar wrapi wrapf max min clamp nearest_po2 weakref funcref "
         "convert typeof type_exists char ord str print printt prints printerr printraw print_debug push_error "
         "push_warning var2str str2var var2bytes bytes2var range load inst2dict dict2inst validate_json parse_json "
         "to_json hash Color8 ColorN print_stack get_stack instance_from_id len is_instance_valid deep_equal").split()

def variant(b, o):
    t, = struct.unpack_from("<I", b, o); o += 4
    w64 = t & (1 << 16); t &= 0xFFFF
    if t == 0: return "null", o
    if t == 1: return ("true" if struct.unpack_from("<I", b, o)[0] else "false"), o + 4
    if t == 2:
        return (str(struct.unpack_from("<q", b, o)[0]), o + 8) if w64 else (str(struct.unpack_from("<i", b, o)[0]), o + 4)
    if t == 3:
        return (repr(struct.unpack_from("<d", b, o)[0]), o + 8) if w64 else (repr(round(struct.unpack_from("<f", b, o)[0], 6)), o + 4)
    if t == 4:
        n, = struct.unpack_from("<I", b, o); s = b[o + 4:o + 4 + n].decode("utf8", "replace")
        return repr(s), o + 4 + n + (-n % 4)
    if t in (5, 14, 7):
        k = {5: 2, 7: 3, 14: 4}[t]; v = struct.unpack_from("<%df" % k, b, o)
        return "%s(%s)" % (TYPES[t], ", ".join("%g" % x for x in v)), o + 4 * k
    raise ValueError("variant type %d" % t)

def decode(path):
    b = open(path, "rb").read()
    assert b[:4] == b"GDSC", path
    ver, ni, nc, nl, nt = struct.unpack_from("<5I", b, 4); o = 24
    ids = []
    for _ in range(ni):
        n, = struct.unpack_from("<I", b, o); o += 4
        ids.append(bytes(x ^ 0xB6 for x in b[o:o + n]).rstrip(b"\0").decode("utf8", "replace")); o += n
    consts = []
    for _ in range(nc):
        v, o = variant(b, o); consts.append(v)
    o += nl * 8
    out, indent_next = [], None
    for _ in range(nt):
        if b[o] & 0x80: tok = struct.unpack_from("<I", b, o)[0] & ~0x80; o += 4
        else: tok = b[o]; o += 1
        k, d = tok & 0xFF, tok >> 8
        if k == 1: out.append(ids[d])
        elif k == 2: out.append(consts[d])
        elif k == 4: out.append(TYPES[d])
        elif k == 5: out.append(FUNCS[d] if d < len(FUNCS) else "<func%d>" % d)
        elif k == 89: out.append("\n" + "\t" * d)
        else: out.append(TK[k] if k < len(TK) else "<%d>" % k)
    s = ""
    for t in out:
        if t.startswith("\n"): s = s.rstrip(" ") + t
        elif t in (".", "(", "[", ")", "]", ",", ":") or s.endswith((".", "(", "[", "\t", "\n")) or not s:
            s = s.rstrip(" ") + t if t in (".", ")", "]", ",", ":", "(", "[") and not s.endswith(("\t", "\n")) else s + t
            s += " " if t in (",", ":") else ""
        else: s += " " + t if not s.endswith(" ") else t
    return s

if __name__ == "__main__":
    print(decode(sys.argv[1]))
