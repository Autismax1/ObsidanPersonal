"""Export each character's icon from the unpacked Brotato.pck into Images/ as "Brotato <Character>.png".

usage: python3 -I images.py <unpacked Brotato.pck> <vault "Brotato" folder>
The icon path comes from [dlcs/dlc_N/]items|characters/<id>/<id>_data.tres; the .stex holds a WEBP after a 32-byte header.
"""
import glob
import io
import os
import re
import sys

from PIL import Image

PCK, OUT = sys.argv[1:3]
ALIAS = {'one_armed': 'one_arm'}  # note name -> folder id where they differ

os.makedirs(os.path.join(OUT, 'Images'), exist_ok=True)
missing = []
for note in sorted(os.listdir(os.path.join(OUT, 'Characters'))):
    if not note.endswith('.md'):
        continue
    name = note[:-3]
    cid = name.lower().replace(' ', '_')
    cid = ALIAS.get(cid, cid)
    data = next((d for d in glob.glob(os.path.join(PCK, '**/characters', cid, f'{cid}_data.tres'), recursive=True)), None)
    if not data:
        missing.append(name)
        continue
    text = open(data).read()
    icon_id = re.search(r'^icon = ExtResource\( (\d+) \)', text, re.M).group(1)
    png = re.search(rf'path="res://([^"]+)" type="Texture" id={icon_id}\]', text).group(1)
    stex = re.search(r'path="res://([^"]+\.stex)"', open(os.path.join(PCK, png + '.import')).read()).group(1)
    raw = open(os.path.join(PCK, stex), 'rb').read()
    assert raw[:4] == b'GDST' and raw[32:36] == b'RIFF', f'unexpected texture format: {stex}'
    img = Image.open(io.BytesIO(raw[32:]))
    # pixel art: scale up with nearest neighbour so Obsidian doesn't blur it
    img.resize((img.width * 2, img.height * 2), Image.NEAREST).save(os.path.join(OUT, 'Images', f'Brotato {name}.png'))
print('missing:', missing or 'none')
