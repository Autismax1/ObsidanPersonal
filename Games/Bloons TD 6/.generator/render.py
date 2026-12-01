"""Turn decoded BTD6 models into readable stat lines.

A model tree is flattened to {container path: {field: value}}; containers and
fields that only affect visuals are dropped. The same flattening drives full
stat blocks and tier-to-tier diffs, so both use identical wording.
"""
import re

NOISE_TYPE = re.compile(
    r'Display|Sound|Effect(?!.*(Bloon|Tower))|Animation|Rotate|Prefab|Sprite|Audio|Footprint|Emote|Icon|Projector|'
    r'Indicator|Particle|ShowText|ShowDamageText|UI|Camera|Shake|Visual|Glow|Fx|^Target(First|Last|Close|Strong)|'
    r'^Curve$|AssetPath|Bake|Spin|Selected|Cosmetic|Mesh|Shadow|Banner|Highlight|Hint|Tutorial|PlayAnim|'
    r'^CreateSoundOn|^CreateEffectOn|Ui$|DamageState|SpawnDeathAnim|^Hero$|^DistributeCash$|^ParagonTower$')
NOISE_FIELD = {
    '_name', '$type', 'childDependants', 'runtimeTypeIndex', 'isTower', 'ejectX', 'ejectY', 'ejectZ', 'eject', 'animation',
    'animationOffset', 'animationOffsetFrames', 'display', 'displayPath', 'assetId', 'scale', 'radius', 'offsetX', 'offsetY',
    'offsetZ', 'id', 'name', 'modelName', 'collisionPasses', 'fireWithoutTarget', 'customStartPosition', 'useAttackPosition',
    'startInFront', 'isActive', 'emissionLabels', 'mods', 'baseId', 'icon', 'towerTheme', 'areaTypes', 'footprint',
    'targetTypes', 'upgrades', 'appliedUpgrades', 'tiers', 'tier', 'towerSet', 'animationSpeed', 'displayScale',
    'towerSelectionMenuThemeId', 'icon3D', 'portrait', 'instaIcon', 'isBakable', 'showBuffs', 'frontierId',
    'canCollideWithBloons', 'addsToSharedGrid', 'distributeToChildren', 'createPopEffect', 'immuneBloonPropertiesOriginal',
    'isSelectable', 'hasDamageModifiers', 'enabled', 'addedViaUpgrade', 'displayName', 'description', 'durationfraction',
    'canCreateInBetweenRounds', 'processOnActivate', 'isOneShot', 'cancelIfNoTargets', 'destroyIfInvalid', 'mutatorId',
    'isUnique', 'overrideRotation', 'useLifetimeAsDistance', 'samples', 'curveSamples', 'endTangent', 'emoteSpriteSmall',
    'emoteSpriteLarge', 'secondarySelectionMenu', 'buffLocsName', 'buffIconName', 'weaponSwapsIds', 'alternateAnimation',
    'framesBeforeRetarget', 'sharedGridRange', 'swapWeapon', 'ignoreBlockers', 'doesntRotate', 'dontDisplayUpgrades',
    'hideInfoButton', 'bonusSelectionRadius', 'isSubTower', 'showPowerTowerBuffs', 'ignoreCoopAreas', 'ignoreAreaChanges',
    'canAlwaysBeSold', 'blockSelling', 'ignoreMaxSellPercent', 'isStunned', 'ignoreStun', 'isPrimedForRedeploy',
    'sellbackModifierAdd', 'skinName', 'dontAddMutatorsFromParent', 'destroyTowerOnRedistribution', 'loadedFromSave',
    'useAirUnitHeight', 'isTransformedTower', 'cantBeStunned', 'ignoreTowerForSelection', 'powerName', 'geraldoItemName',
    'beastHandlerLeashMutationId', 'isParagon', 'paragonUpgrade', 'isGlobalRange', 'tags', 'cost', 'priority',
    'collisionGroup', 'collisionLayer', 'hasTarget', 'dontUseCollisionChecker', 'checkCollisionFrames', 'usePointCollisionWithBloons',
    'canBeBlockedByMapLos', 'vsBlockerRadius', 'ignorePierceExhaustion', 'saveId', 'iconPath', 'useRotation', 'snapToTarget',
    'lifespanFrames', 'speedFrames', 'cooldownFrames', 'rateFrames', 'intervalFrames', 'delayFrames', 'maxActivationsPerRound',
    'animateOnMainAttackDisplay', 'hideAbilityIfInCooldown', 'alwaysSetAnimationState', 'dontShowStacked', 'isHidden',
    'resetCooldownOnTierUpgrade', 'restrictAbilityAfterMaxRoundTimer', 'cooldownSpeedScale', 'rechargeMonkeyMoneyCost',
    'showBuffIcon', 'ignoreList', 'cantbePaused', 'filterCollisionWhileMoving', 'expireOnArrival', 'collideThisFrame',
    'displayLifetime', 'bindRadiusToTowerRange', 'mustHaveWeapon', 'ignoreMutationsByOrder', 'towerIgnoreList',
    'rebuffBlockTime', 'isBuff', 'buffIndicator', 'onlyShowBuffIfMutated', 'dontRefreshDuration', 'growTag',
    'stopOnTargetReached', 'altSpeed', 'mutatorIds', 'displayId', 'assetPath', 'soundId', 'effectId',
    'overlayClass', 'distributeDamageToChildren', 'danger', 'coopMultiplier', 'armourMultiplier', 'leakDamageMultiplier',
    'legendsType', 'basicTypeFlags', 'propertyFlags', 'disallowCosmetics', 'rotateToFollowPath', 'isMoab', 'isBoss',
    'actionId', 'actionIds', 'bossName', 'animCurveIds', 'moabAnimCurveIds', 'animationLength', 'spawnAnimTrigLabel',
    'deathAnimTrigLabel', 'spawnAnimLength', 'deathAnimLength', 'numOfAnimStates', 'helperMessageLocsKey', 'yOffset',
    'hasChildrenWithDifferentTotalHealths', 'depletionEffects', 'damageDisplayStates', 'isCamo', 'isGrow', 'isFortified',
    'maxActivationsPerGame', 'startOffCooldown', 'clearCollidedWith', 'collisionPass', 'mutationId', 'overlayType', 'isSaved', 'heavyMultiplier', 'lightMultiplier', 'sharedCooldown', 'additionalCharges', 'livesCost', 'canActivateBetweenRounds',
}
# gameplay models whose names look like visuals
KEEP_TYPE = {'PsiEffect', 'CorvusOnSpellEndEffects', 'BigSqueezeFortifiedEffect', 'ControlledEffectZone', 'DruidVengeanceEffect'}
# fields whose "empty" value still carries meaning
KEEP_ZERO = {'damage', 'immuneBloonProperties'}
BIG = 9_999_000

