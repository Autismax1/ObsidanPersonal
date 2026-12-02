"""Write the Bloons TD 6 vault notes from the decoded game model.

usage: python3 -I generate.py <flat.json> <English.xml> <vault BTD6 folder> <game version>
"""
import json
import os
import re
import sys
import html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from popping import PROPS, legal_combos, sources, pops, need, minimal, Helpers
from render import Flattener, full_lines, diff_lines, delta_bits, fmt, flags, ROOT_LABEL  # noqa: E402

FLAT, LOC_XML, OUT, VERSION = sys.argv[1:5]
flat = {int(k): v for k, v in json.load(open(FLAT)).items()}
ROOT = max(i for i, o in flat.items() if isinstance(o, dict) and o.get('$type') == 'GameModel')
R = flat[ROOT]
LOC = {m.group(1): html.unescape(m.group(2)).replace('\\n', ' ')
       for m in re.finditer(r'<T id="([^"]*)">(.*?)</T>', open(LOC_XML, encoding='utf-8').read(), re.S)}
F = Flattener(flat)


def o(v):
    return flat[v['$ref']] if isinstance(v, dict) and '$ref' in v else v


def items(v):
    v = o(v)
    return [o(x) for x in (v or []) if x]


TOWERS = {t['_name']: t for t in items(R['towers'])}
UPGRADES = {u['_name']: u for u in items(R['upgrades'])}
BLOONS = {b['_name']: b for b in items(R['bloons'])}
CATEGORY = {1: 'Primary', 2: 'Military', 4: 'Magic', 8: 'Support', 16: 'Hero'}
TIERS = ['Easy', 'Medium', 'Hard', 'Impoppable']
MULT = [0.85, 1, 1.08, 1.2]


def hero_levels(hid):
    """[(tower model, xp for this level)] for levels 1..20, following each level's upgrade."""
    cur, out = TOWERS[hid], [(TOWERS[hid], 0)]
    while items(cur.get('upgrades')):
        up = items(cur['upgrades'])[0]
        cur = TOWERS[up['tower']]
        out.append((cur, UPGRADES[up['upgrade']]['xpCost']))
    return out


BASE_XP = sum(x for _, x in hero_levels('Quincy'))  # Quincy levels at the base rate


def round_half_up(x):
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def diff_cost(cost, mult):
    """Game rounding for difficulty prices: 5 × (round((cost/5 − 1) × mult) + 1)."""
    return 5 * (round_half_up((cost / 5 - 1) * mult) + 1)


def costs(cost):
    return [diff_cost(cost, m) for m in MULT]


def money(n):
    return f'${int(n):,}'


def cost_line(cost):
    c = costs(cost)
    return f'**{money(c[1])}** · E {money(c[0])} · H {money(c[2])} · I {money(c[3])}'


def name(tid):
    return LOC.get(tid, re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', tid))


# note names that would clash with other notes in the vault (Brotato has a Druid)
FILE_NAME = {'Druid': 'Druid (BTD6)'}


def safe(s):
    return re.sub(r'[\\/:*?"<>|#^\[\]]', '', s).strip()


def quote(lines):
    return ['> ' + l if l else '>' for l in lines]


WRITTEN = set()


def write(rel, text):
    path = os.path.join(OUT, rel)
    WRITTEN.add(os.path.normpath(path))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text.rstrip() + '\n')


def fm(d):
    out = ['---']
    for k, v in d.items():
        if isinstance(v, float) and v == int(v):
            v = int(v)
        if isinstance(v, list) and v:
            out.append(f'{k}:')
            out += [f'  - {json.dumps(x, ensure_ascii=False) if isinstance(x, str) and (":" in x or x.startswith("[")) else x}' for x in v]
        elif isinstance(v, list):
            out.append(f'{k}: []')
        elif isinstance(v, bool):
            out.append(f'{k}: {"true" if v else "false"}')
        elif isinstance(v, str):
            out.append(f'{k}: {json.dumps(v, ensure_ascii=False)}')
        else:
            out.append(f'{k}: {v}')
    out.append('---')
    return '\n'.join(out)


def main_stats(t):
    """Headline numbers of a tower's first real attack, for frontmatter and tables."""
    fl = F.flatten(t)
    att = next((p for p in fl if p.startswith('Attack') and p.count(' › ') == 0), None)
    res = {'range': 'global' if t.get('isGlobalRange') else t.get('range')}
    if att:
        res['camo'] = fl[att].get('camo', True)
        w = next((p for p in fl if p.startswith(att + ' › Weapon') and p.count(' › ') == 1), None)
        if w:
            res['cooldown'] = fl[w].get('rate')
            dmg_path = next((p for p in fl if p.startswith(w + ' ›') and p.endswith(' › Damage')), None)
            if dmg_path:
                pr = dmg_path.rsplit(' › ', 1)[0]
                res['pierce'] = fl.get(pr, {}).get('pierce')
                dmg = fl[dmg_path]
                res['damage'] = dmg.get('damage')
                if 'immuneBloonProperties' in dmg:
                    res['cant_damage'] = flags(dmg['immuneBloonProperties'])
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in res.items() if v is not None}


def placement(t):
    a = set(o(t.get('areaTypes')) or [])
    # AreaType enum order in the game code
    names = {0: 'track', 1: 'water', 2: 'land', 4: 'ice', 6: 'water', 7: 'shallow water'}
    return sorted({names.get(x, str(x)) for x in a})


def add_picture(L, file):
    """Put the summary callout and the note's picture side by side."""
    i = next(k for k, l in enumerate(L) if l.startswith('> [!summary]'))
    j = next((k for k in range(i, len(L)) if not L[k].startswith('>')), len(L))
    L[i:j] = ['%% col-start %%', '%% col-break:78 %%'] + L[i:j] + ['%% col-break:22 %%', f'![[{image_name(file)}|180]]', '%% col-end %%']
    return L


def image_name(file):
    return f'BTD6 {file}.png'


def card_picture(img):
    """Embed a tier/level portrait if images.py exported one."""
    return [f'![[{img}|100]]'] if os.path.exists(os.path.join(OUT, 'Images', img)) else []


def stat_block(t):
    return full_lines(F.flatten(t))


# ---------------------------------------------------------------- what can pop what
POP = {}    # tower id -> {upgrade state: damage sources}
HPOP = {}   # hero id -> [damage sources per level]
HELP = []   # effects that let other towers pop something
UPN = {}    # tower id -> {(path, tier): upgrade name}
FILES = {}  # tower/hero id -> note name


def all_sources(model, seen=()):
    """Damage sources of a tower including the sub-towers it places (sentries, beasts, drones, totems)."""
    fl = F.flatten(model)
    out = list(sources(fl))
    for f in fl.values():
        sub = f.get('tower')
        if sub and sub in TOWERS and sub not in seen and len(seen) < 4:
            out += all_sources(TOWERS[sub], seen + (sub,))
    return out


def state_label(tid, s):
    if not any(s):
        return 'base'
    p = max(range(3), key=lambda i: s[i])
    return f'{"-".join(map(str, s))} {UPN[tid].get((p, s[p]), "")}'.strip()


def precompute(shop, heroes):
    H = Helpers(flat, TOWERS, name)
    for tid in shop:
        FILES[tid] = FILE_NAME.get(name(tid), name(tid))
        UPN[tid] = {}
        for p in range(3):
            prev = TOWERS[tid]
            for tier in range(1, 6):
                tt = [0, 0, 0]
                tt[p] = tier
                t = tower_variant(tid, tuple(tt))
                up = t and upgrade_into(prev, t)
                if up:
                    UPN[tid][(p, tier)] = LOC.get(up['_name'], up['_name'])
                prev = t or prev
        POP[tid] = {s: all_sources(m) for s in legal_combos() for m in [tower_variant(tid, s)] if m}
        for (props, text), states in H.for_tower(tid, tower_variant).items():
            HELP.append(dict(file=FILES[tid], props=props, text=text, sort=min(sum(x) for x in states),
                             where=' · '.join(state_label(tid, x) for x in sorted(states, key=sum))))
    for hid in heroes:
        FILES[hid] = name(hid)
        lv = [t for t, _ in hero_levels(hid)]
        HPOP[hid] = [all_sources(t) for t in lv]
        for (props, text), lvl in H.for_hero(lv).items():
            HELP.append(dict(file=FILES[hid], props=props, text=text, sort=lvl, where=f'level {lvl}'))
        for i in range(1, 21):  # Geraldo's shop items live outside the tower models
            d = LOC.get(f'{hid} Level {i} Description', '')
            if 'See Invisibility Potion' in d and 'New Item' in d:
                HELP.append(dict(file=FILES[hid], props=('Camo',), sort=i, where=f'level {i}',
                                 text='shop item See Invisibility Potion: one tower sees camo for a while'))
    merge_help()


