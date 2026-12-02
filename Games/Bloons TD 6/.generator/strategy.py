"""CHIMPS reference, tower roles and setup checks, built on the data generate.py has loaded.

Called from generate.py as strategy.build(globals()). Hand-written inputs:
- roles.json: tower states per role (judgement, edit freely)
- Setups/*.md: setup notes; their `build:` frontmatter drives the generated check between the
  `%% generated:start %%` / `%% generated:end %%` lines (everything else in the note is left alone)
"""
import json
import os
import re

from popping import BIT, PROPS, Helpers, pops

# Code-side values documented by Blooncyclopedia (not in the model data)
CHIMPS_START_CASH = 650
CHIMPS_FIRST_ROUND = 6
MAP_XP = [('Beginner', 1.0), ('Intermediate', 1.1), ('Advanced', 1.2), ('Expert', 1.3)]


def round_xp(r):
    """Hero XP for finishing round r (Blooncyclopedia's formula)."""
    return 20 * r + 20 if r <= 20 else (40 * r - 380 if r <= 50 else 90 * r - 2880)


def build(G):
    money, write, ROUNDS, round_info, round_cash, ROUNDSETS = (G[k] for k in (
        'money', 'write', 'ROUNDS', 'round_info', 'round_cash', 'ROUNDSETS'))
    TOWERS, POP, HPOP, FILES, LOC, OUT = (G[k] for k in ('TOWERS', 'POP', 'HPOP', 'FILES', 'LOC', 'OUT'))
    tower_variant, upgrade_into, main_stats, fmt = (G[k] for k in ('tower_variant', 'upgrade_into', 'main_stats', 'fmt'))
    hero_levels, diff_cost, PROPS_ = G['hero_levels'], G['diff_cost'], PROPS
    H = Helpers(G['flat'], TOWERS, G['name'])

    def hard(c):
        return diff_cost(c, 1.08)

    # ---- CHIMPS cash: starting cash, then pops + end-of-round bonus from round 6
    rs = ROUNDSETS['DefaultRoundSet']
    cash_by = {}
    total = CHIMPS_START_CASH
    for r in range(CHIMPS_FIRST_ROUND, 101):
        groups, *_ = round_info(r)
        pops_c, bonus = round_cash(rs, r, groups)
        total += pops_c + bonus
        cash_by[r] = total

    def affordable(cost):
        """First round after which CHIMPS cash covers this cost (before round 6 if the start cash does)."""
        if cost <= CHIMPS_START_CASH:
            return 'start'
        return next((r for r in range(CHIMPS_FIRST_ROUND, 101) if cash_by[r] >= cost), None)

    def after(cost):
        a = affordable(cost)
        return 'at start' if a == 'start' else (f'after round {a}' if a else 'not by round 100')

    # ---- upgrade prices per path tier
    UPC, UPNAME = {}, {}
    for tid in POP:
        UPC[tid], UPNAME[tid] = {}, {}
        for p in range(3):
            prev = TOWERS[tid]
            for t in range(1, 6):
                tt = [0, 0, 0]
                tt[p] = t
                m = tower_variant(tid, tuple(tt))
                up = m and upgrade_into(prev, m)
                if up:
                    UPC[tid][(p, t)] = up['cost']
                    UPNAME[tid][(p, t)] = LOC.get(up['_name'], up['_name'])
                prev = m or prev

    def state_cost(tid, s):
        return hard(TOWERS[tid]['cost']) + sum(hard(UPC[tid][(p, t)]) for p in range(3) for t in range(1, s[p] + 1))

    def state_name(tid, s):
        order = sorted((p for p in range(3) if s[p]), key=lambda p: -s[p])
        return ' + '.join(UPNAME[tid].get((p, s[p]), '?') for p in order) or 'base'

    def code(s):
        return '-'.join(map(str, s))

    # ---- hero levels by round in CHIMPS
    xp_groups = {}
    for hid in HPOP:
        need = [x for _, x in hero_levels(hid)]
        xp_groups.setdefault(tuple(need), []).append(hid)

    def level_rounds(need, mult):
        cum = [sum(need[:i + 1]) for i in range(len(need))]
        tot, lv, reach = 0, 1, {1: CHIMPS_FIRST_ROUND}
        for r in range(CHIMPS_FIRST_ROUND, 101):
            tot += round(round_xp(r) * mult)
            while lv < 20 and tot >= cum[lv]:
                lv += 1
                reach[lv] = r
        return reach

    by_name = {}
    for k, v in FILES.items():
        by_name[v.lower()] = k
        by_name[re.sub(r' \(btd6\)$', '', v.lower())] = k
        by_name[k.lower()] = k

    def link(ident):
        f = FILES[ident]
        p = re.sub(r' \(BTD6\)$', '', f)
        return f'[[{f}\\|{p}]]' if p != f else f'[[{f}]]'

    def link_plain(ident):
        f = FILES[ident]
        p = re.sub(r' \(BTD6\)$', '', f)
        return f'[[{f}|{p}]]' if p != f else f'[[{f}]]'

    # ================================================================ CHIMPS note
    L = ['---', 'tags:', '  - btd6/reference', '---', '# CHIMPS', '',
         '[[Bloons TD 6]] › CHIMPS · also: [[Tower Roles]], [[BTD6 Setups|Setups]], [[Rounds]]', '',
         '> [!summary] The mode',
         f'> *{LOC.get("et_clicksdescription", "")}* (game text)',
         f'> Hard prices, rounds {CHIMPS_FIRST_ROUND}–100, ${CHIMPS_START_CASH:,} to start, one life. Cash only from pops and the end-of-round bonus: '
         'no Banana Farms, no selling, no Monkey Knowledge, powers or hero boosters (rules per Blooncyclopedia; the game text above names them).',
         '> Plan for 2–3 tier 5s plus a hero and cheap supports: everything you can earn by round 100 is shown below. '
         'Early game: [[Pick a CHIMPS start that fits the map]].', '',
         '%% col-start %%', '%% col-break:50,b:green-soft,sb:1,bc:green %%', '## Cash by round', '',
         f'All cash earned so far if you pop everything, including the ${CHIMPS_START_CASH} start. Pop cash falls after rounds 50, 60 and 85 ([[Rounds]]).', '',
         '| After round | Cash so far |', '|---|---|']
    for r in [10, 20, 30, 40, 50, 60, 63, 70, 76, 80, 85, 90, 95, 98, 100]:
        L.append(f'| **{r}** | {money(round(cash_by[r]))} |')
    L += ['', '> [!abstract]- Every round'] + [f'> {r}: {money(round(cash_by[r]))}' + '  ' for r in range(CHIMPS_FIRST_ROUND, 101)]
    L += ['%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '## Hero levels', '',
          f'First round each level is reached, hero placed on round {CHIMPS_FIRST_ROUND}, round XP only (no Monkey Knowledge in CHIMPS). '
          'Maps of higher difficulty give more XP. Round XP formula and map multipliers per Blooncyclopedia; level XP from the game data.', '',
          '| Heroes | ' + ' | '.join(f'{n} (×{m:g})' for n, m in MAP_XP) + ' |', '|---|' + '---|' * len(MAP_XP)]
    for need, hids in sorted(xp_groups.items(), key=lambda x: sum(x[0])):
        cells = []
        for _, m in MAP_XP:
            rr = level_rounds(list(need), m)
            cells.append(f'L10 r{rr.get(10, "—")} · L20 {"r" + str(rr[20]) if 20 in rr else "—"}')
        L.append(f'| {" · ".join(link(h) for h in hids)} | ' + ' | '.join(cells) + ' |')
    L += ['', '"—" = not reached by round 100 from round XP alone. Heroes can also be levelled with cash on their panel (cost not checked).',
          '%% col-end %%', '', '## Rounds that test a defence', '',
          'From the standard rounds; details per round in [[Rounds]].', '']
    firsts = []
    checks = [('Camo', lambda b: b.get('isCamo')), ('Lead', lambda b: 'Lead' in b['_name']),
              ('Purple', lambda b: b.get('baseId') == 'Purple'), ('Regrow', lambda b: b.get('isGrow')),
              ('Fortified', lambda b: b.get('isFortified')), ('MOAB', lambda b: b.get('baseId') == 'Moab'),
              ('BFB', lambda b: b.get('baseId') == 'Bfb'), ('ZOMG', lambda b: b.get('baseId') == 'Zomg'),
              ('DDT', lambda b: b.get('baseId') == 'Ddt'), ('BAD', lambda b: b.get('baseId') == 'Bad')]
    BL = G['BLOONS']
    for lab, f in checks:
        r = next((i for i in range(CHIMPS_FIRST_ROUND, 101) if any(f(BL[g['bloon']]) for g in ROUNDS[i - 1]['bloonGroups'])), None)
        if r:
            firsts.append(f'{lab} {r}')
    L += ['**First appearance in CHIMPS** ' + ' · '.join(firsts), '']
    stats = []
    for r in range(CHIMPS_FIRST_ROUND, 101):
        groups, rbe_t, end, top, allp = round_info(r)
        stats.append((r, rbe_t, rbe_t / max(end, 1), groups))
    def anchor(r):
        a = (r - 1) // 20 * 20 + 1
        return f'[[Rounds#Rounds {a}–{a + 19}|{r}]]'
    L += ['%% col-start %%', '%% col-break:50,b:red-soft,sb:1,bc:red %%', '**Most damage needed (RBE)**', '', '| Round | RBE | Bloons |', '|---|---|---|']
    for r, rb, ps, gr in sorted(stats, key=lambda x: -x[1])[:8]:
        L.append(f'| {anchor(r)} | {rb:,} | {", ".join(f"{n}× {LOC.get(BL[b]["baseId"], b)}" for b, n in list(gr.items())[:4])} |')
    L += ['%% col-break:50,b:red-soft,sb:1,bc:red %%', '**Hardest push (RBE per second)**', '', '| Round | RBE/s | Bloons |', '|---|---|---|']
    for r, rb, ps, gr in sorted(stats, key=lambda x: -x[2])[:8]:
        L.append(f'| {anchor(r)} | {ps:,.0f} | {", ".join(f"{n}× {LOC.get(BL[b]["baseId"], b)}" for b, n in list(gr.items())[:4])} |')
    L += ['%% col-end %%', '', '## Tier 5 prices on Hard', '',
          'Whole tower on its own path (tower + all five upgrades), and when CHIMPS cash first covers it if it were the only thing you bought. '
          'Crosspath tiers add a little; see each tower note.', '',
          '> [!abstract]- All tier 5s by price', '> | Tier 5 | Tower | Hard | Affordable alone |', '> |---|---|---|---|']
    t5 = []
    for tid in POP:
        for p in range(3):
            s = tuple(5 if i == p else 0 for i in range(3))
            if (p, 5) in UPC[tid]:
                t5.append((state_cost(tid, s), tid, s))
    for c, tid, s in sorted(t5):
        L.append(f'> | {UPNAME[tid][(s.index(5), 5)]} ({code(s)}) | {link(tid)} | {money(c)} | {after(c)} |')
    write('Reference/CHIMPS.md', '\n'.join(L))

    # ================================================================ Tower roles
    roles = json.load(open(os.path.join(OUT, '.generator', 'roles.json')))
    L = ['---', 'tags:', '  - btd6/reference', '---', '# Tower Roles', '',
         '[[Bloons TD 6]] › Tower Roles · also: [[CHIMPS]], [[BTD6 Setups|Setups]], [[Damage and Immunities#Who pops what]]', '',
         '> [!summary] What a setup needs',
         '> A CHIMPS setup usually has 2–3 tier 5s that cover each other: one that **clears crowds**, one for **single targets, MOAB-class and BADs**, '
         'one that **controls** (slows, stuns, freezes), plus cheap **support** towers and a hero. Pick them for the map first, then so they fill each other\'s gaps.',
         '> Roles are judgement (from `.generator/roles.json`, edit to add towers); the numbers are game data. Price = whole tower on Hard. '
         '**Pops** = what its own attacks can damage at this exact upgrade state (crosspaths included); **Helps** = what it does for other towers.', '']
    for role, entries in roles.items():
        L += [f'## {role}', '', '| Tower | Upgrades | Hard | CHIMPS | Damage · pierce · cooldown | Pops | Helps |', '|---|---|---|---|---|---|---|']
        for e in entries:
            tid, s = e['tower'], tuple(map(int, e['state'].split('-')))
            m = tower_variant(tid, s)
            ms = main_stats(m)
            srcs = POP[tid].get(s, [])
            own = [p for p in PROPS_ if pops(srcs, *((BIT[p], False) if p in BIT else (0, True)))]
            helps = sorted({p for props, _ in H.effects(m) for p in props})
            c = state_cost(tid, s)
            note = f' · {e["note"]}' if e.get('note') else ''
            L.append(f'| {link(tid)} **{code(s)}** | {state_name(tid, s)}{note} | {money(c)} | {after(c)} | '
                     + (f'{fmt(ms["damage"])} · {fmt(ms.get("pierce", "—"))} · {fmt(ms.get("cooldown", "—"))}s | ' if ms.get('damage') is not None else 'no attack | ')
                     + f'{", ".join(own) if len(own) < 5 else "all"}{"" if own else "—"} | {", ".join(helps) or "—"} |')
        L.append('')
    write('Reference/Tower Roles.md', '\n'.join(L))

    # ================================================================ maps (from the map notes' properties)
    MAPS = {}
    mdir = os.path.join(OUT, 'Maps')
    for fn in sorted(os.listdir(mdir)) if os.path.isdir(mdir) else []:
        if fn.endswith('.md'):
            head = open(os.path.join(mdir, fn), encoding='utf-8').read().split('---')[1]
            props = {}
            for k, v in re.findall(r'^(\w+): "?([^"\n]*)"?$', head, re.M):
                try:
                    props[k] = float(v)
                except ValueError:
                    props[k] = {'true': True, 'false': False}.get(v, v)
            if props.get('ground') == 'Water' and props.get('water_area') in ('', None):
                props['water_area'] = 1e9  # the whole map is water; the map note leaves the area blank
            MAPS[fn[:-3]] = props

    def maps_for(rule):
        """Map names whose properties satisfy a setup's `map_rule` (a Python expression over map properties)."""
        out = []
        for m, props in MAPS.items():
            try:
                if eval(rule, {'__builtins__': {}}, dict(props)):
                    out.append(m)
            except Exception as e:
                raise SystemExit(f'bad map_rule {rule!r}: {e}')
        return out

    # ================================================================ setup checks
    sdir = os.path.join(OUT, 'Setups')
    for fn in sorted(os.listdir(sdir)) if os.path.isdir(sdir) else []:
        if not fn.endswith('.md'):
            continue
        path = os.path.join(sdir, fn)
        text = orig = open(path, encoding='utf-8').read()
        if '%% generated:start %%' not in text:
            continue
        fmt_m = re.match(r'---\n(.*?)\n---', text, re.S)
        front = fmt_m.group(1) if fmt_m else ''
        block = re.split(r'\n(?=\w)', front.split('build:', 1)[1], 1)[0] if 'build:' in front else ''
        build_lines = re.findall(r'^\s+-\s+"?([^"\n]+?)"?\s*$', block, re.M)
        mapdiff = (re.search(r'^map_difficulty:\s*"?(\w+)', front, re.M) or [None, 'Intermediate'])[1]
        rule = re.search(r'^map_rule:\s*"(.*)"\s*$', front, re.M)
        add = re.findall(r'\[\[([^\]|]+)', front.split('maps_add:', 1)[1].split('\n', 1)[0]) if 'maps_add:' in front else []
        setup_maps = sorted(set(maps_for(rule.group(1)) if rule else []) | set(add))
        if rule:  # write the matching maps into `maps` so map notes list this setup
            block = 'maps:\n' + ''.join(f'  - "[[{m}]]"\n' for m in setup_maps) if setup_maps else 'maps: []\n'
            text = re.sub(r'^maps:(?: \[\])?\n(?:  - .*\n)*', block, text, count=1, flags=re.M)
        mult = dict(MAP_XP).get(mapdiff, 1.1)
        pieces, problems = [], []
        for bl in build_lines:
            mm = re.match(r'(.+?)\s+(\d-\d-\d)$', bl.strip())
            nm = (mm.group(1) if mm else bl).strip().strip('[]').lower()
            tid = by_name.get(nm)
            if not tid:
                problems.append(bl)
                continue
            if tid in HPOP:
                pieces.append(('hero', tid, None))
            elif mm:
                pieces.append(('tower', tid, tuple(map(int, mm.group(2).split('-')))))
            else:
                problems.append(bl)
        out = ['%% generated:start %%', '## Check (generated)', '',
               f'From the game data, Hard prices, CHIMPS cash ({mapdiff} map for hero XP). Edit the `build:` list in the properties; this section is rewritten on the next run.', '']
        if problems:
            out += ['> [!warning] Not recognised: ' + ', '.join(problems), '']
        water_towers = [p for p in pieces if p[0] == 'tower' and p[1] in ('MonkeySub', 'MonkeyBuccaneer')]  # water-only towers
        if rule:
            dry = [m for m in setup_maps if not MAPS[m].get('water')]
            out += [f'**Maps** ({len(setup_maps)}, from `map_rule`: `{rule.group(1)}`): ' + ' · '.join(f'[[{m}]]' for m in setup_maps), '']
            if water_towers and dry:
                out += ['> [!warning] Water towers in the build, but no water on: ' + ', '.join(f'[[{m}]]' for m in dry), '']
        out += ['%% col-start %%', '%% col-break:50,b:green-soft,sb:1,bc:green %%', '**Cost and timing** (in build order)', '',
                '| Piece | Hard | Total | Affordable |', '|---|---|---|---|']
        cum = 0
        hero_lv = {}
        placed = []
        for kind, tid, s in pieces:
            if kind == 'hero':
                c = hard(TOWERS[tid]['cost'])
                need = [x for _, x in hero_levels(tid)]
                hero_lv = level_rounds(need, mult)
                label = f'{link(tid)} (hero)'
            else:
                c = state_cost(tid, s)
                label = f'{link(tid)} {code(s)} {state_name(tid, s)}'
                # a higher state of a tower already in the build is its upgrade: pay only the difference
                prev = next((q for q in reversed(placed) if q[0] == tid and q[1] != s and all(x <= y for x, y in zip(q[1], s))), None)
                if prev:
                    placed.remove(prev)
                    c -= state_cost(tid, prev[1])
                    label += f' (upgrade from {code(prev[1])})'
                placed.append((tid, s))
            cum += c
            out.append(f'| {label} | {money(c)} | {money(cum)} | {after(cum)} |')
        if hero_lv:
            out += ['', '**Hero level** ' + ' · '.join(f'L{lv} after round {hero_lv[lv]}' for lv in (5, 10, 15, 20) if lv in hero_lv)
                    + ('' if 20 in hero_lv else ' · L20 not by round 100 from round XP')]
        out += ['%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '**Coverage** (own attacks, and help from the other pieces)', '',
                '| Need | Own attacks | Help from the setup |', '|---|---|---|']
        needs = [(p, [p]) for p in PROPS_] + [('DDT (Lead + Black + camo)', ['Lead', 'Black', 'Camo'])]
        for lab, props in needs:
            bits = sum(BIT[p] for p in props if p in BIT)
            camo = 'Camo' in props
            own, helps = [], []
            for kind, tid, s in pieces:
                if kind == 'hero':
                    lvl = next((i for i, src in enumerate(HPOP[tid], 1) if pops(src, bits, camo)), None)
                    if lvl:
                        own.append(f'{link(tid)} (L{lvl})')
                    continue
                if pops(POP[tid].get(s, []), bits, camo):
                    own.append(link(tid))
                eff = {p for pr, _ in H.effects(tower_variant(tid, s)) for p in pr}
                if eff & set(props):
                    helps.append(f'{link(tid)} ({", ".join(sorted(eff & set(props)))})')
            out.append(f'| **{lab}** | {", ".join(own) or "—"} | {", ".join(helps) or "—"} |')
        out += ['', 'For DDTs, help counts when it removes what the own attacks lack (e.g. camo removal plus a tower that pops Lead and Black).',
                '%% col-end %%', '%% generated:end %%']
        new = re.sub(r'%% generated:start %%.*?%% generated:end %%', lambda _: '\n'.join(out), text, flags=re.S)
        if new != orig:
            open(path, 'w', encoding='utf-8').write(new)
        G['WRITTEN'].add(os.path.normpath(path))
