"""Export one picture per tower, hero, bloon and boss from the game's sprite bundles into Images/.

usage: python3 -I images.py <BloonsTD6 game folder> <vault "Bloons TD 6" folder>
Reads .generator/index.json (written by generate.py) for the ids and note names.
"""
import glob
import json
import os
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
print('images missing:', missing or 'none')
