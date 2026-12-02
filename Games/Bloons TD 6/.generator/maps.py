"""Write one note per Bloons TD 6 map (Maps/), the index BTD6 Maps.md + BTD6 Maps.base, and the map pictures.

usage: python3 -I maps.py <BloonsTD6 game folder> <out/english.txt> <vault "Bloons TD 6" folder> <game version>
Sources: MapDetails (game_data bundle: difficulty, water flag, theme, picture), each map's scene bundle
(placement areas, track nodes, splitters, removables, scripted map events), the English text table (names).
"""
import collections
import glob
import math
import os
import re
import sys

import UnityPy

GAME, ENGLISH, OUT, VERSION = sys.argv[1:5]
AA = os.path.join(GAME, 'BloonsTD6_Data/StreamingAssets/aa/StandaloneWindows64/Full')
MONO = glob.glob(os.path.join(AA, '*_monoscripts_*.bundle'))[0]
DIFF = ['Beginner', 'Intermediate', 'Advanced', 'Expert']  # Assets.Scripts.Data.MapSets.MapDifficulty
THEME = ['Grass', 'Dark grass', 'City', 'Dirt', 'Water', 'Snow', 'Mountain/cave']  # MapTheme
TRACK, WATER, LAND, UNPLACEABLE = 0, 1, 2, 3  # Assets.Scripts.Models.Map.AreaType (no ice/shallow areas on any map)
RED_SPEED = 25  # Red Bloon speed in the model (Bloons.md)

names = {}
for k, v in re.findall(r'<T id="([^"]*)">(.*?)</T>', open(ENGLISH, encoding='utf-8').read(), re.S):
    names.setdefault(k, v)


def fmt(n):
    return f'{n:,.0f}'


def camel(s):
    return re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', s)


def object_name(menu, go):
    """Removable's menu name, else its object name without Removable/Unplaceable and position suffixes (TL, 3, B)."""
    n = camel(re.sub(r'(?i)remov(e)?able|unplaceable|[_-]', ' ', menu or go))
    n = re.sub(r'(\s*\(\d+\)|\s*\d+|\s+[A-Z]{1,2})+$', '', n.strip())
    return re.sub(r'\s+', ' ', n).strip() or 'Object'


# ---------- geometry ----------
def qrot(q, v):
    x, y, z, w = q.x, q.y, q.z, q.w
    vx, vy, vz = v
    # v + 2w(q×v) + 2 q×(q×v)
    cx, cy, cz = y * vz - z * vy, z * vx - x * vz, x * vy - y * vx
    cx2, cy2, cz2 = y * cz - z * cy, z * cx - x * cz, x * cy - y * cx
    return vx + 2 * (w * cx + cx2), vy + 2 * (w * cy + cy2), vz + 2 * (w * cz + cz2)


def to_world(tr, p):
    """Apply a Transform and all its parents to a local point; returns (x, z)."""
    while tr is not None:
        s, r, t = tr.m_LocalScale, tr.m_LocalRotation, tr.m_LocalPosition
        p = qrot(r, (p[0] * s.x, p[1] * s.y, p[2] * s.z))
        p = (p[0] + t.x, p[1] + t.y, p[2] + t.z)
        tr = tr.m_Father.read() if tr.m_Father and tr.m_Father.path_id else None
    return p


def active(tr):
    while tr is not None:
        if not tr.m_GameObject.read().m_IsActive:
            return False
        tr = tr.m_Father.read() if tr.m_Father and tr.m_Father.path_id else None
    return True


def inside(poly, x, y):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        (xi, yi), (xj, yj) = poly[i], poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def plen(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def catmull(pts, n=20):
    if len(pts) < 3:
        return pts
    p = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p[i][d] + (-p[i - 1][d] + p[i + 1][d]) * t
                                    + (2 * p[i - 1][d] - 5 * p[i][d] + 4 * p[i + 1][d] - p[i + 2][d]) * t * t
                                    + (-p[i - 1][d] + 3 * p[i][d] - 3 * p[i + 1][d] + p[i + 2][d]) * t ** 3) for d in (0, 1)))
    return out + [pts[-1]]


