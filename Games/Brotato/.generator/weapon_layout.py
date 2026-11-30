# Rebuilds Brotato weapon notes as a tier grid (Advanced Multi Column): columns = tiers, rows = Base / Cursed / Meca.
# Usage: python3 -I weapon_layout.py <extracted Brotato.pck dir> <Weapons notes dir>
# Text of the old Stats/Effects/Cursed sections is cached in sections.json on the first run (the notes are then rewritten),
# meca and effect-damage numbers are recomputed from game data every run. Formulas: dlcs/dlc_1 curse_item, dlcs/dlc_2 apply_meca_power.
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import glob, json, math, re, tres

X, NOTES = sys.argv[1], sys.argv[2]; tres.ROOT = X
CACHE = os.path.join(HERE, 'sections.json')
CW, CB = 0.10, 1.10                     # curse roll: 40 base ±30 random, +2/wave for 20 waves
R_LO, R_HI = 1, 8                       # R8 = where the meca stat bonus maxes out
power = lambda r: r * (r + 1) // 2      # parts spent 1+2+…+r = meca power
NAMES = {'cactus_mace': 'Cacti Club', 'dagger': 'Thief Dagger', 'flaming_knuckles': 'Flaming Brass Knuckles',
         'vorpal_sword': 'Bloody Vorpal', 'captains_sword': 'Captains Sword', 'smg': 'Smg'}
STRUCTS = ('turret_effect.gd', 'dart_trap_effect.gd', 'structure_effect.gd')
NO = 'no boost'

# ---------- game formulas ----------
def stepify(v, s): return math.floor(v / s + 0.5) * s
ceil = lambda v: int(math.ceil(v))
def boost(st, dm, cm):
    return dict(damage=ceil(st.get('damage', 0) * (1.0 + dm)), crit=stepify(st.get('crit_damage', 1.5) * (1.0 + cm), 0.1),
                scaling=[(n, v * (1.0 + dm)) for n, v in st.get('scaling_stats', [])],
                life=stepify(st.get('lifesteal', 0) * (1.0 + dm), 0.01))
curse = lambda st, m: boost(st, m, m / 5.0)
meca = lambda st, r: boost(st, 0.03 * power(r), 0.02 * power(r))
stat_name = lambda n: n.replace('stat_', '').replace('_', ' ').capitalize()
pct = lambda v: f'{round(v * 100)}%'
crit = lambda v: f'×{round(v, 1):g}'
rng = lambda a, b: f'`{a}`' if a == b else f'`{a} → {b}`'
scal = lambda a, b: ', '.join(f'{pct(x[1])} → {pct(y[1])} {stat_name(x[0])}' for x, y in zip(a, b))

def struct_label(e):
    scene = (e.get('scene') or {}).get('_path', '')
    return os.path.basename(scene).rsplit('.', 1)[0].replace('_', ' ').capitalize() or 'Structure'

def meca_effects(e):
    """[(label, text)] meca R1 → R8 for one weapon effect that has its own damage."""
    s, out = e.get('_script'), []
    def dm(lab, st):
        a, b = meca(st, R_LO), meca(st, R_HI)
        out.append((lab, f'damage {rng(a["damage"], b["damage"])}' + (f' · {scal(a["scaling"], b["scaling"])}' if a['scaling'] else '')))
    if s in STRUCTS and e.get('stats'):
        lab, st, sub = struct_label(e), e['stats'], e.get('effects') or []
        if e.get('spawn_cooldown', -1) > 0:
            out.append((lab, 'spawns `+3% → +108%` faster')); dm(lab, st)
        elif st.get('scaling_stats'): dm(lab, st)
        elif sub and sub[0].get('_script') == 'burning_effect.gd':
            for n, v in sub[0]['burning_data'].get('scaling_stats', []):
                out.append((lab, f'burn scaling {pct(v * 1.03)} → {pct(v * 2.08)} {stat_name(n)}'))
        elif not sub: out.append((lab, 'fires `+3% → +108%` faster'))
    elif s == 'spawn_structure_every_killed_enemies_effect.gd' and (e.get('structure_effect') or {}).get('stats'):
        out += meca_effects(e['structure_effect'])
    elif s in ('burning_effect.gd', 'carbon_bow_stat_effect.gd') and e.get('burning_data'): out.append(('Burning', NO))
    elif s == 'projectiles_on_hit_effect.gd' and e.get('weapon_stats'): out.append(('Projectiles on hit', NO))
    elif s == 'fire_puddle_on_hit_effect.gd': out.append(('Fire puddle', NO))
    if s == 'carbon_bow_stat_effect.gd' and (e.get('structure_effect') or {}).get('stats'):
        out.append((struct_label(e['structure_effect']), NO))
    if s in ('exploding_effect.gd', 'delayed_exploding_effect.gd'): out.append(('Explosion', 'follows weapon damage'))
    return out

# ---------- old-layout parsing (first run only) ----------
def table(lines):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if not re.match(r'^\|[-| ]+\|$', l.strip())]
    return rows[0], rows[1:]

