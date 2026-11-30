# Minimal Godot 3 text-resource (.tres) loader: resolves ExtResource/SubResource into nested dicts.
# shortcut: only handles the value types Brotato weapon data uses (numbers, strings, bools, arrays, refs).
import re, os
ROOT = None
_cache = {}

def _tok(s):
    return re.findall(r'"(?:[^"\\]|\\.)*"|ExtResource\( \d+ \)|SubResource\( \d+ \)|[-\d.e]+|true|false|null|\[|\]|,|[A-Za-z_][\w]*\([^)]*\)|\{[^}]*\}', s)

def _val(toks, i, ext, sub):
    t = toks[i]
    if t == '[':
        out = []; i += 1
        while toks[i] != ']':
            if toks[i] == ',': i += 1; continue
            v, i = _val(toks, i, ext, sub); out.append(v)
        return out, i + 1
    if t.startswith('"'): return t[1:-1], i + 1
    if t.startswith('ExtResource'): return ext(int(t[12:-2])), i + 1
    if t.startswith('SubResource'): return sub(int(t[12:-2])), i + 1
    if t in ('true', 'false'): return t == 'true', i + 1
    if t == 'null': return None, i + 1
    try: return (float(t) if any(c in t for c in '.e') else int(t)), i + 1
    except ValueError: return t, i + 1

def load(path):
    if path.startswith('res://'): path = os.path.join(ROOT, path[6:])
    if path in _cache: return _cache[path]
    if not path.endswith('.tres'): return {'_path': path}
    text = open(path).read()
    exts = {int(m.group(2)): m.group(1) for m in re.finditer(r'\[ext_resource path="([^"]+)" type="[^"]*" id=(\d+)\]', text)}
    blocks = re.split(r'^\[(sub_resource [^\]]*|resource)\]\s*$', text, flags=re.M)
    raw = {}
    for head, body in zip(blocks[1::2], blocks[2::2]):
        key = 'main' if head == 'resource' else int(re.search(r'id=(\d+)', head).group(1))
        raw[key] = body
    subs = {}
    def ext(n):
        p = exts[n]
        return {'_script': os.path.basename(p)} if p.endswith('.gd') else load(p)
    def sub(n):
        if n not in subs: subs[n] = parse(raw[n])
        return subs[n]
    def parse(body):
        d = {}
        for m in re.finditer(r'^(\w+) = (.*)$', body, re.M):
            toks = _tok(m.group(2))
            if toks: d[m.group(1)], _ = _val(toks, 0, ext, sub)
        if isinstance(d.get('script'), dict): d['_script'] = d['script']['_script']
        return d
    res = parse(raw.get('main', '')); res['_path'] = path
    _cache[path] = res
    return res
