# Write one note per enemy into Enemies/, their pictures into Images/, and the comparison note Reference/Enemies.md.
# usage (from the Brotato folder): python3 -I .generator/enemy_layout.py <unpacked Brotato.pck> .
import io, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enemy_data import rows
from PIL import Image

REF = 50  # curse and evolution used for the stored variant values
ZONES = {"crash_zone": ("Crash Zone", "Base game", "brotato/base-game"),
         "abyss": ("Abyss", "Abyssal Terrors", "brotato/dlc/abyssal-terrors"),
         "jungle": ("Jungle", "Primal Dread", "brotato/dlc/primal-dread")}
LOOT = {"looter", "evil_mob", "looting_pig", "harpymimus_looter"}
CLASH = {"bat", "dino_egg", "tentacle"}  # item notes already use these names
VAULT = "Games/Brotato"

def rnd(x): return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))  # GDScript round()

# Boost percents (HP, damage, speed), as in curse_scene_effect_behavior.tscn and evolution_scene_effect_behavior.gd
def curse_pct(c): return 150 + min(c, 300) * 2, 25, 15
def sqrt_boost(lo, hi, e): return int(rnd(lo + (hi - lo) * math.sqrt((min(max(abs(e), 1), 100) - 1) / 99)))
def meca_pct(e): return 50 + int(min(e, 300)) * 2, sqrt_boost(25, 50, e), sqrt_boost(5, 25, e)
def mutant_pct(e):
    return 25 + int(rnd(min(e, 300) * 2.4)), int(rnd(15 + 65 * (min(max(abs(e), 1), 150) - 1) / 149)), sqrt_boost(5, 25, e)

assert curse_pct(50) == (250, 25, 15) and meca_pct(50) == (150, 43, 19) and mutant_pct(50) == (145, 36, 19)
STRENGTHS = [10, 25, 50, 75, 100, 150, 300]

def num(x): return int(x) if float(x).is_integer() else round(x, 2)
def growth(base, per): return "%s +%s/wave" % (num(base), num(per)) if per else str(num(base))

def note_name(r):
    n = r["enemy_id"].replace("_", " ").title()
    if r["enemy_id"] == "evil_mob": n += " (%s)" % ZONES[r["zone"]][0]
    if r["enemy_id"] in CLASH: n += " (enemy)"
    return n

def kind(r):
    if r["enemy_id"] in LOOT: return "Loot alien"
    if r["enemy_id"] == "brachiosaurus_foot": return "Boss part"
    return {"basic": "Regular", "elites": "Elite", "bosses": "Boss"}[r["kind"]]

def appears(r):
    fw = r["first_wave"]
    if not fw: return None, None, "spawned by other enemies only" if kind(r) == "Regular" else None
    d0 = min([w for w, d in fw if d == 0], default=None)
    w, d = min(map(tuple, fw))
    txt = "wave %d" % w if d0 == w else ("wave %d" % d0 if d0 else "never on Danger 0") + " · Danger %d+: wave %d" % (d, w)
    return d0, w, txt

def export(pck, res, out):
    imp = open(os.path.join(pck, res[6:] + ".import")).read()
    stex = re.search(r'path="res://([^"]+\.stex)"', imp).group(1)
    raw = open(os.path.join(pck, stex), "rb").read()
    assert raw[:4] == b"GDST" and raw[32:36] == b"RIFF", "unexpected texture format: " + stex
    Image.open(io.BytesIO(raw[32:])).save(out)

def evo_sides(r):
    """Which evolved versions this enemy can have."""
    if kind(r) == "Loot alien": return []
    if r["kind"] == "elites" and r["zone"] == "jungle": return r.get("_evo_sides", [])
    return ["meca", "mutant"]

def hp_at(r, w): return int(r["hp"] + r["hp_wave"] * (w - 1))
def dmg_at(r, w): return r["dmg"] + r["dmg_wave"] * (w - 1)