def merge_help():
    """One line per effect: the cheapest place it appears, later stronger versions noted."""
    groups = {}
    for h in sorted(HELP, key=lambda h: h['sort']):
        key = (h['file'], h['props'], re.sub(r' \(\d+% chance\)| for [\d.]+s', '', h['text']))
        if key in groups:
            first = groups[key]
            if h['text'] != first['text']:
                first.setdefault('later', []).append(h['where'].split(' ')[0] if h['where'].startswith('level') is False else h['where'])
        else:
            groups[key] = h
    HELP[:] = list(groups.values())
    for h in HELP:
        if h.get('later'):
            h['where'] += f' (stronger at {", ".join(dict.fromkeys(h["later"]))})'


def tower_pops(tid, props):
    """'✓' if the base tower pops it, else the cheapest upgrade states, else None."""
    bits, camo = need(props)
    st = POP[tid]
    if pops(st.get((0, 0, 0), []), bits, camo):
        return '✓'
    good = minimal(list(st), lambda x: pops(st[x], bits, camo))
    return ' · '.join(state_label(tid, x) for x in sorted(good, key=sum)) or None


def hero_pops(hid, props):
    bits, camo = need(props)
    return next((i for i, s in enumerate(HPOP[hid], 1) if pops(s, bits, camo)), None)


def help_for(props):
    return sorted((h for h in HELP if set(props) & set(h['props'])), key=lambda h: (h['file'], h['sort']))


def help_line(h, props=None):
    shown = [p for p in h['props'] if not props or p in props]
    return f'- [[{h["file"]}]] {h["where"]}: {h["text"]}' + (f' (covers {", ".join(shown)})' if props is None or len(props) > 1 else '')


def linked_section(note_dir):
    """Dataview lists of setups and tips that link this note (updates itself in Obsidian)."""
    return ['', '## In setups and tips', '',
            '```dataview', 'TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", map_difficulty AS "Maps", hero AS "Hero"',
            'FROM "Games/Bloons TD 6/Setups"', 'WHERE contains(towers, this.file.link) OR hero = this.file.link', '```', '',
            '```dataview', 'LIST', 'FROM "Games/Bloons TD 6/Tips"', 'WHERE contains(file.outlinks, this.file.link)', '```']


def pop_section(kind, ident):
    """Table of Lead/Black/White/Purple/Camo for a tower or hero note."""
    L = ['## What it can pop', '',
         'Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in '
         '[[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.', '',
         '| | Default | ' + ('Own upgrades' if kind == 'tower' else 'From level') + ' | Help from others |', '|---|---|---|---|']
    for p in PROPS:
        n = len(help_for([p]))
        helpers = f'[[Damage and Immunities#Help with {p}\\|{n} effects]]'
        if kind == 'tower':
            r = tower_pops(ident, [p])
            L.append(f'| **{p}** | {"✓" if r == "✓" else "✗"} | {"—" if r == "✓" else (r or "never on its own")} | {helpers} |')
        else:
            lvl = hero_pops(ident, [p])
            L.append(f'| **{p}** | {"✓" if lvl == 1 else "✗"} | {"—" if lvl == 1 else (f"level {lvl}" if lvl else "never")} | {helpers} |')
    mine = [h for h in HELP if h['file'] == FILES[ident]]
    if mine:
        L += ['', '**Helps other towers**'] + [f'- {", ".join(h["props"])}: {h["text"]} ({h["where"]})' for h in sorted(mine, key=lambda h: h['sort'])]
    return L + ['']


# ---------------------------------------------------------------- paragon degrees
PD = o(R['paragonDegreeDataModel'])
KEY_DEGREES = [1, 20, 40, 60, 80, 100]
TOTEM = next((o(x) for x in items(R.get('geraldoItemModels')) if o(x).get('_name') == 'ParagonPowerTotem'), {})
TOTEM_POWER = 2000  # code-side, per Blooncyclopedia