def bezier(pts, n=20):
    if (len(pts) - 1) % 3:  # not anchor-handle-handle-anchor: fall back to straight lines
        return pts
    out = []
    for i in range(0, len(pts) - 1, 3):
        a, b, c, d = pts[i:i + 4]
        for k in range(n):
            t = k / n
            u = 1 - t
            out.append(tuple(u ** 3 * a[j] + 3 * u * u * t * b[j] + 3 * u * t * t * c[j] + t ** 3 * d[j] for j in (0, 1)))
    return out + [pts[-1]]


# self-checks for the helpers above
assert object_name('', 'Mushroom_TR') == 'Mushroom' and object_name('', 'UnplaceableTrees7') == 'Trees' and object_name('', 'RemovableOre3') == 'Ore' and object_name('Palm Trees', 'x') == 'Palm Trees'
assert abs(plen(bezier([(0, 0), (1, 0), (2, 0), (3, 0)])) - 3) < 1e-9 and abs(plen(catmull([(0, 0), (1, 0), (2, 0)])) - 2) < 1e-9
assert inside([(0, 0), (2, 0), (2, 2), (0, 2)], 1, 1) and not inside([(0, 0), (2, 0), (2, 2), (0, 2)], 3, 1)


# ---------- one map scene ----------
def read_scene(mid):
    path = glob.glob(os.path.join(AA, f'map_{mid.lower().replace("#", "-")}_scenes_all_*.bundle'))
    if not path:
        return None
    env = UnityPy.load(path[0], MONO)
    comps = []  # (class, gameobject name, path_id, typetree, transform, active)
    by_go = collections.defaultdict(list)
    for o in env.objects:
        if o.type.name != 'MonoBehaviour':
            continue
        d = o.read()
        try:
            cls = d.m_Script.read().m_ClassName
        except Exception:
            continue
        if not d.m_GameObject.path_id:  # assets such as fonts
            continue
        go = d.m_GameObject.read()
        tr = next((c.component.read() for c in go.m_Component if c.component.type.name == 'Transform'), None)
        c = (cls, go.m_Name, o.path_id, o.read_typetree(), tr, bool(d.m_Enabled) and active(tr))
        comps.append(c)
        by_go[go.m_Name].append(c)
    return comps, by_go