FLAGS = [(1, 'Lead'), (2, 'Black'), (4, 'White'), (8, 'Purple'), (16, 'Frozen')]


def flags(v):
    return [n for b, n in FLAGS if v & b]


def immune_text(v):
    if not flags(v):  # 64 = Glass, a Rogue Legends bloon
        return 'pops all types'
    return "can't damage " + ', '.join(flags(v))


def fmt(v):
    if isinstance(v, bool):
        return 'yes' if v else 'no'
    if isinstance(v, float):
        if v != v:
            return 'NaN'
        if abs(v) >= BIG:
            return '∞'
        r = round(v, 4)
        if r == int(r):
            return f'{int(r):,}' if abs(r) >= 10000 else str(int(r))
        return f'{r:.4g}'
    if isinstance(v, int):
        return '∞' if abs(v) >= BIG else (f'{v:,}' if abs(v) >= 10000 else str(v))
    if isinstance(v, list):
        return ', '.join(fmt(x) for x in v)
    return str(v)


def words(camel):
    s = re.sub(r'(?<=[a-z0-9])([A-Z])', r' \1', camel).replace('_', ' ').strip()
    return s[:1].lower() + s[1:]


FIELD_LABEL = {
    'rate': 'cooldown {v}s', 'range': 'range {v}', 'pierce': 'pierce {v}', 'maxPierce': 'max pierce {v}',
    'damage': 'damage {v}', 'maxDamage': 'max damage {v}', 'speed': 'speed {v}', 'lifespan': 'lasts {v}s',
    'Count': 'count {v}', 'count': 'count {v}', 'cooldown': 'cooldown {v}s', 'angle': 'spread {v}°',
 'multiplier': 'multiplier {v}', 'interval': 'every {v}', 'cash': '${v}', 'minimum': 'min ${v}', 'maximum': 'max ${v}',
}