def deg_damage(base, d, flat=True):
    if d >= 100:
        return 2 * base + (10 if flat else 0)
    return base * (1 + PD['damagePercentPerDegree'] / 100 * (d - 1)) + (int((d - 1) // PD['damageIncreaseForDegrees']) * PD['damageIncreasePerDegree'] if flat else 0)


def deg_pierce(base, d):
    if d >= 100:
        return 2 * base + 10
    return int(base * (1 + PD['piercePercentPerDegree'] / 100 * (d - 1))) + PD['pierceIncreasePerDegree'] * (d - 1)


def deg_cooldown_factor(d):
    return 1 / (1 + 0.01 * round((PD['attackCooldownReductionX'] * (d - 1)) ** 0.5, 1))


def deg_boss(d):
    return 1 + PD['bonusBossDamagePercent'] * (d // PD['bonusBossDamagePerDegrees'])


def deg_power(d):
    return o(PD['powerDegreeRequirements'])[d - 1]


def paragon_table(para, cost):
    """Main-attack stats and cash needed at the key degrees."""
    m = main_stats(para)
    per_power = cost / PD['moneySpentOverX']  # cash per power point (absorbed towers); slider costs 5% more
    L = ['| Degree | Power | Damage | Pierce | Cooldown | vs bosses | vs elite | Cash via towers / slider |', '|---|---|---|---|---|---|---|---|']
    for d in KEY_DEGREES:
        p = deg_power(d)
        cash = '—' if p == 0 else (f'{money(round(p * per_power))} / {money(round(p * per_power * (1 + PD["paidContributionPenalty"])))}'
                                     if p <= PD['maxPowerFromMoneySpent'] else 'over the cash cap')
        dmg = fmt(round(deg_damage(m['damage'], d), 2)) if m.get('damage') is not None else '—'
        prc = fmt(round(deg_pierce(m['pierce'], d), 1)) if m.get('pierce') is not None else '—'
        cd = f'{fmt(round(m["cooldown"] * deg_cooldown_factor(d), 4))}s' if m.get('cooldown') else '—'
        L.append(f'| **{d}** | {p:,} | {dmg} | {prc} | {cd} | ×{fmt(deg_boss(d))} | ×{fmt(2 * deg_boss(d))} | {cash} |')
    return L


def paragons_note(trows):
    L = ['---', 'tags:', '  - btd6/reference', '---', '# Paragons', '',
         '[[Bloons TD 6]] › Paragons · also: [[Towers]]', '',
         '> [!summary] How a paragon gets its degree',
         '> Upgrading one of three tier 5s (5xx, x5x, xx5 of the same tower) to the paragon absorbs every other tower of that type and every '
         'Paragon Power Totem on the map. What they bring is **power**; power sets the **degree** (1–100). Degree raises damage, pierce, attack '
         'and ability speed, and every 20 degrees boss damage. Degree is fixed once the paragon is built.',
         '> Numbers from the game data (`ParagonDegreeDataModel`); how they combine is code-side and follows Blooncyclopedia, which matches every constant.', '',
         '%% col-start %%', '%% col-break:50,b:green-soft,sb:1,bc:green %%', '## Power sources', '',
         '| Source | Power | Max |', '|---|---|---|',
         f'| Cash spent on absorbed towers (not on tier 5s) | 1 per paragon cost ÷ {PD["moneySpentOverX"]:,.0f} | {PD["maxPowerFromMoneySpent"]:,} |',
         f'| Cash slider when upgrading | same, but {PD["paidContributionPenalty"]:.0%} dearer | (same cap) |',
         f'| Extra tier 5s (beyond the 3 needed) | {PD["tier5TowersMultByX"]:,.0f} each | {PD["maxPowerFromTier5Count"]:,} |',
         f'| Damage dealt by absorbed towers | 1 per {PD["popsOverX"]:,.0f} | {PD["maxPowerFromPops"]:,} |',
         f'| Cash generated by absorbed towers (income counter) | 1 per ${PD["popsOverX"] / PD["cashEarnedContributionModifier"]:,.0f} | (shares the damage cap) |',
         f'| [[Geraldo]] Paragon Power Totem (level {TOTEM.get("levelUnlockedAt", 20)} item, {money(TOTEM.get("cost", 0))}, '
         f'{TOTEM.get("maxQuantity", 2)} in stock, +{TOTEM.get("amountToReplenish", 1)} per round) | {TOTEM_POWER:,} each | none |', '',
         'Cash per power depends on the paragon\'s price on your difficulty: Medium $150,000 → $7.50 per power. '
         'The totem power is code-side (Blooncyclopedia); the shop numbers are game data.',
         '%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '## What degree does', '',
         f'- **Damage** +{PD["damagePercentPerDegree"]:g}% per degree above 1, plus +{PD["damageIncreasePerDegree"]:g} every {PD["damageIncreaseForDegrees"]:g} degrees. Degree 100: ×2 + 10.',
         '- **Bonus damage** (vs MOAB, Ceramic, bosses …) +1% per degree, ×2 at 100.',
         f'- **Pierce** +{PD["piercePercentPerDegree"]:g}% and +{PD["pierceIncreasePerDegree"]:g} per degree above 1. Degree 100: ×2 + 10.',
         f'- **Cooldowns** (attacks and abilities) ÷ (1 + √({PD["attackCooldownReductionX"]:g} × (degree − 1)) %).',
         f'- **Boss damage** +{PD["bonusBossDamagePercent"]:.0%} per {PD["bonusBossDamagePerDegrees"]} degrees (×1.25 at 20, ×1.5 at 40 … ×2.25 at 100); elite bosses take double on top.',
         '- The model changes look at 20, 40, 60, 80.',
         '%% col-end %%', '', '## Key degrees', '',
         '| Degree | Power | Damage | Bonus damage | Pierce | Cooldown | Bosses | Elite |', '|---|---|---|---|---|---|---|---|']
    for d in KEY_DEGREES:
        dmg = '×2 + 10' if d == 100 else f'+{d - 1}% + {int((d - 1) // 10)}'
        prc = '×2 + 10' if d == 100 else f'+{d - 1}% + {fmt(round(0.1 * (d - 1), 1))}'
        L.append(f'| **{d}** | {deg_power(d):,} | {dmg} | {"×2" if d == 100 else f"+{d - 1}%"} | {prc} | ×{fmt(round(deg_cooldown_factor(d), 4))} | ×{fmt(deg_boss(d))} | ×{fmt(2 * deg_boss(d))} |')
    L += ['', 'Key degrees are where boss damage steps up: reaching a multiple of 20 matters more than going a few degrees past it.', '',
          '## Paragons', '']
    L += [f'- [[{r["file"]}#Paragon|{r["paragon"]}]] ({r["file"]})' for r in trows if r.get('paragon')]
    L += ['', '> [!abstract]- Power needed for every degree', '> | Degree | Power | from previous |', '> |---|---|---|']
    for d in range(1, PD['degreeCount'] + 1):
        L.append(f'> | {"**" + str(d) + "**" if d in KEY_DEGREES else d} | {deg_power(d):,} | {deg_power(d) - (deg_power(d - 1) if d > 1 else 0):,} |')
    write('Reference/Paragons.md', '\n'.join(L))


# ---------------------------------------------------------------- towers
def tower_variant(base, tiers):
    return TOWERS.get(base if tiers == (0, 0, 0) else f'{base}-{"".join(map(str, tiers))}')


def upgrade_into(prev, target):
    for u in items(prev.get('upgrades')):
        if u.get('tower') == target['_name']:
            return UPGRADES.get(u.get('upgrade'))


def tower_note(tid):
    t0 = TOWERS[tid]
    disp = name(tid)
    cat = CATEGORY.get(t0.get('towerSet'), 'Other')
    ms = main_stats(t0)
    base_fl = F.flatten(t0)
    paths = []
    for p in range(3):
        tiers = []
        prev, prev_fl = t0, base_fl
        total = t0['cost']
        for tier in range(1, 6):
            tt = [0, 0, 0]
            tt[p] = tier
            t = tower_variant(tid, tuple(tt))
            if not t:
                break
            up = upgrade_into(prev, t)
            fl = F.flatten(t)
            total += up['cost'] if up else 0
            tiers.append((tier, t, up, diff_lines(prev_fl, fl), fl, total))
            prev, prev_fl = t, fl
        paths.append(tiers)
    para = next((x for x in TOWERS.values() if x.get('isParagon') and x.get('baseId') == tid), None)
    para_up = UPGRADES.get(f'{tid} Paragon') if para else None
    para_name = LOC.get(f'{tid} Paragon', '') if para else ''

    front = {
        'tags': ['btd6/tower', f'btd6/tower/{cat.lower()}'],
        'category': cat,
        'cost': int(t0['cost']),
        'cost_hard': costs(t0['cost'])[2],
        'range': ms.get('range'),
        'damage': ms.get('damage'),
        'pierce': ms.get('pierce'),
        'cooldown': ms.get('cooldown'),
        'camo': ms.get('camo', False),
        'cant_damage': ms.get('cant_damage', []),
        'path_1': [LOC.get(x[2]['_name'], x[2]['_name']) for x in paths[0] if x[2]],
        'path_2': [LOC.get(x[2]['_name'], x[2]['_name']) for x in paths[1] if x[2]],
        'path_3': [LOC.get(x[2]['_name'], x[2]['_name']) for x in paths[2] if x[2]],
        'paragon': para_name,
    }
    front = {k: v for k, v in front.items() if v is not None}
    L = [fm(front), '', f'# {disp}', '',
         f'[[Bloons TD 6]] › [[Towers]] · **{cat}** · game data v{VERSION}', '']
    desc = LOC.get(f'{tid} Description', '')
    L += ['> [!summary] At a glance']
    if desc:
        L += [f'> *{desc}*']
    L += [f'> **Cost** {cost_line(t0["cost"])} ([[Costs and XP|difficulty prices]])',
          f'> **Placed on** {", ".join(placement(t0)) or "?"} · **Range** {fmt(ms.get("range"))} · '
          f'**Damage** {fmt(ms.get("damage", "—"))} · **Pierce** {fmt(ms.get("pierce", "—"))} · '
          f'**Cooldown** {fmt(ms.get("cooldown", "—"))}s · **Camo** {"✓" if ms.get("camo") else "✗"}'
          + (f' · **Can\'t damage** {", ".join(ms["cant_damage"])} ([[Damage and Immunities|types]])' if ms.get('cant_damage') else ''), '']
    up_name = lambda up: LOC.get(up['_name'], up['_name'])  # noqa: E731

    def code(tt):
        return '-'.join(map(str, tt))

    def stat_row(label, upname, cost, total, t):
        m = main_stats(t)
        return (f'| {label} | {upname} | {cost} | {total} | {fmt(m.get("damage", "—"))} | {fmt(m.get("pierce", "—"))} | '
                f'{fmt(m.get("cooldown", "—"))} | {fmt(m.get("range", "—"))} | {"✓" if m.get("camo") else "✗"} | '
                f'{", ".join(m.get("cant_damage", [])) or "—"} |')

    L += pop_section('tower', tid)
    # 1. one table with the headline stats of every tier
    L += ['## Stats by tier', '',
          'Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. '
          'Terms: [[Reading Stat Blocks]].', '',
          '| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can\'t damage |',
          '|---|---|---|---|---|---|---|---|---|---|',
          stat_row('0-0-0', 'base', money(t0['cost']), money(t0['cost']), t0)]
    for p, tiers in enumerate(paths):
        for tier, t, up, dl, fl, total in tiers:
            tt = [0, 0, 0]
            tt[p] = tier
            L.append(stat_row(f'**{code(tt)}**', up_name(up) if up else '', money(up['cost']) if up else '', money(total), t))
    if para:
        L.append(stat_row('Paragon', para_name, money(para_up['cost']) if para_up else '', '', para))
    L += ['']

    # 2. the three paths side by side, one collapsed card per tier
    L += ['## Upgrades', '', '%% col-start %%']
    for p, tiers in enumerate(paths):
        L += ['%% col-break:33,b:blue-soft,sb:1,bc:blue %%', f'**Path {p + 1}**', '']
        prev_fl = base_fl
        for tier, t, up, dl, fl, total in tiers:
            tt = [0, 0, 0]
            tt[p] = tier
            body = card_picture(f'BTD6 {FILES[tid]} {code(tt)}.png')
            ud = LOC.get(f'{up["_name"]} Description', '') if up else ''
            if ud:
                body.append(f'*{ud}*')
            if up:
                c = costs(up['cost'])
                body.append(f'E {money(c[0])} · H {money(c[2])} · I {money(c[3])} · XP {up["xpCost"]:,} · total {money(total)}')
            body += ['', '**Changes**'] + ([f'- {b}' for b in delta_bits(prev_fl, fl)] or ['- none in the model (visual, or only with a crosspath)'])
            body += ['', f'> [!abstract]- Full stats {code(tt)}'] + quote(full_lines(fl))
            L += [f'> [!info]- {tier} · {up_name(up) if up else t["_name"]} · {money(up["cost"]) if up else ""}'] + quote(body) + ['']
            prev_fl = fl
    L += ['%% col-end %%', '']

    # 3. crosspaths: one collapsed card per crosspath upgrade, tiers with the same effect merged
    L += ['## Crosspaths', '',
          'What a crosspath adds compared with the same tier without it; x-2 includes x-1 (e.g. 5-2-0 vs 5-0-0). '
          'Only tiers 1–2 of a second path can join tier 3+. Tiers with the same effect are merged; '
          'exact before → after values are shown where a single tier is listed.', '', '%% col-start %%']
    for p, tiers in enumerate(paths):
        others = [q for q in range(3) if q != p and paths[q]]
        L += ['%% col-break:33,b:green-soft,sb:1,bc:green %%', f'**Path {p + 1}** with …', '']
        for q in others:
            for k in (1, 2):
                if len(paths[q]) < k:
                    continue
                rows = []
                for tier, t, up, dl, fl, total in tiers:
                    tt = [0, 0, 0]
                    tt[p], tt[q] = tier, k
                    x = tower_variant(tid, tuple(tt))
                    rows.append((tier, delta_bits(fl, F.flatten(x)) if x else ['not available']))
                groups = []
                for tier, bits in rows:
                    key = [re.sub(r' \([^()]*→[^()]*\)', '', b) for b in bits]
                    if groups and groups[-1][2] == key:
                        groups[-1][1] = tier
                    else:
                        groups.append([tier, tier, key, bits])
                body = []
                for a, b, key, bits in groups:
                    label = f'Tier {a}' if a == b else f'Tiers {a}–{b}'
                    shown = bits if a == b else key
                    body += [f'**{label}** ({up_name(tiers[a - 1][2])}' + (f' → {up_name(tiers[b - 1][2])}' if a != b else '') + ')']
                    body += [f'- {x}' for x in shown] or ['- no change']
                code_x = '-'.join('x' if i == p else str(k if i == q else 0) for i in range(3))
                same = len(groups) == 1 and 0 < len(groups[0][2]) <= 2  # same short effect on every tier: show it in the title
                hint = ' · ' + '; '.join(groups[0][2]) if same else ''
                L += [f'> [!info]- + {up_name(paths[q][k - 1][2])} · {code_x}{hint}'] + quote(body) + ['']
    L += ['%% col-end %%', '']
    if para:
        L += ['## Paragon', '', '%% col-start %%', '%% col-break:78 %%', f'**{para_name}**' + (f' · {cost_line(para_up["cost"])}' if para_up else '')]
        pd = LOC.get(f'{para_up["_name"]} Description', '') if para_up else ''
        if pd:
            L += [f'*{pd}*']
        L += ['Needs a 5xx, x5x and xx5 of this tower on the map. Degree 1–100 comes from what it absorbs: '
              'cash spent on other towers of this type, extra tier 5s, their damage and income, and Geraldo\'s Paragon Power Totems. '
              'How it works: [[Paragons]].']
        pic = f'BTD6 {FILES[tid]} Paragon.png'
        L += (['%% col-break:22 %%', f'![[{pic}|180]]'] if os.path.exists(os.path.join(OUT, 'Images', pic)) else []) + ['%% col-end %%', '',
              '**At key degrees** (main attack; cash = Medium price, via other absorbed towers / via the slider, capped at '
              f'{PD["maxPowerFromMoneySpent"]:,} power)', ''] + (paragon_table(para, para_up['cost']) if para_up else []) + ['',
              '> [!abstract]- Full stats (degree 1)'] + quote(stat_block(para))
    fname = FILE_NAME.get(disp, disp)
    L += linked_section('Towers')
    write(f'Towers/{safe(fname)}.md', '\n'.join(add_picture(L, fname)))
    row = dict(front, file=fname, id=tid, image=image_name(fname))
    return row


# ---------------------------------------------------------------- heroes
def hero_note(hid):
    levels = hero_levels(hid)
    lv = [t for t, _ in levels]
    t0 = lv[0]
    disp = name(hid)
    total_xp = sum(x for _, x in levels)
    scale = round(total_xp / BASE_XP, 3)
    ms = main_stats(t0)
    front = {'tags': ['btd6/hero'], 'cost': int(t0['cost']), 'cost_hard': costs(t0['cost'])[2], 'xp_scale': scale,
             'range': ms.get('range'), 'damage': ms.get('damage'), 'pierce': ms.get('pierce'),
             'cooldown': ms.get('cooldown'), 'camo': ms.get('camo', False),
             'role': LOC.get(f'{hid} Short Description', '')}
    front = {k: v for k, v in front.items() if v is not None}
    L = [fm(front), '', f'# {disp}', '', f'[[Bloons TD 6]] › [[Heroes]] · **{front["role"]}** · game data v{VERSION}', '',
         '> [!summary] At a glance']
    if LOC.get(f'{hid} Description'):
        L += [f'> *{LOC[f"{hid} Description"]}*']
    L += [f'> **Cost** {cost_line(t0["cost"])} · **XP to level 20** {total_xp:,} (×{fmt(scale)} of Quincy, [[Costs and XP#Hero XP|hero XP]])',
          f'> **Placed on** {", ".join(placement(t0))} · **Range** {fmt(ms.get("range"))} · **Damage** {fmt(ms.get("damage", "—"))} · '
          f'**Pierce** {fmt(ms.get("pierce", "—"))} · **Cooldown** {fmt(ms.get("cooldown", "—"))}s · **Camo** {"✓" if ms.get("camo") else "✗"}', '',
          ] + pop_section('hero', hid) + [
          '## Stats by level', '',
          'Main attack only; open a level card below for everything. XP is the total from level 1, before Monkey Knowledge. '
          'Terms: [[Reading Stat Blocks]].', '',
          '| Lvl | XP | Damage | Pierce | Cooldown (s) | Range | Camo | What it adds |', '|---|---|---|---|---|---|---|---|']
    total, totals = 0, []
    for i, (t, xp) in enumerate(levels, 1):
        total += xp
        totals.append(total)
        m = main_stats(t)
        L.append(f'| **{i}** | {total:,} | {fmt(m.get("damage", "—"))} | {fmt(m.get("pierce", "—"))} | {fmt(m.get("cooldown", "—"))} | '
                 f'{fmt(m.get("range", "—"))} | {"✓" if m.get("camo") else "✗"} | {LOC.get(f"{hid} Level {i} Description", "")} |')
    L += ['', '## Levels', '', '%% col-start %%']
    groups = [range(1, 8), range(8, 15), range(15, len(lv) + 1)]
    prev = None
    flats = [F.flatten(t) for t in lv]
    for g in groups:
        L += ['%% col-break:33,b:blue-soft,sb:1,bc:blue %%']
        for i in g:
            fl = flats[i - 1]
            body = card_picture(f'BTD6 {disp} L{i}.png') + [f'*{LOC.get(f"{hid} Level {i} Description", "")}*', f'XP for this level {levels[i - 1][1]:,} · total {totals[i - 1]:,}', '']
            if i > 1:
                body += ['**Changes**'] + ([f'- {b}' for b in delta_bits(flats[i - 2], fl)] or ['- none in the model']) + ['']
            body += [f'> [!abstract]- Full stats level {i}'] + quote(full_lines(fl))
            L += [f'> [!info]- Level {i} · {totals[i - 1]:,} XP'] + quote(body) + ['']
    L += ['%% col-end %%']
    L += linked_section('Heroes')
    write(f'Heroes/{safe(disp)}.md', '\n'.join(add_picture(L, disp)))
    xs = [x for _, x in levels]
    return dict(front, file=disp, id=hid, image=image_name(disp), xp_lv2=xs[1], xp_lv10=sum(xs[:10]), xp_lv20=sum(xs))


# ---------------------------------------------------------------- bloons
def children(b):
    for beh in items(b.get('behaviors')):
        if beh.get('$type') == 'SpawnChildrenModel':
            return [c for c in (o(beh.get('children')) or [])]
    return []


_rbe = {}


def rbe(bid):
    if bid not in _rbe:
        b = BLOONS[bid]
        _rbe[bid] = b.get('maxHealth', 1) + sum(rbe(c) for c in children(b) if c in BLOONS)
    return _rbe[bid]


_leak = {}


def leak(bid):
    if bid not in _leak:
        b = BLOONS[bid]
        _leak[bid] = b.get('leakDamage', 0) + sum(leak(c) for c in children(b) if c in BLOONS)
    return _leak[bid]


def child_text(b):
    from collections import Counter
    c = Counter(children(b))
    return ', '.join(f'{n}× [[{bloon_file(x)}]]' if bloon_file(x) else f'{n}× {x}' for x, n in c.items()) or '—'


BASE_BLOONS = ['Red', 'Blue', 'Green', 'Yellow', 'Pink', 'Black', 'White', 'Purple', 'Lead', 'Zebra', 'Rainbow', 'Ceramic',
               'Moab', 'Bfb', 'Zomg', 'Ddt', 'Bad', 'Golden']
BOSSES = ['Bloonarius', 'Lych', 'Vortex', 'Dreadbloon', 'Phayze', 'Blastapopoulos', 'Diamondback']


def bloon_name(base):
    return LOC.get(base, base)


def bloon_file(bid):
    b = BLOONS.get(bid)
    if not b:
        return None
    base = b.get('baseId')
    return bloon_name(base) + (' Bloon' if base in BASE_BLOONS[:12] or base == 'Golden' else '') if base in BASE_BLOONS else None


def variant_label(b):
    v = [x for x, f in (('Camo', 'isCamo'), ('Regrow', 'isGrow'), ('Fortified', 'isFortified')) if b.get(f)]
    extra = b['_name'][len(b['baseId']):]
    for w in ('Camo', 'Regrow', 'Fortified'):
        extra = extra.replace(w, '')
    return ' + '.join(([extra] if extra else []) + v) or 'normal'


def speed_text(s):
    return f'{fmt(s)} ({fmt(s / 25)}× red)'


def who_pops(props):
    """Section for a bloon note: which towers/heroes can pop a bloon with these properties, and who helps."""
    if not props:
        return ['', '## Who can pop it', '', 'Every damage type can. Its **camo** variants need camo detection: '
                'see [[Damage and Immunities#Help with Camo]] and the Camo column in [[Damage and Immunities#Who pops what]].']
    L = ['', '## Who can pop it', '',
         f'Needs **{" + ".join(props)}** in one damage source' + (' that can target camo' if 'Camo' in props else '')
         + '. Cheapest own upgrades per tower; [[Damage and Immunities]] explains the types.', '',
         '%% col-start %%', '%% col-break:50,b:green-soft,sb:1,bc:green %%', '| Tower | Pops it |', '|---|---|']
    never = []
    for tid in POP:
        x = tower_pops(tid, props)
        if x:
            L.append(f'| [[{FILES[tid]}]] | {"base tower" if x == "✓" else x} |')
        else:
            never.append(f'[[{FILES[tid]}]]')
    L += ['', '**Heroes** ' + ' · '.join(f'[[{FILES[h]}]] {"✓" if lv == 1 else f"lvl {lv}"}'
                                        for h in HPOP for lv in [hero_pops(h, props)] if lv)]
    if never:
        L += ['', '**Never on their own** ' + ' · '.join(never)]
    L += ['%% col-break:50,b:yellow-soft,sb:1,bc:yellow %%', '**Help from other towers**', '']
    L += [help_line(h, props) for h in help_for(props)] or ['- none']
    return L + ['%% col-end %%']


def first_rounds_text(base):
    fr = first_rounds(base)
    if not fr:
        return ' · **Rounds** not in standard rounds 1–100'
    parts = [f'[[Rounds#Rounds {(fr["any"] - 1) // 20 * 20 + 1}–{(fr["any"] - 1) // 20 * 20 + 20}|round {fr["any"]}]]']
    parts += [f'{w.lower()} {fr[w]}' for w, _ in TRAITS if w in fr]
    abr = first_rounds(base, ROUNDSETS['AlternateRoundSet']['rounds'][:100])
    if abr:
        parts.append(f'[[Alternate Bloons Rounds#Rounds {(abr["any"] - 1) // 20 * 20 + 1}–{(abr["any"] - 1) // 20 * 20 + 20}|ABR {abr["any"]}]]')
    return ' · **First seen** ' + ' · '.join(parts)


def bloon_note(base):
    vs = [b for b in BLOONS.values() if b.get('baseId') == base and b.get('legendsType', -1) == -1]
    vs.sort(key=lambda b: (len(b['_name']), b['_name']))
    b0 = BLOONS[base]
    disp = bloon_file(base)
    imm = flags(b0.get('bloonProperties', 0))
    moab = bool(b0.get('isMoab'))
    front = {'tags': ['btd6/bloon', 'btd6/bloon/moab' if moab else 'btd6/bloon/basic'],
             'health': b0.get('maxHealth'), 'rbe': rbe(base), 'speed': b0.get('speed'),
             'layer': b0.get('layerNumber'), 'immune_to': imm, 'children': children(b0),
             'leak_lives': int(leak(base))}
    L = [fm(front), '', f'# {disp}', '', f'[[Bloons TD 6]] › [[Bloons]] · {"MOAB-class" if moab else "Bloon"} · game data v{VERSION}', '',
         '> [!summary] At a glance',
         f'> **Health** {b0.get("maxHealth")} · **RBE** {rbe(base):,} (health of it and everything inside) · **Speed** {speed_text(b0.get("speed", 0))}',
         f'> **Pops into** {child_text(b0)}',
         f'> **Immune to** {", ".join(imm) + " damage" if imm else "nothing"} ([[Damage and Immunities]]) · **Leak** {int(leak(base)):,} lives',
         f'> **Cash per pop** ${fmt(next((x.get("cash", 0) for x in items(b0.get("behaviors")) if x.get("$type") == "DistributeCashModel"), 0))}'
         + first_rounds_text(base), '',
         '## Variants', '', '| Variant | Health | RBE | Speed | Pops into | Leak |', '|---|---|---|---|---|---|']
    for b in vs:
        L.append(f'| {variant_label(b)} | {b.get("maxHealth")} | {rbe(b["_name"]):,} | {fmt(b.get("speed"))} | {child_text(b)} | {int(leak(b["_name"])):,} |')
    grow = next((x for x in items(BLOONS.get(base + 'Regrow', {}).get('behaviors')) if x.get('$type') == 'GrowModel'), None)
    notes = []
    if grow:
        notes.append(f'- **Regrow** grows back one layer every {fmt(grow.get("rate"))}s, up to the layer it started as.')
    if any(b.get('isFortified') for b in vs):
        f = next(b for b in vs if b.get('isFortified') and not b.get('isCamo') and not b.get('isGrow'))
        notes.append(f'- **Fortified** health {b0.get("maxHealth")} → {f.get("maxHealth")}.')
    if any(b.get('isCamo') for b in vs):
        notes.append('- **Camo** only towers with camo detection can target it.')
    spawned = {c for b in BLOONS.values() for c in children(b)}
    always_camo = b0.get('isCamo') or (base not in spawned and base + 'Camo' in spawned)  # DDTs only ever spawn as camo
    L += who_pops(imm + (['Camo'] if always_camo else []))
    ROOT_LABEL[0] = 'Bloon'
    L += ['', '%% col-start %%', '%% col-break:50,b:red-soft,sb:1,bc:red %%',
          '> [!info]- Variant properties'] + quote(notes or ['- no variants'])
    L += ['%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '> [!abstract]- Behaviours in the game data'] + quote(full_lines(F.flatten(b0)))
    L += ['%% col-end %%']
    ROOT_LABEL[0] = 'Tower'
    write(f'Bloons/{safe(disp)}.md', '\n'.join(add_picture(L, disp)))
    return dict(front, file=disp, kind='MOAB' if moab else 'Bloon', id=base, image=image_name(disp))


def boss_note(boss):
    tiers = [BLOONS.get(f'{boss}{i}') for i in range(1, 6)]
    elite = [BLOONS.get(f'{boss}Elite{i}') for i in range(1, 6)]
    if not tiers[0]:
        return None
    disp = LOC.get(boss, boss)
    ROOT_LABEL[0] = 'Boss'
    front = {'tags': ['btd6/bloon', 'btd6/boss'], 'health_t1': tiers[0].get('maxHealth'),
             'health_t5': tiers[4].get('maxHealth') if tiers[4] else None,
             'elite_health_t1': elite[0].get('maxHealth') if elite[0] else None,
             'elite_health_t5': elite[4].get('maxHealth') if elite[4] else None,
             'speed': tiers[0].get('speed')}
    front = {k: v for k, v in front.items() if v is not None}
    L = [fm(front), '', f'# {disp}', '', f'[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v{VERSION}', '']
    info = LOC.get(f'{boss}InfoPanelDescription')
    L += ['> [!summary] At a glance'] + [f'> {x.strip()}' for x in (info or '').split('•') if x.strip()]
    L += [f'> **Tier 1** {tiers[0].get("maxHealth"):,} HP · **Tier 5** {tiers[4].get("maxHealth"):,} HP · **Speed** {speed_text(tiers[0].get("speed", 0))}'
          if tiers[4] else f'> **Tier 1** {tiers[0].get("maxHealth"):,} HP', '']
    L += ['## Stats by tier', '', '| Tier | Health | Speed | Elite health | Elite speed |', '|---|---|---|---|---|']
    for i, (n, e) in enumerate(zip(tiers, elite), 1):
        if n:
            L.append(f'| **{i}** | {n.get("maxHealth"):,} | {fmt(n.get("speed"))} | {e.get("maxHealth", 0):,} | {fmt(e.get("speed"))} |' if e
                     else f'| **{i}** | {n.get("maxHealth"):,} | {fmt(n.get("speed"))} | — | — |')
    parts = sorted({b['baseId'] for b in BLOONS.values() if b.get('baseId', '').startswith(boss) and b.get('baseId') != boss}
                   | {b['_name'].rstrip('12345').replace('Elite', '') for b in BLOONS.values()
                      if b['_name'].startswith(boss) and not re.fullmatch(boss + r'(Elite)?\d', b['_name'])})
    extra = [p for p in parts if p not in (boss,)]
    if extra:
        L += ['', '**Other parts in the data**: ' + ', '.join(extra)]

    def cards(models, prefix, first_vs=None):
        out, prev = [], first_vs
        for i, n in enumerate(models, 1):
            if not n:
                continue
            fl = F.flatten(n)
            body = []
            if prev is not None:
                body += ['**Changes**'] + ([f'- {b}' for b in delta_bits(prev, fl)] or ['- only health/speed']) + ['']
            body += [f'> [!abstract]- Full behaviour {prefix.lower()} {i}'] + quote(full_lines(fl))
            out += [f'> [!info]- {prefix} {i} · {n.get("maxHealth"):,} HP'] + quote(body) + ['']
            prev = fl
        return out
    L += ['', '## Tiers', '', 'Each card compares with the tier before; Elite 1 compares with normal tier 1.', '',
          '%% col-start %%', '%% col-break:50,b:red-soft,sb:1,bc:red %%', '**Normal**', ''] + card_picture(image_name(disp)) + [''] \
        + cards(tiers, 'Tier')
    if elite[0]:
        L += ['%% col-break:50,b:purple-soft,sb:1,bc:purple %%', '**Elite**', ''] + card_picture(f'BTD6 {disp} Elite.png') + [''] \
            + cards(elite, 'Elite', F.flatten(tiers[0]))
    L += ['%% col-end %%']
    ROOT_LABEL[0] = 'Tower'
    write(f'Bosses/{safe(disp)}.md', '\n'.join(add_picture(L, disp)))
    return dict(front, file=disp, id=boss, image=image_name(disp))


# ---------------------------------------------------------------- rounds
ROUNDSETS = json.load(open(os.path.join(os.path.dirname(FLAT), 'roundsets.json')))
ROUNDS = ROUNDSETS['DefaultRoundSet']['rounds'][:100]
# Cash rules that live in the game code, as documented by Blooncyclopedia (Module:BTD6 rounds):
END_BONUS = 100          # end of round pays $100 + round number
SMALL_AFTER_80 = {'Red': 1, 'Blue': 2, 'Green': 3, 'Yellow': 4, 'Pink': 5, 'Black': 6, 'White': 6, 'Purple': 6,
                  'Zebra': 7, 'Lead': 7, 'Rainbow': 8}  # from round 81 bloons below Ceramic pay less


_cash = {}


def bloon_cash(bid):
    """Cash for destroying a bloon and everything in it: each bloon pays its DistributeCash value (game data)."""
    if bid not in _cash:
        b = BLOONS[bid]
        own = next((x.get('cash', 0) for x in items(b.get('behaviors')) if x.get('$type') == 'DistributeCashModel'), 0)
        _cash[bid] = own + sum(bloon_cash(c) for c in children(b) if c in BLOONS)
    return _cash[bid]


def income_mult(rs, rnd):
    """Pop-cash multiplier for a round, from the round set's linked income set (game data)."""
    for t in rs['income']:
        if rnd <= t['threshold']:
            return t['multiplier']
    return rs['finalMultiplier']


def round_cash(rs, rnd, groups):
    pops = sum(n * (SMALL_AFTER_80[BLOONS[b]['baseId']] if rnd > 80 and BLOONS[b]['baseId'] in SMALL_AFTER_80 else bloon_cash(b))
               for b, n in groups.items()) * income_mult(rs, rnd)
    return pops, END_BONUS + rnd
TRAITS = [('Camo', 'isCamo'), ('Regrow', 'isGrow'), ('Fortified', 'isFortified')]


def bloon_props(bid, top=True):
    """Popping-relevant properties of a bloon and everything inside it."""
    b = BLOONS[bid]
    own = set(flags(b.get('bloonProperties', 0))) | ({'Camo'} if b.get('isCamo') else set())
    inner = set().union(*(bloon_props(c) for c in children(b) if c in BLOONS)) if children(b) else set()
    return own | inner


def variant_words(b):
    return ', '.join(w.lower() for w, f in TRAITS if b.get(f))


def round_info(i, rounds=None):
    rounds = rounds or ROUNDS
    groups = {}
    for gr in rounds[i - 1]['bloonGroups']:
        groups[gr['bloon']] = groups.get(gr['bloon'], 0) + gr['count']
    end = max(gr['start'] + gr['duration'] for gr in rounds[i - 1]['bloonGroups'])
    top = set().union(*(set(flags(BLOONS[b].get('bloonProperties', 0))) | ({'Camo'} if BLOONS[b].get('isCamo') else set())
                        for b in groups))
    allp = set().union(*(bloon_props(b) for b in groups))
    return groups, sum(rbe(b) * n for b, n in groups.items()), end, top, allp


def rounds_note(set_name, title, rel, intro):
    rs = ROUNDSETS[set_name]
    rounds = rs['rounds'][:100]
    L = ['---', 'tags:', '  - btd6/reference', '---', f'# {title}', '',
         f'[[Bloons TD 6]] › {title} · also: ' + ('[[Alternate Bloons Rounds]]' if set_name == 'DefaultRoundSet' else '[[Rounds]]')
         + ', [[Bloons]], [[Damage and Immunities]]', '',
         f'> [!summary] {title} 1–100', f'> {intro}',
         '> **RBE** = total damage needed to clear the round (every layer of every bloon). **Length** = seconds until the last bloon spawns, '
         'at normal speed. **RBE/s** = RBE ÷ length, how hard the round pushes.',
         '> **Cash** = pops + end-of-round bonus, for popping everything; **Total** = all cash from round 1 up to here (starting cash, '
         'farms and other income not included). Pop cash falls to ×0.5 after round 50, ×0.2 after 60 and ×0.1 after 85 (income set in the game data); '
         'the end-of-round bonus ($100 + round) and lower cash for small bloons after round 80 are code-side rules '
         'documented by Blooncyclopedia.',
         '> **Needs** = what your defence must handle: **bold** if bloons with it spawn directly, *italic* if it only shows up inside '
         'other bloons (e.g. Zebras inside Ceramics need Black and White popping). Who can pop what: [[Damage and Immunities#Who pops what]].',
         '> From round 81 the game also speeds bloons up and gives MOAB-class bloons extra health (code-side, documented by Blooncyclopedia); RBE here is the unscaled value.', '',
         ' · '.join(f'[[#Rounds {a}–{a + 19}]]' for a in range(1, 101, 20)), '']
    total_cash = 0
    for i in range(1, len(rounds) + 1):
        if i % 20 == 1:
            L += [f'## Rounds {i}–{i + 19}', '', '| Round | Bloons | RBE | Length | RBE/s | Cash | Total | Needs |', '|---|---|---|---|---|---|---|---|']
        groups, total, end, top, allp = round_info(i, rounds)
        pops, bonus = round_cash(rs, i, groups)
        total_cash += pops + bonus
        cells = []
        for b, n in groups.items():
            bl = BLOONS[b]
            f = bloon_file(bl['baseId'])
            short = LOC.get(bl['baseId'], bl['baseId'])
            v = variant_words(bl)
            cells.append(f'{n}× [[{f}\\|{short}]]' + (f' {v}' if v else ''))
        needs = [f'**{p}**' if p in top else f'*{p}*' for p in PROPS if p in allp]
        moab = [LOC.get(BLOONS[b]['baseId'], b) for b in groups if BLOONS[b].get('isMoab')]
        if moab:
            needs.append('MOAB-class (' + ', '.join(dict.fromkeys(moab)) + ')')
        L.append(f'| **{i}** | {" · ".join(cells)} | {total:,} | {end:.1f}s | {total / max(end, 1):,.0f} | '
                 f'{money(round(pops + bonus))} ({money(round(pops))} + {money(bonus)}) | {money(round(total_cash))} | {" · ".join(needs) or "—"} |')
        if i % 20 == 0:
            L.append('')
    write(rel, '\n'.join(L))


def first_rounds(base, rounds=None):
    """First round with this bloon, and with each variant trait."""
    rounds = rounds or ROUNDS
    out = {}
    for i in range(1, len(rounds) + 1):
        for gr in rounds[i - 1]['bloonGroups']:
            b = BLOONS[gr['bloon']]
            if b.get('baseId') != base:
                continue
            out.setdefault('any', i)
            for w, f in TRAITS:
                if b.get(f):
                    out.setdefault(w, i)
    return out


def base_file(folder, props, order):
    L = ['filters:', '  and:', f'    - file.inFolder("Games/Bloons TD 6/{folder}")', 'properties:']
    for k, label in props.items():
        L += [f'  note.{k}:', f'    displayName: {label}']
    L += ['views:', '  - type: table', '    name: All', '    order:', '      - file.name'] + [f'      - {k}' for k in props]
    L += ['    sort:', f'      - property: {order}', '        direction: ASC']
    write(f'{folder}.base', '\n'.join(L))


def link(r):
    f = r['file']
    plain = re.sub(r' \(BTD6\)$', '', f)
    return f'[[{f}|{plain}]]' if plain != f else f'[[{f}]]'


def index_notes(trows, hrows, brows, boss_rows):
    cats = ['Primary', 'Military', 'Magic', 'Support']
    L = ['---', 'tags:', '  - btd6/index', '---', '# Towers', '',
         '[[Bloons TD 6]] › Towers · also: [[Heroes]], [[Bloons]], [[Reading Stat Blocks]]', '',
         f'> [!summary] {len(trows)} towers, one note each',
         '> Each note has a stats-by-tier table, every upgrade with its price on all four difficulties, XP to unlock, '
         'the stat changes, full stats, and what every crosspath adds. Paragons at the bottom where the tower has one.',
         '> ' + ' · '.join(f'{c}: `{sum(r["category"] == c for r in trows)}`' for c in cats), '',
         '![[Towers.base]]', '', '%% col-start %%']
    for c, col in zip(cats, ['blue', 'red', 'purple', 'green']):
        L += [f'%% col-break:25,b:{col}-soft,sb:1,bc:{col} %%', f'## {c}']
        L += [f'- {link(r)} {money(r["cost"])}' for r in trows if r['category'] == c]
    L += ['%% col-end %%']
    write('Towers.md', '\n'.join(L))

    L = ['---', 'tags:', '  - btd6/index', '---', '# Heroes', '',
         '[[Bloons TD 6]] › Heroes · also: [[Towers]], [[Costs and XP#Hero XP]]', '',
         f'> [!summary] {len(hrows)} heroes, one note each',
         '> A stats-by-level table (XP, damage, pierce, cooldown, range, camo, what each level adds), then all 20 levels as collapsed cards with the stat changes and full stats.', '',
         '![[Heroes.base]]', '']
    L += [f'- {link(r)} · {r.get("role", "")} · {money(r["cost"])} · XP ×{fmt(r["xp_scale"])}' for r in hrows]
    write('Heroes.md', '\n'.join(L))

    L = ['---', 'tags:', '  - btd6/index', '---', '# Bloons', '',
         '[[Bloons TD 6]] › Bloons · also: [[Damage and Immunities]]', '',
         f'> [!summary] {len(brows)} bloon types and {len(boss_rows)} bosses',
         '> **Health** = hits to pop that layer. **RBE** (red bloon equivalent) = health of the bloon plus everything inside it, '
         'i.e. total damage to clear it. **Speed** in game units/s; a red is 25. **Leak** = lives lost if it gets through whole.', '',
         '![[Bloons.base]]', '', '%% col-start %%', '%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '## Bloons',
         '| Bloon | Health | RBE | Speed | Immune |', '|---|---|---|---|---|']
    L += [f'| {link(r)} | {r["health"]:,} | {r["rbe"]:,} | {fmt(r["speed"])} | {", ".join(r["immune_to"]) or "—"} |' for r in brows if r['kind'] == 'Bloon']
    L += ['%% col-break:50,b:red-soft,sb:1,bc:red %%', '## MOAB-class',
          '| Bloon | Health | RBE | Speed | Leak |', '|---|---|---|---|---|']
    L += [f'| {link(r)} | {r["health"]:,} | {r["rbe"]:,} | {fmt(r["speed"])} | {r["leak_lives"]:,} |' for r in brows if r['kind'] == 'MOAB']
    L += ['%% col-end %%', '', '## Bosses', '', '| Boss | Tier 1 HP | Tier 5 HP | Elite 1 HP | Elite 5 HP | Speed |', '|---|---|---|---|---|---|']
    L += [f'| {link(r)} | {r.get("health_t1", 0):,} | {r.get("health_t5", 0):,} | {r.get("elite_health_t1", 0):,} | {r.get("elite_health_t5", 0):,} | {fmt(r.get("speed"))} |' for r in boss_rows]
    write('Bloons.md', '\n'.join(L))

    # damage types reference: which bloons have which immunity, which towers start unable to hit them
    L = ['---', 'tags:', '  - btd6/reference', '---', '# Damage and Immunities', '',
         '[[Bloons TD 6]] › Damage and Immunities · also: [[Reading Stat Blocks]]', '',
         '> [!summary] How it works',
         '> Every damage source lists bloon properties it **can\'t damage**. Every bloon has properties. '
         'If they overlap, that hit does not damage the bloon. '
         'Upgrades often remove a property from the list, e.g. Juggernaut can then pop Lead.', '',
         '| Property | Bloons that have it |', '|---|---|']
    for flag in ['Lead', 'Black', 'White', 'Purple', 'Frozen']:
        bl = [link(r).replace('|', '\\|') for r in brows if flag in r['immune_to']]
        if flag == 'Frozen':
            bl = ['any bloon frozen by an ice attack']
        L.append(f'| **{flag}** | {", ".join(bl) or "—"} |')
    L += ['', 'Black bloons are immune to explosions, White to cold, Purple to energy, fire and plasma, Lead to sharp. '
          'The game stores only the property flags above; names like "Sharp" are the community labels for common combinations '
          '(Sharp = can\'t damage Lead and Frozen).', '',
          '**Camo** is not a damage property: a tower needs camo detection to target camo bloons at all '
          '(shown as `camo ✓/✗` on each attack). **Fortified** raises a bloon\'s health (see each bloon note).', '',
          '## Who pops what', '',
          '✓ = the base tower can. Otherwise the cheapest upgrade states that can (any damage source of the tower, abilities included); '
          '✗ = never on its own, needs help from below.', '',
          '| Tower | ' + ' | '.join(PROPS) + ' |', '|---|' + '---|' * len(PROPS)]
    for r in trows:
        cells = []
        for p in PROPS:
            x = tower_pops(r['id'], [p])
            cells.append('✓' if x == '✓' else (', '.join(re.findall(r'\d-\d-\d', x)) if x else '✗'))
        L.append(f'| {link(r).replace("|", "\\|")} | ' + ' | '.join(cells) + ' |')
    L += ['', '| Hero | ' + ' | '.join(PROPS) + ' |', '|---|' + '---|' * len(PROPS)]
    for r in hrows:
        cells = []
        for p in PROPS:
            lv = hero_pops(r['id'], [p])
            cells.append('✓' if lv == 1 else (f'lvl {lv}' if lv else '✗'))
        L.append(f'| {link(r)} | ' + ' | '.join(cells) + ' |')
    L += ['', 'Bloons with two properties (Zebra: Black + White, DDT: Lead + Black + camo) need one damage source that covers both; '
          'their notes list exactly who can.', '']
    for p in PROPS:
        L += [f'## Help with {p}', '', f'Effects from other towers and heroes that let towers pop **{p}** bloons'
              + (' (see camo bloons)' if p == 'Camo' else '') + '. Cheapest upgrade state or hero level first.', '']
        L += [help_line(h, [p]) for h in help_for([p])] + ['']
    write('Reference/Damage and Immunities.md', '\n'.join(L))

    L = ['---', 'tags:', '  - btd6/reference', '---', '# Costs and XP', '',
         '[[Bloons TD 6]] › Costs and XP', '', '## Difficulty prices', '',
         'The game stores the **Medium** price. Other difficulties use a multiplier and round to $5:', '',
         '`price = 5 × (round((medium / 5 − 1) × multiplier) + 1)`', '',
         '| Difficulty | Multiplier | $200 tower | $1,000 upgrade |', '|---|---|---|---|']
    for d, m in zip(TIERS, MULT):
        L.append(f'| {d} | ×{m} | {money(diff_cost(200, m))} | {money(diff_cost(1000, m))} |')
    L += ['', 'Formula from Blooncyclopedia (it matches the in-game prices, e.g. $140 → $165 on Impoppable); not checked in the game code. '
          'Monkey Knowledge and hero discounts come on top.', '',
          '## Hero XP', '', 'XP each hero level needs, from the game data (each level is an upgrade with an XP cost). '
          'Heroes share one curve scaled up or down; **XP scale** compares a hero\'s total to Quincy\'s (above 1 levels slower).', '',
          '| Hero | XP scale | Level 2 | Level 10 (total) | Level 20 (total) |', '|---|---|---|---|---|']
    for r in sorted(hrows, key=lambda r: r['xp_scale']):
        L.append(f'| {link(r)} | ×{fmt(r["xp_scale"])} | {r["xp_lv2"]:,} | {r["xp_lv10"]:,} | {r["xp_lv20"]:,} |')
    write('Reference/Costs and XP.md', '\n'.join(L))


if __name__ == '__main__':
    shop = [o(x)['towerId'] for x in items(R['towerSet'])]
    heroes = [o(x)['towerId'] for x in items(R['heroSet'])]
    skipped = [t for t in shop + heroes if f'{t} Description' not in LOC]
    shop = [t for t in shop if t not in skipped]
    heroes = [h for h in heroes if h not in skipped]
    precompute(shop, heroes)
    trows = [tower_note(t) for t in shop]
    hrows = [hero_note(h) for h in heroes]
    brows = [bloon_note(b) for b in BASE_BLOONS if b in BLOONS]
    boss_rows = [r for r in (boss_note(b) for b in BOSSES) if r]
    json.dump({'towers': trows, 'heroes': hrows, 'bloons': brows, 'bosses': boss_rows, 'skipped': skipped},
              open(os.path.join(OUT, '.generator', 'index.json'), 'w'), indent=1, default=str)
    base_file('Towers', {'category': 'Category', 'cost': 'Cost (Medium)', 'range': 'Range', 'damage': 'Damage',
                         'pierce': 'Pierce', 'cooldown': 'Cooldown (s)', 'camo': 'Camo', 'cant_damage': "Can't damage"}, 'category')
    base_file('Heroes', {'role': 'Role', 'cost': 'Cost (Medium)', 'xp_scale': 'XP scale', 'range': 'Range',
                         'damage': 'Damage', 'pierce': 'Pierce', 'cooldown': 'Cooldown (s)', 'camo': 'Camo'}, 'cost')
    base_file('Bloons', {'health': 'Health', 'rbe': 'RBE', 'speed': 'Speed', 'immune_to': 'Immune to',
                         'leak_lives': 'Leak (lives)'}, 'rbe')
    index_notes(trows, hrows, brows, boss_rows)
    paragons_note(trows)
    rounds_note('DefaultRoundSet', 'Rounds', 'Reference/Rounds.md',
                'From the game\'s `DefaultRoundSet`: the rounds of normal games.')
    import strategy  # CHIMPS, tower roles, setup checks
    strategy.build(globals())
    rounds_note('AlternateRoundSet', 'Alternate Bloons Rounds', 'Reference/Alternate Bloons Rounds.md',
                'From the game\'s `AlternateRoundSet`: the Alternate Bloons Rounds mode, with harder and differently mixed rounds.')
    # overwrite in place (deleting whole folders confuses Obsidian's file watcher); only drop notes no longer generated
    for folder in ('Towers', 'Heroes', 'Bloons', 'Bosses'):
        for f in os.listdir(os.path.join(OUT, folder)):
            p = os.path.normpath(os.path.join(OUT, folder, f))
            if f.endswith('.md') and p not in WRITTEN:
                os.remove(p)
                print('removed stale', p)
    print('towers', len(trows), 'heroes', len(hrows), 'bloons', len(brows), 'bosses', len(boss_rows), 'skipped', skipped)
