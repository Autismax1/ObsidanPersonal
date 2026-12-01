"""Export one picture per tower, hero, bloon and boss from the game's sprite bundles into Images/.

usage: python3 -I images.py <BloonsTD6 game folder> <vault "Bloons TD 6" folder>
Reads .generator/index.json (written by generate.py) for the ids and note names.
"""
import glob
import json
import os
import re
import sys

import UnityPy

GAME, OUT = sys.argv[1:3]
AA = os.path.join(GAME, 'BloonsTD6_Data/StreamingAssets/aa/StandaloneWindows64/Full')
idx = json.load(open(os.path.join(OUT, '.generator', 'index.json')))
sprites = {}
for pat in ('asset_references_assets_all_*.bundle', 'sprite_atlases_assets_all_*.bundle'):
    for o in UnityPy.load(glob.glob(os.path.join(AA, pat))[0]).objects:
        if o.type.name == 'Sprite':
            sprites.setdefault(o.peek_name().lower(), []).append(o)

# sprite names that don't follow the usual pattern
ALIAS = {'WizardMonkey': ['000-Wizard'], 'ObynGreenfoot': ['ObynGreenFoot'], 'Ddt': ['DdtIcon'], 'Golden': ['GoldenBloon']}


def candidates(kind, i):
    if kind == 'towers':
        return ALIAS.get(i, []) + [f'000-{i}']
    if kind in ('heroes', 'bosses'):
        return ALIAS.get(i, []) + [f'{i}Portrait']
    return ALIAS.get(i, []) + [i]


os.makedirs(os.path.join(OUT, 'Images'), exist_ok=True)
missing = []
for kind in ('towers', 'heroes', 'bloons', 'bosses'):
    for r in idx[kind]:
        objs = next((sprites[c.lower()] for c in candidates(kind, r['id']) if c.lower() in sprites), None)
        if not objs:
            missing.append(r['id'])
            continue
        imgs = []
        for o in objs:
            try:
                imgs.append(o.read().image)
            except ValueError:  # atlas-packed sprite without its own texture
                pass
        if not imgs:
            missing.append(r['id'])
            continue
        img = max(imgs, key=lambda im: im.width * im.height)
        img.thumbnail((256, 256))
        img.save(os.path.join(OUT, 'Images', r['image']), optimize=True)


def best(objs):
    imgs = []
    for o in objs:
        try:
            imgs.append(o.read().image)
        except ValueError:
            pass
    return max(imgs, key=lambda im: im.width * im.height) if imgs else None


# portraits per upgrade tier (towers) and per level (heroes), smaller, for the cards
extra = 0
for r in idx['towers']:
    base = next((c for c in candidates('towers', r['id']) if c.lower() in sprites), None)
    suffix = base.split('-', 1)[1] if base else r['id']
    for p in range(3):
        for t in range(1, 6):
            code = ''.join(str(t if i == p else 0) for i in range(3))
            objs = sprites.get(f'{code}-{suffix}'.lower())
            img = best(objs) if objs else None
            if img:
                img.thumbnail((160, 160))
                img.save(os.path.join(OUT, 'Images', f'BTD6 {r["file"]} {"-".join(code)}.png'), optimize=True)
                extra += 1
for r in idx['heroes']:
    stem = (ALIAS.get(r['id'], [r['id']])[0]).lower()
    for n, objs in sprites.items():
        m = re.fullmatch(re.escape(stem) + r'(portrait)?lvl?(\d+)', n)
        img = best(objs) if m else None
        if img:
            img.thumbnail((160, 160))
            img.save(os.path.join(OUT, 'Images', f'BTD6 {r["file"]} L{int(m.group(2))}.png'), optimize=True)
            extra += 1
# paragon portraits have no common naming pattern (the Tack one still uses an old name)
PARAGON = {'DartMonkey': 'Paragon-ApexPlasmaMaster', 'BoomerangMonkey': 'ParagonGlaiveDominus',
           'BombShooter': 'Paragon-BallisticObliterationMissileBunker', 'TackShooter': 'Paragon-CycloneOfFireAndMetal',
           'IceMonkey': 'Paragon-HeraldOfEverfrost', 'SniperMonkey': 'Paragon-SniperMonkey', 'MonkeySub': 'Paragon-NauticSeigeCore',
           'MonkeyBuccaneer': 'Paragon-NavarchOfTheSeas', 'MonkeyAce': 'Paragon-GoliathDoomship', 'WizardMonkey': 'ParagonMagusPerfectus',
           'NinjaMonkey': 'Paragon-AscendedShadow', 'Druid': 'Paragon-RootOfAllNature', 'SpikeFactory': 'SpikeFactoryParagon',
           'EngineerMonkey': 'Paragon - MasterBuilder'}
for r in idx['towers']:
    if not r.get('paragon'):
        continue
    objs = sprites.get(PARAGON.get(r['id'], '').lower())
    img = best(objs) if objs else None
    if img:
        img.thumbnail((256, 256))
        img.save(os.path.join(OUT, 'Images', f'BTD6 {r["file"]} Paragon.png'), optimize=True)
        extra += 1
    else:
        missing.append(r['id'] + ' paragon')
for r in idx['bosses']:  # elite bosses have their own portrait
    objs = sprites.get(f'{r["id"]}PortraitElite'.lower())
    img = best(objs) if objs else None
    if img:
        img.thumbnail((256, 256))
        img.save(os.path.join(OUT, 'Images', f'BTD6 {r["file"]} Elite.png'), optimize=True)
        extra += 1
    else:
        missing.append(r['id'] + ' elite')
print('images missing:', missing or 'none', '· tier/level/paragon/elite portraits:', extra)