def frontmatter(r, name, imgs):
    zone, dlc, tag = ZONES[r["zone"]]
    d0, dany, _ = appears(r)
    shot = r["shots"][0] if r["shots"] else None
    h20, d20 = hp_at(r, 20), dmg_at(r, 20)
    cursable = r["can_be_cursed"] and kind(r) == "Regular"
    evolvable = bool(evo_sides(r))
    c, m, u = curse_pct(REF), meca_pct(REF), mutant_pct(REF)
    fm = [("zone", zone), ("dlc", dlc), ("type", kind(r)), ("first_wave", d0), ("first_wave_any_danger", dany),
          ("hp", r["hp"]), ("hp_per_wave", num(r["hp_wave"])), ("damage", r["dmg"]), ("damage_per_wave", num(r["dmg_wave"])),
          ("projectile_damage", shot and shot["damage"]), ("projectile_damage_per_wave", shot and num(shot["per_wave"])),
          ("speed", r["speed"]), ("speed_random", r["speed_rand"]), ("armor", r["armor"]), ("armor_per_wave", num(r["armor_wave"])),
          ("knockback_resist", rnd(r["knockback_res"] * 100)), ("materials", r["value"]),
          ("can_be_cursed", cursable), ("can_evolve", evolvable), ("only_evolved", bool(r.get("_only_evolved"))),
          ("hp_wave_20", h20), ("damage_wave_20", rnd(d20)),
          ("hp_wave_20_cursed", rnd(h20 * (1 + c[0] / 100)) if cursable else None),
          ("hp_wave_20_meca", rnd(h20 * (1 + m[0] / 100)) if "meca" in evo_sides(r) else None),
          ("hp_wave_20_mutant", rnd(h20 * (1 + u[0] / 100)) if "mutant" in evo_sides(r) else None),
          ("image", "%s/Images/%s" % (VAULT, imgs[0]))]
    def y(v):
        if v is None: return ""
        if isinstance(v, bool): return " true" if v else " false"
        if isinstance(v, str): return ' "%s"' % v
        return " %s" % v
    return ["---", "tags:", "  - brotato/enemy", "  - " + tag] + ["%s:%s" % (k, y(v)) for k, v in fm] + ["---"]