def blocks(text):  # -> list of ('table', head, rows) | ('line', str)
    out, buf = [], []
    for l in text.split('\n') + ['']:
        if l.startswith('|'): buf.append(l); continue
        if buf: out.append(('table',) + table(buf)); buf = []
        if l.strip(): out.append(('line', l))
    return out

def by_tier(head, rows, prefix=''):
    """Effect tables -> {tier: [(label, text)]} for both layouts the old generator used."""
    res = {}
    if head[:2] == ['Tier', 'Effect']:                                    # Tier | Effect | Details
        for r in rows:
            res.setdefault(r[0], []).append((r[1], '' if r[2] in ('–', '') else r[2]))
    elif head[0] == 'Effect' and head[1].startswith('Tier'):              # Effect | Tier 1 | Tier 2 …
        for r in rows:
            for h, c in zip(head[1:], r[1:]):
                if c in ('', '–'): continue
                res.setdefault(h.split()[1], []).append((r[0], '' if c == '✓' else c))
    elif head[:2] == ['Effect', 'What changes']:                          # Tier 1: name | what | value
        last = None
        for r in rows:
            if r[0]: last = re.match(r'Tier (\d+): (.*)', r[0]).groups()
            res.setdefault(last[0], []).append((f'{last[1]} · {r[1]}', r[2]))
    else: raise ValueError(head)
    return res

def parse_note(body):
    parts = re.split(r'^## (.+)$', body, flags=re.M)
    pre, sec = parts[0], dict(zip(parts[1::2], parts[2::2]))
    d = dict(preamble=pre.rstrip('\n'), all_tiers='', stats={}, effects={}, effect_notes=[], cursed={}, cursed_effects={}, cursed_notes=[],
             after={k: v for k, v in sec.items() if k not in ('Stats per tier', 'Effects per tier', 'Cursed', 'Cursed vs Meca')})
    for b in blocks(sec['Stats per tier']):
        if b[0] == 'line': d['all_tiers'] = b[1]
        else: d['stats'] = {r[0]: dict(zip(b[1][1:], r[1:])) for r in b[2]}
    for b in blocks(sec.get('Effects per tier', '')):
        if b[0] == 'line': d['effect_notes'].append(b[1])
        else:
            for t, v in by_tier(b[1], b[2]).items(): d['effects'].setdefault(t, []).extend(v)
    for b in blocks(sec['Cursed']):
        if b[0] == 'line':
            if b[1].startswith('**Effects when cursed**'):
                m = re.search(r'\((.*)\)', b[1])
                if m: d['cursed_notes'].append(m.group(1).capitalize())
            elif not b[1].startswith('Worst → best roll'): d['cursed_notes'].append(b[1])
        elif b[1][0] == 'Tier': d['cursed'] = {r[0]: dict(zip(b[1][1:], r[1:])) for r in b[2]}
        else:
            for t, v in by_tier(b[1], b[2]).items(): d['cursed_effects'].setdefault(t, []).extend(v)
    return d

# ---------- rendering ----------
def br(s): return s.replace('<br>', '\n')
def eff_lines(items):
    out = []
    for lab, txt in items:
        lab = br(lab).replace('**', '')
        first, *rest = lab.split('\n')
        out.append(f'**{first}**' + (f' {br(txt)}' if txt else ''))
        out += [r.lstrip('· ') for r in rest]
    return out

def grid(cards, colour):
    w = {1: 100, 2: 50, 3: 33, 4: 25}[len(cards)]
    L = ['%% col-start %%']
    for c in cards: L += [f'%% col-break:{w},b:{colour}-soft,sb:1,bc:{colour} %%'] + c
    return L + ['%% col-end %%']

