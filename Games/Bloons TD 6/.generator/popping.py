"""What a tower can pop: its own damage at every upgrade combination, plus effects other towers give.

Properties: Lead, Black, White, Purple (bloon immunity flags) and Camo (targeting).
A damage source pops a set of properties when none of them is in its "can't damage" flags.
"""
import re

PROPS = ['Lead', 'Black', 'White', 'Purple', 'Camo']
BIT = {'Lead': 1, 'Black': 2, 'White': 4, 'Purple': 8}
ALL_BITS = 1 | 2 | 4 | 8


def legal_combos():
    """Every upgrade state the game allows: up to two paths, only one of them above tier 2."""
    out = []
    for a in range(6):
        for b in range(6):
            for c in range(6):
                t = (a, b, c)
                if sum(1 for x in t if x) <= 2 and sum(1 for x in t if x > 2) <= 1:
                    out.append(t)
    return out


def sources(fl):
    """[(cant_damage_bits, attack_sees_camo)] for every damage source in a flattened model."""
    attacks = {p: f['camo'] for p, f in fl.items() if 'camo' in f}
    out = []
    for p, f in fl.items():
        dmg = f.get('damage')
        # crit multipliers etc. carry no type of their own. 0-damage models (stuns, freezes, filters) pop nothing,
        # except on a projectile whose PsiEffect destroys the bloon: there the model sets what it can hit.
        if dmg is None or dmg < 0 or 'immuneBloonProperties' not in f:
            continue
        if dmg == 0 and not any(q.startswith(p.rsplit(' › ', 1)[0] + ' › PsiEffect') for q in fl):
            continue
        owner = max((a for a in attacks if p.startswith(a + ' ›') or p == a), key=len, default=None)
        out.append((f.get('immuneBloonProperties', 0) & ALL_BITS, attacks.get(owner, False)))
    return out


def pops(srcs, bits, camo):
    """Can one damage source hit a bloon with these properties (and target it if it's camo)?"""
    return any(not (imm & bits) and (seen or not camo) for imm, seen in srcs)


def need(props):
    return sum(BIT[p] for p in props if p in BIT), 'Camo' in props


def minimal(states, ok):
    """Cheapest upgrade states (no other passing state is lower on every path)."""
    good = [s for s in states if ok(s)]
    return [s for s in good if not any(o != s and all(x <= y for x, y in zip(o, s)) for o in good)]


# ---------------------------------------------------------------- help from other towers
def flag_names(bits):
    return [p for p, b in BIT.items() if bits & b]


def filter_text(v, res, name):
    """Which towers a support effect is limited to, from its tower filters."""
    bits = []
    for f in res(v.get('filters')) or []:
        f = res(f)
        if not isinstance(f, dict):
            continue
        if f.get('$type') == 'FilterTowerByPlaceableAreaModel':
            bits.append('water-only towers (Subs, Buccaneers)' if f.get('exclusive') else 'towers on water')
        elif f.get('$type') == 'FilterInBaseTowerIdModel':
            bits.append(', '.join(name(x) for x in res(f.get('baseIds')) or []))
    return f' (only {" / ".join(bits)})' if bits else ''


def effect_of(t, v, res=lambda x: x, name=str):
    """(properties helped, text) for a model that helps others pop, else None."""
    only = filter_text(v, res, name)

    def secs(x):
        return f' for {x:g}s' if x else ''
    if t == 'DamageTypeSupportModel':
        return list(BIT), 'towers in its range can pop every bloon type' + only
    if t == 'VisibilitySupportModel':
        return ['Camo'], 'towers in its range see camo' + only
    if t == 'ActivateVisibilitySupportZoneModel':
        return ['Camo'], f'ability: towers see camo{secs(v.get("lifespan"))}' + only
    if t == 'ActivateTowerDamageSupportZoneModel' and v.get('replaceImmuneBloonProperties'):
        props = [p for p in BIT if not (v.get('immuneBloonProperties', 0) & BIT[p])]
        return props, f'ability: towers pop every bloon type{secs(v.get("lifespan"))}' + only
    if t == 'IgnoreDmgImmunityModel':
        props = flag_names(v.get('removeBloonProperties', 0))
        ch = v.get('chance', 1)
        return props, (f'bloons it affects lose {"/".join(props)} immunity' + (f' ({ch:.0%} chance)' if ch < 1 else '')
                       + ', so any tower can pop them')
    if t in ('RemoveDamageTypeModifierModel', 'RemoveBloonTypeModifierModel'):
        props = flag_names(v.get('bloonPropertiesToRemove', 0))
        return props, f'bloons it hits lose {"/".join(props)} immunity{secs(v.get("lifespan"))}, so any tower can pop them'
    if t == 'RemoveBloonModifiersModel':
        props = (['Camo'] if v.get('cleanseCamo') else []) + (['Lead'] if v.get('cleanseLead') else [])
        if props:
            what = ' and '.join({'Camo': 'camo', 'Lead': 'lead'}[p] for p in props)
            return props, f'removes {what} from bloons it hits (permanently)'
    if t == 'AddAcidicMixtureToProjectileModel':
        return ['Lead'], 'dips nearby towers: they can pop Lead for a few attacks (+1 damage vs Ceramic and MOAB-class)'
    return None


SKIP_OWNERS = re.compile(r'Pro$|Totem$|^Portable')  # powers, not towers


class Helpers:
    """Find every help effect on shop towers (all upgrade states) and hero levels."""

    def __init__(self, flat, towers, name=str):
        self.flat, self.towers, self.name = flat, towers, name

    def res(self, x):
        return self.flat[x['$ref']] if isinstance(x, dict) and '$ref' in x else x

    def _walk(self, v, out, depth=0, seen=()):
        flat = self.flat
        if isinstance(v, dict) and '$ref' in v:
            if v['$ref'] in seen or depth > 18:
                return
            seen = seen + (v['$ref'],)
            v = flat[v['$ref']]
        if isinstance(v, list):
            for x in v:
                self._walk(x, out, depth + 1, seen)
            return
        if not isinstance(v, dict):
            return
        t = v.get('$type', '')
        e = effect_of(t, v, self.res, self.name)
        if e and e[0]:
            out.add((tuple(e[0]), e[1]))
        for x in v.values():
            if isinstance(x, (dict, list)):
                self._walk(x, out, depth + 1, seen)

    def effects(self, model):
        out = set()
        self._walk(model, out)
        return out

    def for_tower(self, tid, variant):
        """{(props, text): [minimal states]}"""
        found = {}
        states = [s for s in legal_combos() if variant(tid, s)]
        per = {s: self.effects(variant(tid, s)) for s in states}
        for e in set().union(*per.values()) if per else []:
            found[e] = minimal(states, lambda s: e in per[s])
        return found

    def for_hero(self, levels):
        """{(props, text): first level}"""
        found = {}
        for i, t in enumerate(levels, 1):
            for e in self.effects(t):
                found.setdefault(e, i)
        return found
