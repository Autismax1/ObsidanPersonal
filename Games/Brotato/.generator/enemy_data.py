# Extract every enemy scene's stats from an unpacked Brotato.pck into JSON.
# Used by enemy_layout.py; alone: python3 -I enemy_data.py <unpacked Brotato.pck> > enemies.json
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tres
from tres import _tok, _val

ROOT = None
_scenes = {}

def res_path(p): return os.path.join(ROOT, p[6:]) if p.startswith("res://") else p

def scene(path):
    """Parse a .tscn into {node_path: {props}}, merged over its inherited scene."""
    path = res_path(path)
    if path in _scenes: return _scenes[path]
    text = open(path).read()
    exts = {int(m.group(2)): m.group(1) for m in re.finditer(r'\[ext_resource path="([^"]+)" type="[^"]*" id=(\d+)\]', text)}
    parts = re.split(r'^\[((?:sub_resource|node) [^\n]*)\]\s*$', text, flags=re.M)
    subs_raw, nodes, root_parent = {}, [], None
    for head, body in zip(parts[1::2], parts[2::2]):
        if head.startswith("sub_resource"): subs_raw[int(re.search(r'id=(\d+)', head).group(1))] = body
        else: nodes.append((head, body))
    subs = {}
    def ext(n):
        p = exts[n]
        return {"_script": p} if p.endswith(".gd") else (tres.load(p) if p.endswith(".tres") else {"_scene": p})
    def sub(n):
        if n not in subs: subs[n] = parse(subs_raw[n])
        return subs[n]
    def parse(body):
        d = {}
        for m in re.finditer(r'^([\w/]+) = (.*)$', body, re.M):
            toks = _tok(m.group(2))
            if toks:
                try: d[m.group(1)], _ = _val(toks, 0, ext, sub)
                except Exception: pass
        return d
    out = {}
    for head, body in nodes:
        name = re.search(r'name="([^"]+)"', head).group(1)
        par = re.search(r'parent="([^"]*)"', head)
        key = "." if not par else (name if par.group(1) == "." else par.group(1) + "/" + name)
        inst = re.search(r'instance=ExtResource\( (\d+) \)', head)
        if inst and key == ".":
            out = {k: dict(v) for k, v in scene(exts[int(inst.group(1))]).items()}
        out.setdefault(key, {}).update(parse(body))
    _scenes[path] = out
    return out

def first_waves():
    first = {}
    for zone in sorted(os.listdir(os.path.join(ROOT, "zones"))):
        zd = os.path.join(ROOT, "zones", zone)
        if not os.path.isdir(zd): continue
        for folder in os.listdir(zd):
            fp = os.path.join(zd, folder)
            if not os.path.isdir(fp): continue
            for f in os.listdir(fp):
                if "group" not in f: continue
                try: g = tres.load(os.path.join(fp, f))
                except FileNotFoundError: continue  # shortcut: a few groups point at units missing from the pck
                w = int(folder) if folder.isdigit() else max(1, g.get("min_wave", 0))
                for u in g.get("wave_units_data") or []:
                    sc = ((u or {}).get("unit_scene") or {}).get("_path", "")
                    if sc: first.setdefault("res://" + os.path.relpath(sc, ROOT), []).append([w, g.get("min_difficulty", 0)])
    return first

def tex(v): return v.get("_scene") if isinstance(v, dict) else None

def sprite(s):
    """The enemy's body texture: Animation/Sprite, else any other textured node (e.g. a boss foot)."""
    for k in ["Animation/Sprite"] + sorted(s):
        t = tex(s.get(k, {}).get("texture"))
        if t and t.endswith(".png"): return t
    return None

def rows(root):
    global ROOT
    ROOT = tres.ROOT = root
    fw = first_waves()
    out = []
    for r, _, fs in os.walk(os.path.join(ROOT, "entities/units/enemies")):
        for f in sorted(fs):
            if not f.endswith(".tscn"): continue
            p = os.path.join(r, f); s = scene(p); root = s.get(".", {})
            if not root.get("enemy_id") and "stats" not in root: continue
            st = root.get("stats") or {}
            rel = os.path.relpath(p, ROOT)
            shots = []
            for k, v in s.items():
                scr = (v.get("script") or {}).get("_script", "") if isinstance(v.get("script"), dict) else ""
                if "shooting_attack_behavior" in scr:
                    shots.append({"node": k, "damage": v.get("damage", 1), "per_wave": v.get("damage_increase_each_wave", 1.0),
                                  "projectiles": v.get("number_projectiles", 1), "cooldown": v.get("cooldown", 60.0)})
            out.append({
                "file": rel, "enemy_id": root.get("enemy_id", ""), "zone": rel.split("/")[3], "kind": (rel.split("/") + ["", ""])[4],
                "hp": st.get("health"), "hp_wave": st.get("health_increase_each_wave"),
                "dmg": st.get("damage"), "dmg_wave": st.get("damage_increase_each_wave"),
                "speed": st.get("speed"), "speed_rand": st.get("speed_randomization"),
                "armor": st.get("armor", 0), "armor_wave": st.get("armor_increase_each_wave", 0.0),
                "value": st.get("value"), "knockback_res": st.get("knockback_resistance"),
                "drop": st.get("base_drop_chance"), "item_drop": st.get("item_drop_chance"),
                "can_be_cursed": root.get("can_be_cursed", True), "is_loot": root.get("is_loot", False),
                "is_meca": root.get("_is_meca", False), "is_mutant": root.get("_is_mutant", False),
                "is_elite": root.get("is_elite", False), "stats_file": os.path.relpath(st.get("_path", ""), ROOT) if st.get("_path") else "embedded",
                "first_wave": fw.get("res://" + rel), "shots": shots,
                "sprite": sprite(s), "skin_meca": tex(root.get("evolution_meca")), "skin_mutant": tex(root.get("evolution_mutant")),
            })
    return out

if __name__ == "__main__":
    json.dump(rows(sys.argv[1]), sys.stdout, indent=1)