def render(d, tiers):
    ts = [str(t) for t, _ in tiers]
    top_t, top = tiers[-1][0], tiers[-1][1]['stats']
    cb, m8, m10, m12 = curse(top, CB)['damage'], meca(top, R_HI)['damage'], meca(top, 10)['damage'], meca(top, 12)['damage']
    L = [d['preamble'], '']
    # Base
    base = []
    for (_, w), t in zip(tiers, ts):
        st = w['stats']; c_max, m_max = curse(st, CB)['damage'], meca(st, R_HI)['damage']
        s = d['stats'][t]; c = [f'**Tier {t}** · price {s.pop("Price")}', f'Damage {s.pop("Damage")}',
                                f'max: cursed **{c_max}** · meca **{m_max}**']
        c += [f'{k.replace(" (0 attack speed)", "")} {v}' for k, v in s.items() if v not in ('', '–')]
        if d['effects'].get(t): c += ['', '**Effects**'] + eff_lines(d['effects'][t])
        base.append(c)
    # Cursed
    cur = []
    for (t, w), ts_ in zip(tiers, ts):
        s, st = d['cursed'][ts_], w['stats']
        c = [f'**Tier {t}**', f'Damage {s["Damage"]}', f'Scaling {s["Scaling"]}', f'Crit {s["Crit damage"]}', f'Curse stat {s["Curse stat added"]}']
        if st.get('lifesteal', 0) > 0: c.append(f'Lifesteal {pct(curse(st, CW)["life"])} → {pct(curse(st, CB)["life"])}')
        if d['cursed_effects'].get(ts_): c += ['', '**Effects**'] + eff_lines(d['cursed_effects'][ts_])
        cur.append(c)
    # Meca
    mec = []
    for t, w in tiers:
        st = w['stats']; a, b = meca(st, R_LO), meca(st, R_HI)
        c = [f'**Tier {t}**', f'Damage {rng(a["damage"], b["damage"])}']
        if a['scaling']: c.append(f'Scaling {scal(a["scaling"], b["scaling"])}')
        c.append(f'Crit {crit(a["crit"])} → {crit(b["crit"])}')
        if st.get('lifesteal', 0) > 0: c.append(f'Lifesteal {pct(a["life"])} → {pct(b["life"])}')
        eff = list(dict.fromkeys(r for e in w.get('effects', []) for r in meca_effects(e)))
        if eff: c += ['', '**Effects**'] + [f'**{lab}** {txt}' for lab, txt in eff]
        mec.append(c)
    pb = [k for k in ('piercing', 'bounce') if any(w['stats'].get(k, 0) > 0 for _, w in tiers)]
    c_intro = 'Cursed: worst `+10%` → best `+110%` roll, see [[Curse#Curse strength]]. Each effect rolls on its own.'
    m_intro = ('Meca: worst `+3%` → `+108%` damage after 8 mechanizes, and it keeps growing after that, see [[Meca#Meca power]]. '
               'A weapon is cursed **or** meca, never both.' + (f' {" and ".join(pb).capitalize()} unchanged.' if pb else ''))
    at = [d['all_tiers']] if d['all_tiers'] else []
    if len(tiers) == 1:  # one tier: Base | Cursed | Meca side by side, headings inside the cards keep the anchors
        cards = [['### Stats per tier'] + base[0], ['### Cursed'] + cur[0], ['### Meca'] + mec[0]]
        L += ['## Tier ' + ts[0]] + at + [c_intro, m_intro, '', '%% col-start %%']
        for c, col in zip(cards, ('blue', 'pink', 'orange')): L += [f'%% col-break:33,b:{col}-soft,sb:1,bc:{col} %%'] + c
        L += ['%% col-end %%'] + ([''] + d['effect_notes'] if d['effect_notes'] else []) + ([''] + d['cursed_notes'] if d['cursed_notes'] else [])
    else:
        L += ['## Stats per tier'] + at + [''] + grid(base, 'blue') + ([''] + d['effect_notes'] if d['effect_notes'] else [])
        L += ['', '## Cursed', c_intro.replace('Cursed: w', 'W'), ''] + grid(cur, 'pink') + ([''] + d['cursed_notes'] if d['cursed_notes'] else [])
        L += ['', '## Meca', m_intro.replace('Meca: w', 'W'), ''] + grid(mec, 'orange')
    L += ['', 'Cursed also adds the curse stat above. Meca adds +1 evolution and one picked stat per rank instead.']
    for k, v in d['after'].items(): L += ['', f'## {k}', v.strip('\n')]
    return '\n'.join(L).rstrip('\n') + '\n', (top_t, top['damage'], cb, m8, m12)

# ---------- main ----------
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
summary = []
data = glob.glob(f'{X}/weapons/*/*/[1-4]/*_data*.tres') + glob.glob(f'{X}/dlcs/*/weapons/*/*/[1-4]/*_data*.tres')
for dpath in sorted({os.path.dirname(os.path.dirname(p)) for p in data}):
    wid = os.path.basename(dpath); name = NAMES.get(wid, wid.replace('_', ' ').title())
    note = os.path.join(NOTES, name + '.md')
    tiers = [(int(os.path.basename(os.path.dirname(p))), w) for p in sorted(glob.glob(f'{dpath}/[1-4]/*_data*.tres'))
             if (w := tres.load(p)).get('_script') == 'weapon_data.gd']
    if name not in cache: cache[name] = parse_note(open(note).read())
    d = json.loads(json.dumps(cache[name]))  # render mutates
    assert sorted(d['stats']) == [str(t) for t, _ in tiers], (name, list(d['stats']))
    text, s = render(d, tiers)
    open(note, 'w').write(text)
    summary.append((name,) + s)
json.dump(cache, open(CACHE, 'w'), indent=1, ensure_ascii=False)
summary.sort(key=lambda r: (-r[4], r[0]))
print('\n'.join(['| Weapon | Top tier | Base | Cursed best | Meca R8 | Meca R12 |', '|---|---|---|---|---|---|'] +
                [f'| [[{n}]] | {t} | {b} | {c} | **{m}** | {m12} |' for n, t, b, c, m, m12 in summary]))
assert len(summary) == 95, len(summary)