def body(r, name, imgs):
    zone, dlc, _ = ZONES[r["zone"]]
    k = kind(r); _, _, app = appears(r)
    L = ["# %s" % name, "", "[[Brotato]] › [[Enemies]] · %s · %s · %s" % (k, zone, dlc), ""]
    # pictures: normal (blue), meca (orange), mutant (purple)
    first = ("Normal", imgs[0], "blue")
    if r.get("_only_evolved"):
        side = "Meca" if "meca" in r["_evo_sides"] else "Mutant"
        first = (side, imgs[0], {"Meca": "orange", "Mutant": "purple"}[side])
    cols = [first] + [(t, i, c) for t, i, c in (("Meca", imgs[1], "orange"), ("Mutant", imgs[2], "purple")) if i]
    L += ["%% col-start %%"]
    for t, i, c in cols:
        L += ["%%%% col-break:%d,b:%s-soft,sb:1,bc:%s %%%%" % (100 // len(cols), c, c), "**%s**" % t, "![[%s|200]]" % i]
    L += ["%% col-end %%", ""]
    facts = ["**HP** %s" % growth(r["hp"], r["hp_wave"]),
             "**Contact damage** %s" % growth(r["dmg"], r["dmg_wave"])]
    if r["shots"]:
        seen = []
        for s in r["shots"]:
            t = growth(s["damage"], s["per_wave"]) + (" ×%d" % s["projectiles"] if s["projectiles"] > 1 else "")
            if t not in seen: seen.append(t)
        facts.append("**Projectile damage** " + " · ".join(seen))
    facts += ["**Speed** %d%s" % (r["speed"], " ±%d" % r["speed_rand"] if r["speed_rand"] else ""),
              "**Armor** %s" % growth(r["armor"], r["armor_wave"]),
              "**Knockback resist** %d%%" % rnd(r["knockback_res"] * 100),
              "**Materials** %d" % r["value"]]
    if app: facts.append("**Appears** " + app)
    L += ["> [!summary] At a glance"] + ["> - " + f for f in facts] + ["", "^glance", ""]
    L += ["`+x/wave` = gained every wave after wave 1. Values are before [[Danger Levels|danger]], endless, co-op and item effects. Projectile damage gets the same boosts as contact damage.", ""]
    L += ["## By wave", "| Wave | 1 | 5 | 10 | 15 | 20 |", "|---|---|---|---|---|---|"]
    waves = [1, 5, 10, 15, 20]
    L.append("| HP | " + " | ".join(str(hp_at(r, w)) for w in waves) + " |")
    L.append("| Contact damage | " + " | ".join(str(rnd(dmg_at(r, w))) for w in waves) + " |")
    if r["armor_wave"]: L.append("| Armor | " + " | ".join(str(rnd(r["armor"] + r["armor_wave"] * (w - 1))) for w in waves) + " |")
    if k in ("Elite", "Boss", "Boss part"):
        L += ["", "Elites and bosses get `×0.5` HP up to wave 8, and `×0.75` HP and `−25%` damage on waves 9–12; the table shows the uncut values."]
    L += [""]
    # variants
    if k == "Loot alien":
        L += ["## Variants", "Loot aliens are never cursed, meca or mutant ([[Enemy Variants]]).", ""]
        return L
    cursable = r["can_be_cursed"] and k == "Regular"
    L += ["## Variants at wave 20", "How variants happen and stack: [[Enemy Variants]].", ""]
    h20, d20 = hp_at(r, 20), dmg_at(r, 20)
    blocks = []
    if cursable:
        blocks.append(("Cursed", "pink", curse_pct, "curse"))
    blocks += [(t.title(), c, f, "evolution") for t, c, f in (("meca", "orange", meca_pct), ("mutant", "purple", mutant_pct)) if t in evo_sides(r)]
    if not blocks:
        L += ["Never cursed or evolved.", ""]
    L += ["%% col-start %%"] if blocks else []
    for t, c, f, stat in blocks:
        L += ["%%%% col-break:%d,b:%s-soft,sb:1,bc:%s %%%%" % (100 // len(blocks), c, c), "**%s** (by %s)" % (t, stat), "",
              "| %s | HP | Damage | Speed |" % stat.title(), "|---|---|---|---|"]
        for s in (25, 50, 100):
            p = f(s)
            L.append("| %d | %d | %d | %d |" % (s, rnd(h20 * (1 + p[0] / 100)), rnd(d20 * (1 + p[1] / 100)), rnd(r["speed"] * (1 + p[2] / 100))))
    L += ["%% col-end %%", ""] if blocks else []
    notes = []
    if not cursable and k == "Regular":
        notes.append("**Can't be cursed.**")
    if k in ("Elite", "Boss"):
        notes.append("%ss are never cursed." % k + (" An evolved %s skips the early-wave HP and damage cut ([[Enemy Variants#Evolved elites and bosses]])." % k.lower() if evo_sides(r) else ""))
    if r.get("_only_evolved"):
        notes.append("**Only appears as its %s version**: never a normal elite, only swapped in when the elite evolution roll (4× the evolution chance) succeeds ([[Evolved Enemies]])." % " or ".join(r["_evo_sides"]))
    elif r.get("_evo_sides"):
        notes.append("Has its own %s version, swapped in at 4× the evolution chance ([[Evolved Enemies]]). The normal version never evolves." % " and ".join(r["_evo_sides"]))
    elif k == "Elite" and r["zone"] == "jungle":
        notes.append("Has no meca or mutant version, so it never evolves: Jungle elites only evolve by being swapped ([[Evolved Enemies]]).")
    if cursable:
        notes.append("Cursed and evolved at once keeps the **cursed** stats ([[Enemy Variants#Cursed and evolved at once]]).")
    L += ["- " + n for n in notes] + ([""] if notes else [])
    return L

INDEX = '''---
tags:
  - brotato/reference
  - brotato/enemy
zone: All
enemy_type: Regular
wave: 20
strength: "50"
sort_by: HP
---
# Enemies

[[Brotato]] › Enemies · how variants work: [[Enemy Variants]] · [[Cursed Enemies]] · [[Evolved Enemies]]

> [!summary] %(n)d enemies, one note each
> Pick a zone, type and wave below; the table recalculates. **Strength** is your curse for the cursed column and your evolution for meca and mutant.
> Values are before [[Danger Levels|danger]], endless, co-op and item effects. Elite and boss HP / damage include their early-wave cut; evolved ones skip it ([[Enemy Variants#Evolved elites and bosses]]).
> Sortable table of every stored property: [[Enemies.base|Base]] at the bottom.

^glance

**Zone** `INPUT[inlineSelect(option(All), option(Crash Zone), option(Abyss), option(Jungle)):zone]` · **Type** `INPUT[inlineSelect(option(All), option(Regular), option(Elite), option(Boss), option(Boss part), option(Loot alien)):enemy_type]` · **Sort by** `INPUT[inlineSelect(option(HP), option(Damage), option(Speed), option(First wave), option(Name)):sort_by]`
**Wave** `INPUT[slider(minValue(1), maxValue(20), addLabels):wave]` `VIEW[{wave}]` · **Strength** `INPUT[inlineSelect(%(opts)s):strength]`

```dataview
TABLE WITHOUT ID
  embed(link(image, "60")) AS " ",
  file.link AS Enemy, zone AS Zone, type AS Type,
  default(first_wave, "–") AS "First wave",
  choice(only_evolved, "–", round(floor(hp + hp_per_wave * (this.wave - 1)) * choice(type = "Elite" OR type = "Boss" OR type = "Boss part", choice(this.wave <= 8, 0.5, choice(this.wave <= 12, 0.75, 1)), 1))) AS "HP",
  choice(can_be_cursed, round(floor(hp + hp_per_wave * (this.wave - 1)) * (1 + (150 + 2 * min(number(this.strength), 300)) / 100)), "–") AS "HP cursed",
  choice(can_evolve, round(floor(hp + hp_per_wave * (this.wave - 1)) * (1 + (50 + 2 * min(number(this.strength), 300)) / 100)), "–") AS "HP meca",
  choice(can_evolve, round(floor(hp + hp_per_wave * (this.wave - 1)) * (1 + (25 + round(2.4 * min(number(this.strength), 300))) / 100)), "–") AS "HP mutant",
  choice(only_evolved, "–", round((damage + damage_per_wave * (this.wave - 1)) * choice((type = "Elite" OR type = "Boss" OR type = "Boss part") AND this.wave <= 12, 0.75, 1))) AS "Damage",
  choice(can_be_cursed, round((damage + damage_per_wave * (this.wave - 1)) * 1.25), "–") AS "Dmg cursed",
  choice(can_evolve, round((damage + damage_per_wave * (this.wave - 1)) * (1 + %(meca_dmg)s / 100)), "–") AS "Dmg meca",
  choice(can_evolve, round((damage + damage_per_wave * (this.wave - 1)) * (1 + round(15 + 65 * (min(number(this.strength), 150) - 1) / 149) / 100)), "–") AS "Dmg mutant",
  choice(projectile_damage, round(projectile_damage + projectile_damage_per_wave * (this.wave - 1)), "–") AS "Projectile",
  speed AS Speed, armor + armor_per_wave * (this.wave - 1) AS Armor, knockback_resist + "%%" AS "Knockback resist", materials AS Materials
FROM "Games/Brotato/Enemies"
WHERE (this.zone = "All" OR zone = this.zone) AND (this.enemy_type = "All" OR type = this.enemy_type)
SORT choice(this.sort_by = "Name", file.name, choice(this.sort_by = "First wave", default(first_wave, 99), choice(this.sort_by = "Speed", 0 - speed, choice(this.sort_by = "Damage", 0 - (damage + damage_per_wave * (this.wave - 1)), 0 - (hp + hp_per_wave * (this.wave - 1)))))) ASC
```

- *Projectile* = the first projectile attack; enemies with several attacks list all of them in their note.
- *HP* / *Damage* `–` = a Jungle elite that only appears as its meca or mutant version.
- *First wave* = first wave on Danger 0; enemies that come earlier on higher danger say so in their note. `–` = elite, boss, or only spawned by other enemies.
- Meca damage and all variant speed follow a square-root curve, so the strength choice is a fixed list ([[Enemy Variants#Stats by strength]]).

![[Enemies.base]]

## Source
Generated by `.generator/enemy_layout.py` from the game's enemy scenes and stat files ([[About Brotato]]). Checked in the code only.
'''

BASE = '''filters:
  and:
    - file.inFolder("Games/Brotato/Enemies")
properties:
%(props)s
views:
  - type: table
    name: All
    order:
      - file.name
%(order)s
    sort:
      - property: note.hp_wave_20
        direction: DESC
'''

def main(pck, out):
    data = [r for r in rows(pck) if r["enemy_id"] and r["enemy_id"] != "velociraptor++"]  # velociraptor++ is in no wave
    groups = {}
    for r in data:  # Jungle elites come as several scenes (neutral / meca / mutant) with the same stats
        groups.setdefault((r["zone"], r["enemy_id"]), []).append(r)
    by, skins = {}, {}
    for k, g in groups.items():
        skin = {"meca": g[0]["skin_meca"], "mutant": g[0]["skin_mutant"]}
        normal = next((x["sprite"] for x in g if x["sprite"] not in skin.values()), g[0]["sprite"])
        r = dict(g[0], sprite=normal)
        if len(g) > 1 or r["kind"] == "elites" and (r["is_meca"] or r["is_mutant"] or "_neutral" in r["file"]):
            # an elite scene is only evolved when swapped in: show only the sides that have a scene
            sides = [x for x in ("meca", "mutant") if any(y["is_" + x] for y in g)]
            skin = {x: (skin[x] if x in sides else None) for x in skin}
            r["_evo_sides"] = sides
            r["_only_evolved"] = not any(not (y["is_meca"] or y["is_mutant"]) for y in g)
        elif r["kind"] == "elites" and r["zone"] == "jungle":
            skin = {"meca": None, "mutant": None}  # Jungle elites without a meca / mutant scene never evolve
        by[k], skins[k] = r, skin
    os.makedirs(os.path.join(out, "Enemies"), exist_ok=True)
    os.makedirs(os.path.join(out, "Images"), exist_ok=True)
    for k, r in sorted(by.items()):
        name = note_name(r)
        imgs = ["Brotato Enemy %s.png" % name]
        if r.get("_only_evolved"):  # never seen with its plain sprite: show the evolved look instead
            r["sprite"] = skins[k]["meca"] or skins[k]["mutant"]
        export(pck, r["sprite"], os.path.join(out, "Images", imgs[0]))
        for side in ("meca", "mutant"):
            res = skins[k][side]
            if res and res != r["sprite"]:
                imgs.append("Brotato Enemy %s %s.png" % (name, side.title()))
                export(pck, res, os.path.join(out, "Images", imgs[-1]))
            else:
                imgs.append(None)
        lines = frontmatter(r, name, imgs) + [""] + body(r, name, imgs) + ["## Source", "Generated by `.generator/enemy_layout.py` from the game files ([[About Brotato]]). Checked in the code only.", ""]
        open(os.path.join(out, "Enemies", name + ".md"), "w").write("\n".join(lines))
    meca_dmg = str(meca_pct(STRENGTHS[-1])[1])
    for s in reversed(STRENGTHS[:-1]):  # nested choice(): Dataview has no sqrt
        meca_dmg = "choice(number(this.strength) = %d, %d, %s)" % (s, meca_pct(s)[1], meca_dmg)
    opts = ", ".join("option(%d)" % s for s in STRENGTHS)
    open(os.path.join(out, "Reference", "Enemies.md"), "w").write(INDEX % {"n": len(by), "opts": opts, "meca_dmg": meca_dmg})
    cols = ["zone", "type", "first_wave", "first_wave_any_danger", "hp", "hp_per_wave", "damage", "damage_per_wave", "projectile_damage",
            "projectile_damage_per_wave", "speed", "speed_random", "armor", "armor_per_wave", "knockback_resist", "materials", "can_be_cursed", "can_evolve", "only_evolved",
            "hp_wave_20", "hp_wave_20_cursed", "hp_wave_20_meca", "hp_wave_20_mutant", "damage_wave_20"]
    label = lambda c: c.replace("_", " ").capitalize().replace("Hp", "HP").replace(" hp ", " HP ") + (" (strength %d)" % REF if c.startswith("hp_wave_20_") else "")
    props = "\n".join("  note.%s:\n    displayName: %s" % (c, label(c)) for c in cols)
    order = "\n".join("      - " + c for c in cols)
    open(os.path.join(out, "Enemies.base"), "w").write(BASE % {"props": props, "order": order})
    print(len(by), "enemies")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