def analyse(mid):
    sc = read_scene(mid)
    if sc is None:
        return None
    comps, by_go = sc
    cls = collections.defaultdict(list)
    pid = {}
    for c in comps:
        cls[c[0]].append(c)
        pid[c[2]] = c
    r = {}

    # --- placement areas, sampled on a 1-unit grid. The visible map size isn't in the data, so sizes are
    # absolute (game units², all areas incl. any off-screen). Track/unplaceable areas cover water under them
    # (Tinkerton's pond is "UnplaceWater"); water on a land platform counts as water (Sanctuary).
    polys = []
    for c, go, _, t, tr, act in cls['Area']:
        if not act or t['isDisabled']:
            continue
        for p in t['polygons']:
            pts = [to_world(tr, (q['x'], q['y'], q['z'])) for q in p['points']]
            pts = [(x, z) for x, _, z in pts]
            polys.append((t['type'], t['isBlocker'], pts, (min(x for x, _ in pts), max(x for x, _ in pts), min(y for _, y in pts), max(y for _, y in pts))))

    def area(want, block):
        sel = [q for q in polys if want(q)]
        if not sel:
            return 0
        n = 0
        for x in range(math.floor(min(q[3][0] for q in sel)), math.ceil(max(q[3][1] for q in sel))):
            for y in range(math.floor(min(q[3][2] for q in sel)), math.ceil(max(q[3][3] for q in sel))):
                px, py = x + .5, y + .5
                hit = lambda q: q[3][0] <= px <= q[3][1] and q[3][2] <= py <= q[3][3] and inside(q[2], px, py)
                if any(hit(q) for q in sel) and not any(hit(q) for q in polys if block(q)):
                    n += 1
        return n

    # ground outside every area: BaseArea's type (Lotus Island: water), else land
    r['ground'] = next((c[3]['type'] for c in cls['BaseArea'] if c[5]), LAND)
    r['land'] = area(lambda q: q[0] == LAND, lambda q: q[0] in (TRACK, UNPLACEABLE, WATER))
    r['water'] = area(lambda q: q[0] == WATER, lambda q: q[0] in (TRACK, UNPLACEABLE))
    r['land'] = r['land'] if r['land'] >= 50 else 0  # slivers between overlapping areas
    r['water'] = r['water'] if r['water'] >= 50 else 0
    r['water_hidden'] = r['water'] == 0 and any(c[3]['type'] == WATER for c in cls['Area'])  # under obstacles or only later
    r['blocker_area'] = area(lambda q: q[1], lambda q: False)
    r['blockers'] = sum(1 for c in cls['Area'] if c[5] and c[3]['isBlocker'] and not c[3]['isDisabled'])

    # --- track: nodes are the Path object's children
    lines = {c[4].object_reader.path_id: c[0] for k in ('PolyLineNodes', 'CurvedLineNodes', 'BezierLineNodes') for c in cls[k]}
    paths = {}

    def nodes(holder):
        """Track points under a *LineNodes holder; a child holding its own *LineNodes is a nested curve group (Scrapyard)."""
        pts = []
        for ch in holder.m_Children:
            if ch.path_id in lines:
                pts += nodes(ch.read())
            else:
                x, _, z = to_world(ch.read(), (0, 0, 0))
                pts.append((x, z))
        k = lines.get(holder.object_reader.path_id)
        return catmull(pts) if k == 'CurvedLineNodes' else bezier(pts) if k == 'BezierLineNodes' else pts

    for c, go, p, t, tr, act in cls['Path']:
        # the nodes sit under the object holding the *LineNodes component: the Path itself or a child of it (Ascent)
        holder = tr if tr.object_reader.path_id in lines else next((ch.read() for ch in tr.m_Children if ch.path_id in lines), tr)
        line = nodes(holder)
        paths[p] = dict(go=go, len=plen(line), active=act and t['isActive'], hidden=t['isHidden'],
                        exit=t['exitSplitter']['m_PathID'])
    splitters = {c[2]: c for k, v in cls.items() if k.endswith('Splitter') for c in v}
    boss, moab = set(), set()
    for p, (k, go, _, t, tr, act) in splitters.items():
        ids = [x['m_PathID'] for x in t.get('paths', [])]
        for i, tag in zip(ids, t.get('tagOnlyPath', [])):
            if tag == 'Boss':
                boss.add(i)
        for i, m in zip(ids, t.get('moabOnlyPath', [])):
            if m:
                moab.add(i)
        if t.get('overrideBossPath', {}).get('m_PathID'):
            boss.add(t['overrideBossPath']['m_PathID'])
    targets = {x['m_PathID'] for c in splitters.values() for x in c[3].get('paths', [])}
    starts = []
    for c in cls['PathSpawner']:
        s = splitters.get(c[3]['forwardSplitter']['m_PathID'])
        if s and c[5]:
            starts += [x['m_PathID'] for x in s[3]['paths']]
    if not starts:
        starts = [p for p in paths if p not in targets]
    starts = list(dict.fromkeys(p for p in starts if p in paths))

    def routes(p, seen=()):
        if p in seen or len(seen) > 12:
            return [0]
        nxt = splitters.get(paths[p]['exit'])
        ids = [x['m_PathID'] for x in nxt[3]['paths'] if x['m_PathID'] in paths] if nxt else []
        if not ids:
            return [paths[p]['len']]
        return [paths[p]['len'] + x for i in ids for x in routes(i, seen + (p,))]

    normal = [p for p in starts if paths[p]['active'] and p not in boss and p not in moab and not paths[p]['hidden']]
    lens = sorted(round(x) for p in normal for x in routes(p))
    r['tracks'] = len(normal)
    r['lengths'] = lens
    r['boss_path'] = bool(boss & set(paths))
    r['moab_path'] = bool(moab & set(paths))
    r['late_paths'] = sum(1 for p in paths.values() if not p['active'])

    # --- removables
    rem = collections.OrderedDict()
    for k in ('Removeable', 'RoundRemoveable', 'CustomMushroomGrottoRemoveable'):
        for c, go, _, t, tr, act in cls[k]:
            if not t['removealCost']:  # easter-egg popups, not real removables
                continue
            name = object_name(t['menuName'], go)
            extra = ''
            if k == 'RoundRemoveable':
                extra = f'takes {t["durationRounds"]} rounds, pays ${fmt(t["cashReward"])}'
            key = (name, t['removealCost'], bool(t['isActive'] and act), extra)
            rem[key] = rem.get(key, 0) + 1
    r['removables'] = [dict(name=k[0], cost=k[1], start=k[2], extra=k[3], n=n) for k, n in rem.items()]
    regen = []
    for c, go, _, t, tr, act in cls['RegenRemovable']:
        f = pid.get(t['costFormula']['m_PathID'])
        label = names.get(t['popupTextLocKey'], camel(go)).replace('${0}', '').strip()
        if f:
            ft = f[3]
            cost = f'${fmt(ft["baseCost"])}'
            if ft['costIncrease'] < 99999:
                cost += f', +${fmt(ft["costIncrease"])} every {ft["roundsBetweenIncreases"]} rounds from round {ft["firstRoundForIncrease"]}'
        else:
            cost = 'free'
        regen.append(f'{label}: {cost}, comes back after use')
    r['regen'] = list(dict.fromkeys(regen))

    # --- mechanics, only what the scene data states
    m = []
    for c in cls['AlternateRoundSplitter']:
        n = c[3]['roundsPerPath'] or 1
        m.append(f'Bloons switch between {len(c[3]["paths"])} routes every {"round" if n == 1 else f"{n} rounds"}.')
    if cls['AlternateRoundMultiPathSplitter']:
        m.append('Rounds alternate between sets of entrances.')
    if cls['AlternateBloonSplitter']:
        m.append('Bloons are split between paths as they spawn.')
    if cls['RulePrimeNumberRound']:
        m.append('Prime-numbered rounds use a different route.')
    if r['moab_path']:
        m.append('MOAB-class bloons take their own route.')
    if r['boss_path'] or cls['RuleBossBloon']:
        m.append('Bosses take their own route.')
    if r['late_paths']:
        m.append(f'{r["late_paths"]} track section(s) start closed and open during the game.')
    inv = [c[3] for c in cls['PathPointInfo'] if c[3]['bloonsInvulnerable'] or c[3]['moabsInvulnerable']]
    fast = sorted({c[3]['bloonSpeedMultiplier'] for c in cls['PathPointInfo'] if c[3]['bloonSpeedMultiplier'] != 1})
    if inv:
        m.append(f'Bloons can\'t be hit on parts of the track ({len(inv)} track points, e.g. tunnels or covers).')
    if fast:
        m.append('Bloons move ' + ' / '.join(f'×{x:g}' for x in fast) + ' speed on parts of the track.')
    leaks = sum(1 for c in cls['LeakPoint'] if c[5])
    if leaks > 1:
        m.append(f'{leaks} exits.')
    buffs = collections.defaultdict(set)
    for k, fn in (('RangeAreaBuff', lambda t: f'+{t["multiplier"]:.0%} range'), ('DamageAreaBuff', lambda t: f'+{t["increase"]:g} damage'),
                  ('PierceAreaBuff', lambda t: f'+{t["pierce"]:g} pierce'), ('RateAreaBuff', lambda t: f'attack cooldown ×{t["multiplier"]:.2g}'),
                  ('PriceAreaBuff', lambda t: f'price −{t["multiplier"]:.0%}'), ('CamoDetectAreaBuff', lambda t: 'camo detection'),
                  ('AbilityCooldownAreaBuff', lambda t: f'ability recharge ×{t["multiplier"]:g}'), ('HeroXpAreaBuff', lambda t: f'hero XP ×{t["multiplier"]:g}'),
                  ('DamageTypeAreaBuff', lambda t: f'damage type {t["damageType"]}')):
        for c in cls[k]:
            buffs[c[3]['filterInTowerSets'] or 'all towers'].add(fn(c[3]))
    for who, b in buffs.items():
        m.append(f'Buff zones ({"heroes" if who == "Hero" else who}): ' + ', '.join(sorted(b)) + '.')
    for c in cls['ApplyTowerFreeze']:
        t = c[3]
        m.append(f'Every {t["stunFrequencyRounds"]} rounds all towers freeze for {t["stunDurationRounds"]} rounds (not: {", ".join(camel(x) for x in t["ignoreList"].split(","))}).')
    shots = []
    for c in cls['Projectile']:
        parts = []
        for k, go, _, t, tr, act in by_go[c[1]]:
            if k == 'Damage' and t['damage']:
                parts.append(f'{t["damage"]:g} damage')
            if k == 'DamageModifierForRound':
                parts.append(f'+{t["damagePerRound"]:g} damage per round')
            if k == 'DamageModifierForBloonType':
                parts.append('extra damage to some bloon types')
            if k == 'Slow':
                parts.append(f'stuns for {t["lifespan"]:g}s' if t['overlayType'] == 'Stun' or t['multiplier'] == 0
                             else f'stops bloons for {t["lifespan"]:g}s' if t['multiplier'] < 0 else f'slows to ×{t["multiplier"]:g} for {t["lifespan"]:g}s')
        if parts:
            shots.append(', '.join(dict.fromkeys(parts)))
    if shots:
        m.append('The map attacks bloons itself: ' + '; '.join(dict.fromkeys(shots)) + '.')
    if cls['InteractableClick'] or cls['InteractableClickTrigger'] or cls['TrickyTracksTrainSender']:
        cd = sorted({c[3]['time'] for c in cls['SimTimeElapsedTrigger'] if c[3]['time'] > 0})
        m.append('Has objects you click to trigger them' + (f' (cooldowns in the data: {", ".join(f"{x:g}s" for x in cd)})' if cd else '') + '.')
    if cls['TrickyTracksTrainSender']:
        m.append(f'{len(cls["TrickyTracksTrainSender"])} train launchers that send a damaging train along the track.')
    if cls['MovingPlatformAction']:
        m.append(f'{len(cls["MovingPlatformAction"])} platforms move at the start of rounds, carrying the towers on them.')
    rot = sorted({c[3]['rotation'] for c in cls['RotateAreaAction']})
    if rot:
        m.append(f'{len(cls["RotateAreaAction"])} placement areas rotate ({", ".join(f"{x:g}°" for x in rot)} at a time), carrying the towers on them.')
    cyc = sorted({c[3]['roundsPerRotate'] for c in cls['CycleAreasAction']})
    if cyc:
        m.append('Some placement areas switch on and off between rounds' + (f' (every {", ".join(str(x) for x in cyc if x)} rounds)' if any(cyc) else '') + '.')
    if cls['SuspendTowersOnAreaAction']:
        m.append('Towers in one area are switched off at times.')
    if cls['FogOfWarInfluence']:
        m.append('Fog of war hides parts of the map.')
    lives = sorted({f'{c[3]["percent"]:.0%}' if c[3]['usePercent'] else str(c[3]['lives']) for c in cls['LivesLowerThanTrigger']})
    if lives:
        m.append('The map changes when lives fall below ' + ', '.join(lives) + '.')
    area_rounds, by_sale = set(), False

    def expand(refs, depth=0):
        out = []
        for a in (pid.get(x['m_PathID']) for x in refs):
            if a and a[0] == 'TriggerMapActionsAction' and depth < 5:
                ma = pid.get(a[3]['mapActions']['m_PathID'])
                out += expand(ma[3]['actions'], depth + 1) if ma else []
            elif a:
                out.append(a)
        return out

    for c in cls['MapEvent']:
        acts = expand(c[3]['actions'])
        if not any(a and a[0] in ('CreateAreaAction', 'DestroyAreaAction', 'CreateAreasAction', 'DestroyAreasAction', 'SetAreaActiveAction') for a in acts):
            continue
        for tg in (pid.get(x['m_PathID']) for x in c[3]['triggers']):
            if tg and tg[0] == 'AfterRoundTrigger' and tg[3]['round'] > 0:
                area_rounds.add(tg[3]['round'])
            if tg and tg[0] == 'RemoveableSoldTrigger':
                by_sale = True
    if area_rounds:
        m.append('Placement areas change after rounds ' + ', '.join(map(str, sorted(area_rounds))) + '.')
    if by_sale:
        m.append('Removing some objects changes the map (new placement areas or track).')
    for c in cls['WorkshopPowerCore']:
        t = c[3]
        m.append(f'Track extensions: active for {t["duration"]:g}s; cost ${t["roundCost"]} per {t["roundsPerCostTier"]} rounds played, +${t["costPerTimesUsed"]} per use.')
    for c in cls['WorkshopReverseMotor']:
        t = c[3]
        m.append(f'Reverse motor: runs bloons backwards for {t["duration"]:g}s; cost ${t["roundCost"]} per {t["roundsPerCostTier"]} rounds played, +${t["costPerTimesUsed"]} per use.')
    for c in cls['DarkDungeonsStatue']:
        m.append(f'A statue can be activated for ${fmt(c[3]["cost"])}.')
    towers = sorted({camel(c[3]['towerId']) for c in cls['CreateTowerAction']})
    if towers:
        m.append('The map can place its own units: ' + ', '.join(towers) + '.')
    own = sorted({k for k in cls if k.startswith(('CandyFalls', 'Encrypted', 'ShipCapture', 'ReverseMode', 'AdoraSunGod'))})
    if own:
        m.append('Map-specific code the data can\'t describe: ' + ', '.join(own) + '.')
    r['mechanics'] = m
    return r