CONTAINER_GENERIC = {'Attack': {'Attack', 'Attack_'}, 'Weapon': {'Weapon'}, 'Projectile': {'Projectile'}}


def seg_label(o, siblings):
    t = o.get('$type', '').replace('Model', '')
    t0 = t
    nm = o.get('displayName') if t == 'Ability' else None
    nm = nm or o.get('name') or o.get('id') or o.get('_name') or ''
    nm = re.sub(r'^[A-Za-z]+Model_', '', nm)
    nm = re.sub(r'_$', '', nm)
    if t in CONTAINER_GENERIC and (not nm or nm in CONTAINER_GENERIC[t]):
        return t
    same = sum(1 for s in siblings if s.get('$type') == o.get('$type'))
    t = TYPE_NAME.get(t0, t)
    if nm and nm != t0 and nm != t and (same > 1 or t0 in ('Attack', 'Weapon', 'Projectile', 'Ability', 'AttackAir', 'Tower')):
        return f'{t} ({nm})'
    return t


TYPE_NAME = {
    'TravelStrait': 'Travel', 'CreateProjectileOnExhaustFraction': 'Splits into', 'CreateProjectileOnContact': 'On hit',
    'CreateProjectileOnExpire': 'On expire', 'CreateProjectileOnExhaustPierce': 'On pierce used up',
    'DamageModifierForTag': 'Bonus damage', 'ProjectileBlockerCollisionRebound': 'Bounces off obstacles',
    'MapBorderRebound': 'Bounces off map edge', 'RetargetOnContact': 'Bounces to new target', 'AddBehaviorToBloon': 'Applies to bloon',
    'DamageOverTime': 'Damage over time', 'ArcEmission': 'Emission', 'RandomEmission': 'Emission', 'SingleEmission': 'Emission',
    'EmissionWithOffsets': 'Emission', 'InstantDamageEmission': 'Emission', 'ActivateAttack': 'Activates attack',
    'Turbo': 'Attack speed boost', 'Age': 'Lifetime', 'ProjectileFilter': 'Filter', 'AttackFilter': 'Filter',
    'CreateTowerOnRound': 'Creates tower', 'Slow': 'Slow', 'Freeze': 'Freeze', 'Knockback': 'Knockback',
    'TrackTarget': 'Seeking', 'RangeSupport': 'Range buff', 'RateSupport': 'Attack speed buff', 'PierceSupport': 'Pierce buff',
    'DamageSupport': 'Damage buff', 'EmissionsPerRoundFilter': 'Per round', 'DiscountZone': 'Discount', 'VisibilitySupport': 'Camo detection buff', 'Cash': 'Cash',
}


def unique_labels(kids):
    out = []
    seen = {}
    for k in kids:
        lab = seg_label(k, kids)
        if k.get('$type') == 'DamageModifierForTagModel':
            tags = [t for t in (k.get('tags') if isinstance(k.get('tags'), list) else []) or [k.get('tag')] if t]
            lab = f"Bonus damage ({', '.join(tags)})"
        n = seen.get(lab, 0) + 1
        seen[lab] = n
        out.append(lab if n == 1 else f'{lab} #{n}')
    return out