# ---------- pictures ----------
def export_pictures(maps):
    sprites = {}
    for o in UnityPy.load(glob.glob(os.path.join(AA, 'sprite_atlases_assets_all_*.bundle'))[0]).objects:
        if o.type.name == 'Sprite':
            sprites.setdefault(o.peek_name().lower(), []).append(o)
    missing = []
    for mp in maps:
        key = re.sub(r'^MapImages\[|\]$', '', mp['sprite']).lower()
        imgs = []
        for o in sprites.get(key, []):
            try:
                imgs.append(o.read().image)
            except ValueError:
                pass
        if not imgs:
            missing.append(mp['id'])
            mp['image'] = None
            continue
        img = max(imgs, key=lambda im: im.width * im.height)
        img.thumbnail((400, 400))
        img.save(os.path.join(OUT, 'Images', mp['image']), optimize=True)
    return missing


# ---------- notes ----------
def note(mp):
    a = mp['a']
    d = DIFF[mp['difficulty']]
    lens = a['lengths']
    length = (fmt(lens[0]) if lens[0] == lens[-1] else f'{fmt(lens[0])}–{fmt(lens[-1])}') if lens else '?'
    rems = [x for x in a['removables'] if x['start']]
    later = [x for x in a['removables'] if not x['start']]
    fm = ['---', 'tags:', '  - btd6/map', f'  - btd6/map/{d.lower()}']
    if mp['alias']:
        fm += ['aliases:', f'  - "{mp["alias"]}"']
    fm += [f'difficulty: "{d}"', f'difficulty_rank: {mp["difficulty"] + 1}', f'theme: "{THEME[mp["theme"]]}"',
           f'water: {"true" if mp["water"] else "false"}', f'water_area: {a["water"] if a["ground"] != WATER else ""}', f'ground: "{"Water" if a["ground"] == WATER else "Land"}"',
           f'tracks: {a["tracks"]}', f'track_length: {lens[-1] if lens else 0}', f'los_blockers: {a["blockers"]}', f'los_blocker_area: {a["blocker_area"]}',
           f'removables: {sum(x["n"] for x in rems)}', f'removables_cost: {sum(x["n"] * x["cost"] for x in rems)}',
           f'mechanics: {len(a["mechanics"])}', '---', '']
    L = fm + [f'# {mp["name"]}', '', f'[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **{d}** · game data v{VERSION}', '',
              '%% col-start %%', '%% col-break:60 %%', '> [!summary] At a glance',
              f'> **Difficulty** {d} · **Theme** {THEME[mp["theme"]]}',
              f'> **Tracks** {a["tracks"]} · **Length** {length} units (a red bloon needs {fmt(lens[0] / RED_SPEED) if lens else "?"}s'
              + (f'–{fmt(lens[-1] / RED_SPEED)}s' if lens and lens[0] != lens[-1] else '') + ')',
              f'> **Water** ' + ('no' if not mp['water'] else 'yes, the default ground is water' + (f' ({fmt(a["land"])} units² of land areas)' if a['land'] else '') if a['ground'] == WATER else 'yes, but only under obstacles or removables, or added later in the game' if not a['water'] else f'yes, {fmt(a["water"])} units² (≈ {fmt(math.sqrt(a["water"]))}×{fmt(math.sqrt(a["water"]))} square)'),
              f'> **Line-of-sight blockers** {a["blockers"] or "none"}' + (f', {fmt(a["blocker_area"])} units²' if a['blockers'] else ''),
              f'> **Removables** ' + (f'{sum(x["n"] for x in rems)}, ${fmt(sum(x["n"] * x["cost"] for x in rems))} to clear all' if rems else 'none'),
              f'> **Special mechanics** ' + (f'{len(a["mechanics"])} (below)' if a['mechanics'] else 'none'),
              '%% col-break:40 %%', f'![[{mp["image"]}|320]]' if mp['image'] else '', '%% col-end %%', '']
    L += ['%% col-start %%', '%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '## Track', '']
    L += [f'- **{a["tracks"]}** entrance(s) at the start; route lengths: ' + (', '.join(fmt(x) for x in lens) if len(lens) <= 6 else f'{len(lens)} routes, {length}') + ' units, off-screen part included']
    if a['boss_path']:
        L.append('- Bosses use a separate route')
    if a['moab_path']:
        L.append('- MOAB-class bloons use a separate route')
    if a['late_paths']:
        L.append(f'- {a["late_paths"]} track section(s) only open during the game')
    L += ['', '## Removable objects', '']
    if a['removables'] or a['regen']:
        L += ['| Object | Count | Cost each | Note |', '|---|---|---|---|']
        L += [f'| {x["name"]} | {x["n"]} | ${fmt(x["cost"])} | {", ".join(filter(None, [x["extra"], "" if x["start"] else "appears later"]))} |' for x in a['removables']]
        L += [f'| {g.split(":")[0]} | | {g.split(": ", 1)[1]} | |' for g in a['regen']]
        L += ['', 'Base prices as stored in the map; not checked whether difficulty changes them.']
    else:
        L.append('None.')
    L += ['%% col-break:50,b:red-soft,sb:1,bc:red %%', '## Special mechanics', '']
    if a['mechanics']:
        mech = [f'- {x}' for x in a['mechanics']]
        L += mech if len(mech) <= 6 else ['> [!info]- ' + f'{len(mech)} mechanics'] + ['> ' + x for x in mech]
        L += ['', 'Read from the map\'s scripted events in the scene data; what triggers each one is only shown where the data says it plainly.']
    else:
        L.append('None in the map data.')
    L += ['%% col-end %%', '']
    # setups that list this map in their `maps` property (Dataview, updates itself)
    L += ['## Setups for this map', '',
          '```dataview',
          'TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"',
          'FROM "Games/Bloons TD 6/Setups"',
          'WHERE contains(maps, this.file.link)',
          'SORT version DESC',
          '```', '']
    return '\n'.join(L)


def index(maps, skipped):
    L = ['---', 'tags:', '  - btd6/index', '---', '# BTD6 Maps', '', '[[Bloons TD 6]] › Maps', '',
         f'> [!summary] {len(maps)} maps',
         '> **Length** in game units, longest route, off-screen part included; a red bloon moves 25 units/s. **Water** = area where water towers can stand, in game units² (a tower range of 40 covers about 5,000); empty where the whole ground is water (**Ground** = Water). **LOS** = line-of-sight blockers. Sort in the table below.',
         '', '![[BTD6 Maps.base]]', '', '%% col-start %%']
    colors = ['green', 'blue', 'orange', 'red']
    for i, d in enumerate(DIFF):
        L += [f'%% col-break:25,b:{colors[i]}-soft,sb:1,bc:{colors[i]} %%', f'## {d}']
        L += [f'- [[{mp["file"]}|{mp["name"]}]]' if mp['alias'] else f'- [[{mp["file"]}]]' for mp in maps if mp['difficulty'] == i]
    L += ['%% col-end %%', '']
    if skipped:
        L += ['Not in the regular map list (browser-only or editor maps): ' + ', '.join(skipped) + '.', '']
    return '\n'.join(L)


BASE = '''filters:
  and:
    - file.inFolder("Games/Bloons TD 6/Maps")
properties:
  note.difficulty:
    displayName: Difficulty
  note.difficulty_rank:
    displayName: "#"
  note.water:
    displayName: Water
  note.water_area:
    displayName: Water (units²)
  note.ground:
    displayName: Ground
  note.tracks:
    displayName: Tracks
  note.track_length:
    displayName: Length
  note.los_blockers:
    displayName: LOS blockers
  note.los_blocker_area:
    displayName: LOS (units²)
  note.removables:
    displayName: Removables
  note.removables_cost:
    displayName: Removables $
  note.mechanics:
    displayName: Mechanics
views:
  - type: table
    name: All
    order:
      - file.name
      - difficulty
      - ground
      - water_area
      - tracks
      - track_length
      - los_blockers
      - los_blocker_area
      - removables
      - removables_cost
      - mechanics
    sort:
      - property: difficulty_rank
        direction: ASC
      - property: file.name
        direction: ASC
'''


def map_details():
    for o in UnityPy.load(glob.glob(os.path.join(AA, 'game_data_assets_all_*.bundle'))[0]).objects:
        if o.type.name == 'MonoBehaviour' and o.peek_name() == 'MapDetails':
            return o.read_typetree()['Maps']['items']


def main():
    maps, skipped = [], []
    for m in map_details():
        if m['isDebug'] or m['isBrowserOnly']:
            if m['id'] in names:
                skipped.append(names[m['id']])
            continue
        name = names[m['id']]
        file = re.sub(r'[#\\/:*?"<>|^\[\]]', '', name).strip()
        maps.append(dict(id=m['id'], name=name, file=file, alias=name if file != name else None, difficulty=m['difficulty'],
                         water=bool(m['hasWater']), theme=m['theme'], sprite=m['mapSprite']['guidRef'], image=f'BTD6 {file}.png'))
    os.makedirs(os.path.join(OUT, 'Maps'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'Images'), exist_ok=True)
    missing_pic = export_pictures(maps)
    no_scene = []
    for mp in maps:
        mp['a'] = analyse(mp['id'])
        if mp['a'] is None:
            no_scene.append(mp['id'])
            continue
        # the game's water flag and the water areas must agree (water may sit under obstacles)
        assert mp['water'] == bool(mp['a']['water'] or mp['a']['water_hidden'] or mp['a']['ground'] == WATER), (mp['id'], 'water flag vs areas')
        assert mp['a']['lengths'] and min(mp['a']['lengths']) > 100, (mp['id'], 'track not read')
        open(os.path.join(OUT, 'Maps', mp['file'] + '.md'), 'w', encoding='utf-8').write(note(mp))
    maps = [mp for mp in maps if mp.get('a')]
    maps.sort(key=lambda mp: mp['name'].lower())
    open(os.path.join(OUT, 'BTD6 Maps.md'), 'w', encoding='utf-8').write(index(maps, skipped))
    open(os.path.join(OUT, 'BTD6 Maps.base'), 'w', encoding='utf-8').write(BASE)
    print(f'maps: {len(maps)} · skipped: {skipped} · no scene: {no_scene or "none"} · pictures missing: {missing_pic or "none"}')
    for mp in maps:
        a = mp['a']
        print(f'  {mp["name"]:22} {DIFF[mp["difficulty"]]:12} tr={a["tracks"]} len={a["lengths"][:3]}.. g={a["ground"]} land={a["land"]} w={a["water"]} los={a["blockers"]}/{a["blocker_area"]} rem={len(a["removables"])} mech={len(a["mechanics"])}')


main()