class Flattener:
    def __init__(self, flat):
        self.flat = flat

    def obj(self, v):
        if isinstance(v, dict) and '$ref' in v:
            return self.flat[v['$ref']]
        return v

    def walk(self, v, path, out, seen=frozenset()):
        if isinstance(v, dict) and '$ref' in v:
            if v['$ref'] in seen:
                return
            seen = seen | {v['$ref']}
        o = self.obj(v)
        if not isinstance(o, dict):
            return
        t = o.get('$type', '')
        if t and t.replace('Model', '') not in KEEP_TYPE and NOISE_TYPE.search(t.replace('Model', '')):
            return
        node = out.setdefault(path, {})
        if t in ('AttackModel', 'AttackAirUnitModel'):
            node['camo'] = True
            self.attack = node
        if t == 'TowerModel' and path:
            node['tower'] = o.get('_name')
            return
        for k, x in o.items():
            if k in NOISE_FIELD:
                continue
            x = self.obj(x)
            if isinstance(x, list) and x and any(isinstance(e, dict) for e in x):
                kids = [self.obj(e) for e in x if e]
                kids = [e for e in kids if isinstance(e, dict) and '$type' in e]
                refs = [e for e in x if e]
                if kids and len(kids) == len(refs):
                    labels = unique_labels(kids)
                    for raw, kid, lab in zip(refs, kids, labels):
                        if kid.get('$type') == 'FilterInvisibleModel':
                            if kid.get('isActive') and t in ('AttackFilterModel', 'AttackModel', 'AttackAirUnitModel'):
                                self.attack['camo'] = False
                            continue
                        self.walk(raw, f'{path} › {lab}' if path else lab, out, seen)
                    continue
                x = [self.obj(e) for e in x]
            if isinstance(x, dict) and '$type' in x:
                if x.get('$type') == 'FilterInvisibleModel':
                    continue
                self.walk(o[k], f'{path} › {seg_label(x, [x])}' if path else seg_label(x, [x]), out, seen)
                continue
            if isinstance(x, dict):
                continue
            if isinstance(x, list) and len(x) > 8 and all(isinstance(e, float) for e in x):
                continue
            if isinstance(x, str) and re.fullmatch(r'[0-9a-f]{32}', x):
                continue
            if x is None or x is False or x == '' or x == [] or (x == 0 and x is not True and k not in KEEP_ZERO) or (k == 'maxPierce' and x <= 0):
                continue
            node[k] = x
        return out

    def flatten(self, model):
        cache = self.__dict__.setdefault('_cache', {})
        if id(model) in cache:
            return cache[id(model)]
        cache[id(model)] = res = self._flatten(model)
        return res

    def _flatten(self, model):
        self.attack = {}
        out = self.walk(model, '', {})
        top = out.get('', {}).get('range')
        for p, f in out.items():
            if top is not None and p.startswith('Attack') and ' › ' not in p and f.get('range') == top:
                f.pop('range')
        # drop empty containers, fold camo flags upward to the attack
        return {p: f for p, f in out.items() if f}


def field_text(k, v, node):
    if k == 'immuneBloonProperties':
        return immune_text(v)
    if k == 'camo':
        return 'camo ✓' if v else 'camo ✗'
    if k == 'damageAddative':
        tags = node.get('tags') or [node.get('tag')]
        return f"+{fmt(v)} damage vs {', '.join(t for t in tags if t)}"
    if k == 'damageMultiplier' and 'tag' in node:
        if v == 1:
            return None
        return f"×{fmt(v)} damage vs {node.get('tag')}"
    if k == 'tag' and ('damageAddative' in node or 'damageMultiplier' in node):
        return None
    if k in FIELD_LABEL:
        return FIELD_LABEL[k].format(v=fmt(v))
    return f'{words(k)} {fmt(v)}'


def node_text(node):
    parts = [field_text(k, v, node) for k, v in node.items()]
    return ' · '.join(p for p in parts if p)


ROOT_LABEL = ['Tower']


def path_label(p):
    return p or ROOT_LABEL[0]


def full_lines(flatmap):
    """Bullets, one per container, indented by depth."""
    lines = []
    for p, node in flatmap.items():
        txt = node_text(node)
        if not txt:
            continue
        depth = p.count(' › ') if p else 0
        last = p.split(' › ')[-1] if p else ROOT_LABEL[0]
        lines.append('  ' * depth + f'- **{last}** {txt}')
    return lines


def diff_lines(old, new):
    """One bullet per container whose shown stats changed."""
    lines = []
    for p in new:
        a, b = old.get(p), new[p]
        if a == b:
            continue
        label = path_label(p).replace(' › ', ' › ')
        if a is None:
            txt = node_text(b)
            if txt:
                lines.append(f'- new **{label}**: {txt}')
            continue
        bits = []
        for k in b:
            if a.get(k) != b[k]:
                if k in ('tags', 'tag') or k not in a:
                    t = field_text(k, b[k], b)
                    if t:
                        bits.append(t)
                else:
                    ta, tb = field_text(k, a[k], a), field_text(k, b[k], b)
                    if ta and tb and ta != tb:
                        bits.append(f'{ta} → {tb}' if words(k) in ta else f'{ta} → {tb}')
        for k in a:
            if k not in b:
                t = field_text(k, a[k], a)
                if t:
                    bits.append(f'~~{t}~~')
        if bits:
            lines.append(f'- **{label}**: ' + ' · '.join(bits))
    for p in old:
        if p not in new and node_text(old[p]):
            lines.append(f'- removed **{path_label(p)}**')
    return lines


SHORT = {'pierce': 'pierce', 'damage': 'damage', 'range': 'range', 'speed': 'speed', 'lifespan': 'lifespan',
         'Count': 'count', 'count': 'count', 'maxPierce': 'max pierce', 'maxDamage': 'max damage', 'angle': 'spread'}


def _delta_field(k, a, b, node):
    if k == 'camo':
        return 'camo ✓' if b else 'camo ✗'
    if k == 'immuneBloonProperties':
        return 'now ' + immune_text(b) if not flags(b) else immune_text(b)
    if k in ('rate', 'cooldown', 'interval') and isinstance(a, (int, float)) and isinstance(b, (int, float)) and a:
        pct = (b / a - 1) * 100
        lab = 'cooldown' if k == 'rate' else words(k)
        return f'{lab} {pct:+.0f}% ({fmt(a)}→{fmt(b)}s)'
    if k == 'damageAddative':
        return field_text(k, b, node) + f' (was +{fmt(a)})' if a is not None else field_text(k, b, node)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if abs(b) >= BIG or abs(a) >= BIG:
            return f'{SHORT.get(k, words(k))} {fmt(b)}'
        d = b - a
        return f'{SHORT.get(k, words(k))} {"+" if d > 0 else "−"}{fmt(abs(d))} ({fmt(a)}→{fmt(b)})'
    if isinstance(a, str) and isinstance(b, str):
        return f'{words(k)} {a} → {b}'
    return field_text(k, b, node)


def delta_bits(old, new):
    """Short, position-free change list (for crosspath cells): 'pierce +1', 'cooldown −15%'."""
    bits = []
    for p, b in new.items():
        a = old.get(p)
        lab = p.split(' › ')[-1] if p else ROOT_LABEL[0]
        if a is None:
            t = node_text(b)
            if t:
                bits.append(f'new {lab}: {t}')
            continue
        for k, v in b.items():
            if a.get(k) == v:
                continue
            if k in ('tags', 'tag') and ('damageAddative' in b or 'damageMultiplier' in b):
                continue
            t = _delta_field(k, a.get(k), v, b) if k in a else field_text(k, v, b)
            if t:
                bits.append(t if lab in ('Projectile', 'Weapon', 'Attack', 'Tower', 'Damage', 'Travel') else f'{lab}: {t}')
        for k in a:
            if k not in b:
                t = field_text(k, a[k], a)
                if t and k != 'camo':
                    bits.append(f'~~{t}~~')
    for p in old:
        if p not in new and node_text(old[p]):
            bits.append(f'loses {p.split(" › ")[-1]}')
    return list(dict.fromkeys(bits))
