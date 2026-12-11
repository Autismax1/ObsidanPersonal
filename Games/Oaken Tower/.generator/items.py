# Generate item notes, Oaken Items/Potions/Perks index notes and all pictures for Games/Oaken Tower.
# Usage: python3 -I items.py <game dir> <vault "Games/Oaken Tower" dir>
# Reads: oakenTower.exe (YYC Create events, by objdump), data.win (OBJT/SPRT/TPAG/TXTR), locales/en.json.
# Needs: objdump, gcc (builds qoi.c once), Pillow.
import struct, re, subprocess, json, sys, os, bz2, shutil
from PIL import Image

GAME, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(GAME, 'oakenTower.exe')
L = json.load(open(os.path.join(GAME, 'locales/en.json')))
TMP = os.path.join(HERE, '__tmp'); os.makedirs(TMP, exist_ok=True)

# ---------- exe: YYC function table, variable slots, constants ----------
d = open(EXE, 'rb').read()
pe = struct.unpack_from('<I', d, 0x3c)[0]; nsec = struct.unpack_from('<H', d, pe+6)[0]; opt = struct.unpack_from('<H', d, pe+20)[0]
base = struct.unpack_from('<Q', d, pe+24+24)[0]; so = pe+24+opt; secs = {}
for i in range(nsec):
    n, vs, va, rs, ro = struct.unpack_from('<8sIIII', d, so+40*i)[:5]; secs[n.rstrip(b'\0').decode()] = (va, ro, rs)
def off(v):
    for va, ro, rs in secs.values():
        if base+va <= v < base+va+rs: return ro+v-base-va
def va_of(o):
    for va, ro, rs in secs.values():
        if ro <= o < ro+rs: return base+va+o-ro
def cstr(v):
    o = off(v)
    if o is None: return None
    e = d.find(b'\0', o, o+200); s = d[o:e]
    return s.decode() if e > o and all(32 <= c < 127 for c in s) else None
def q(v): o = off(v); return struct.unpack_from('<Q', d, o)[0] if o is not None else None
def slotname(v): p = q(v-8); return cstr(p) if p else None   # slots are {char* name, int id}
def dbl(v): o = off(v); return struct.unpack_from('<d', d, o)[0] if o is not None else None
names = {va_of(m.start()): m.group()[:-1].decode() for m in re.finditer(rb'gml_(?:Script|Object|GlobalScript)_[\x21-\x7e]+?\0', d)}
fn = {}
for i in range(0, len(d)-16, 8):
    p = struct.unpack_from('<Q', d, i)[0]
    if p in names:
        nx = struct.unpack_from('<Q', d, i+8)[0]
        if nx > 0x140000000: fn[names[p]] = nx
tva, tro, trs = secs['.text']; t = d[tro:tro+trs]
leas, glob = [], {}   # runtime string RValues: nearest preceding literal lea in init code
for m in re.finditer(rb'[\x48\x4c]\x8d[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]', t):
    i = m.start(); v = base+tva+i+7+struct.unpack_from('<i', t, i+3)[0]
    if 0x141ef0000 <= v < 0x142000000:
        if leas and i-leas[-1][0] < 24 and v not in glob: glob[v] = leas[-1][1]
    elif 0x141000000 < v < 0x141a00000:
        s = cstr(v)
        if s is not None: leas.append((i, s))
pdata = {}; o = secs['.pdata'][1]
while True:
    b, e, _ = struct.unpack_from('<III', d, o)
    if b == 0: break
    pdata[base+b] = base+e; o += 12
def tokens(addr):
    """Ordered (kind, value) tokens of one function: var, str, num, ref, lit."""
    asm = subprocess.run(['objdump', '-d', '-M', 'intel', '--no-show-raw-insn', f'--start-address={addr:#x}',
                          f'--stop-address={pdata.get(addr, addr+0x4000):#x}', EXE], capture_output=True, text=True).stdout
    for l in asm.splitlines():
        m = re.search(r'#\s+0x([0-9a-f]+)', l); a = int(m.group(1), 16) if m else None
        if a and re.search(r'mov\s+e\w+,DWORD PTR \[rip', l) and (n := slotname(a)): yield ('var', n); continue
        if a and a in glob: yield ('str', glob[a]); continue
        if a and 'movsd' in l: yield ('num', dbl(a)); continue
        m = re.search(r'movabs \w+,0x([0-9a-f]+)', l)
        if m:
            v = int(m.group(1), 16)
            if v >> 48 in (0x100, 0x200, 0x300, 0x400): yield ('ref', (v >> 32, v & 0xffffffff))
            else: yield ('num', struct.unpack('<d', struct.pack('<Q', v))[0])

# ---------- data.win: objects, sprites, texture pages ----------
dw = open(os.path.join(GAME, 'data.win'), 'rb').read()
ch = {}; p = 8
while p < len(dw):
    sz = struct.unpack_from('<I', dw, p+4)[0]; ch[dw[p:p+4].decode()] = p+8; p += 8+sz
u32 = lambda o: struct.unpack_from('<I', dw, o)[0]
i32 = lambda o: struct.unpack_from('<i', dw, o)[0]
def s(o): return dw[o:dw.index(b'\0', o)].decode()
def lst(c): o = ch[c]; return [u32(o+4+4*i) for i in range(u32(o))]
objs = [dict(name=s(u32(o)), sprite=i32(o+4), parent=i32(o+28)) for o in lst('OBJT')]
sprites = [dict(name=s(u32(o)), off=o) for o in lst('SPRT')]
oidx = {o['name']: i for i, o in enumerate(objs)}; sidx = {x['name']: i for i, x in enumerate(sprites)}
QOI = os.path.join(TMP, 'qoi')
if not os.path.exists(QOI): subprocess.run(['gcc', '-O2', '-o', QOI, os.path.join(HERE, 'qoi.c')], check=True)
tl = lst('TXTR'); pages = {}
def page(i):
    if i not in pages:
        tx = tl[i]; p = u32(tx+24)
        assert dw[p:p+4] == b'2zoq', 'texture page format changed'
        bzs = dw.index(b'BZh', p, p+64)
        open(TMP+'/pg.qoi', 'wb').write(bz2.BZ2Decompressor().decompress(dw[bzs:bzs+u32(tx+8)]))
        w, h = map(int, subprocess.run([QOI, TMP+'/pg.qoi', TMP+'/pg.raw'], capture_output=True, text=True, check=True).stdout.split())
        pages[i] = Image.frombytes('RGBA', (w, h), open(TMP+'/pg.raw', 'rb').read())
    return pages[i]
def frame(si, f=0):
    o = sprites[si]['off']; assert i32(o+56) == -1
    ver = u32(o+60); k = o+76+(4 if ver >= 2 else 0)+(4 if ver >= 3 else 0)
    sx, sy, sw, sh, tx, ty, tw, th, bw, bh, pg = struct.unpack_from('<11H', dw, u32(k+4+4*f))
    im = Image.new('RGBA', (bw, bh)); im.paste(page(pg).crop((sx, sy, sx+sw, sy+sh)).resize((tw, th)), (tx, ty))
    return im
IMG = os.path.join(OUT, 'Images'); os.makedirs(IMG, exist_ok=True)
def save_img(si, fname, scale=2):
    im = frame(si); im = im.crop(im.getbbox() or (0, 0, 1, 1))
    im.resize((im.width*scale, im.height*scale), Image.NEAREST).save(os.path.join(IMG, fname))
    return fname

# ---------- read item / potion Create events ----------
RAR = ['common', 'rare', 'epic', 'legendary', 'special', 'cursed', 'forged']
PACKS = ['Arcane', 'Crystal', 'Dark', 'Elven', 'Flame', 'Frosty', 'Holy', 'Moon', 'Storm', 'Witch', 'Dragon', 'Goblin', 'Fairy', 'Vampire']
POOLS = json.load(open(os.path.join(HERE, 'pools.json')))   # from pools.py (needs Ghidra pseudocode of init_itemPools)
def pools_of(obj):
    inp = lambda k: any(obj in v for v in POOLS[k].values())
    ps = [k for k in PACKS if inp(k)] + (['Base'] if inp('Typeless') else [])
    return ps or (['Duos'] if inp('TypelessDuos') else [])
STATS = ['damage', 'cooldown', 'multicast', 'crit', 'charges', 'shield', 'heal', 'burn', 'poison', 'bleed', 'shock', 'lifesteal']
def tname(si):
    n = sprites[si]['name'][len('spr_type'):]
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', n)
def read(objname, lockey):
    tk = list(tokens(fn['gml_Object_%s_Create_0' % objname]))
    r = dict(obj=objname, types=[], stats={})
    for i, (k, v) in enumerate(tk):
        nxt = tk[i+1] if i+1 < len(tk) else (None, None)
        if k == 'str' and v.startswith(lockey+'.') and 'key' not in r: r['key'] = v[len(lockey)+1:]
        if k != 'var': continue
        if v == 'typeArray' and not r['types']:
            j = i+1
            while j < len(tk) and tk[j][0] == 'ref': r['types'].append(tname(tk[j][1][1])); j += 1
        elif v == 'rarity' and 'rarity' not in r:
            r['rarity'] = next((x for kk, x in tk[i+1:i+3] if kk == 'str' and x in RAR), None)
        elif v == 'price' and nxt[0] == 'num': r['price'] = nxt[1]
        elif v == 'ranged': r['ranged'] = nxt[0] == 'num' and nxt[1] == 1
        elif v in STATS and v not in r['stats']: r['stats'][v] = nxt[1] if nxt[0] == 'num' else 0
    return r
def fmt(x): return ('%g' % x) if isinstance(x, float) else str(x)
def clean(n): return re.sub(r'[\\/:*?"<>|#^\[\]]', '', n).strip()

items = []
for o in objs:
    if o['parent'] != oidx['obj_itemParent'] or o['name'].startswith('obj_test'): continue
    r = read(o['name'], 'item')
    loc = L['item'].get(r.get('key'), {})
    r['name'] = loc.get('name') or re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', o['name'][4:]).title()
    r['texts'] = (loc.get('texts') or [''])+['']*4
    r['sprite'] = o['sprite']
    items.append(r)
potions = []
for o in objs:
    if o['parent'] != oidx['obj_potionParent']: continue
    r = read(o['name'], 'potions'); loc = L['potions'].get(r.get('key'), {})
    if not loc: continue
    r['name'] = loc['name']; r['text'] = ' '.join(loc.get('texts', [])); r['sprite'] = o['sprite']; potions.append(r)

# ---------- write item notes ----------
IT = os.path.join(OUT, 'Items')
if os.path.isdir(IT): shutil.rmtree(IT)   # generated folder
os.makedirs(IT)
STARS = ['0★', '1★', '2★', '3★']   # tooltip: text, tripleText, quadText, pentaText by `triple` 0–3
SCALE = ['damage', 'crit', 'poison', 'burn', 'shield', 'bleed', 'heal', 'multicast', 'shock']   # ×2^star in scr_merge
SLAB = {'damage': 'Damage', 'cooldown': 'Cooldown', 'multicast': 'Multicast', 'crit': 'Crit', 'charges': 'Charges', 'shield': 'Shield',
        'heal': 'Heal', 'burn': 'Burn', 'poison': 'Poison', 'bleed': 'Bleed', 'shock': 'Shock', 'lifesteal': 'Lifesteal'}
seen = set()
for r in sorted(items, key=lambda r: r['name']):
    fname = 'Oaken ' + clean(r['name'])
    if fname in seen: fname += ' (%s)' % r['obj'][4:]
    seen.add(fname); r['note'] = fname
    img = save_img(r['sprite'], 'Oaken Item %s.png' % fname[6:]); r['img'] = img
    rar = (r.get('rarity') or 'special').capitalize()
    pls = pools_of(r['obj']); r['pools'] = pls
    st = {k: v for k, v in r['stats'].items() if v}
    fm = ['---', 'tags:', '  - oaken/item', '  - oaken/item/' + rar.lower(), 'name: "%s"' % r['name'].replace('"', "'"),
          'rarity: ' + rar, 'price: ' + (fmt(r['price']) if 'price' in r else ''), 'types:'] + ['  - ' + x for x in r['types']] + \
         ['pools:'] + ['  - ' + x for x in pls] + ['ranged: ' + ('true' if r.get('ranged') else 'false')] + \
         ['%s: %s' % (k, fmt(st.get(k, ''))) if k in st else '%s:' % k for k in ('damage', 'cooldown')] + \
         ['%s: %s' % (k, fmt(v)) for k, v in st.items() if k not in ('damage', 'cooldown')] + \
         ['image: "[[%s]]"' % img, 'object: ' + r['obj'], '---', '']
    statline = ' · '.join('**%s** `%s%s`' % (SLAB[k], fmt(v), ' s' if k == 'cooldown' else '') for k, v in st.items()) or 'no base stats'
    body = ['# ' + r['name'], '',
            '[[Oaken Tower]] › [[Oaken Items|Items]] · **%s** · %s' % (rar, ', '.join(r['types']) or 'no type'), '',
            '%% col-start %%', '%% col-break:30,b:blue-soft,sb:1,bc:blue %%', '![[%s|160]]' % img,
            '%% col-break:70,b:blue-soft,sb:1,bc:blue %%',
            '**Shop**', '**Price** %s · **Rarity** %s ([[Oaken Shop Rolls#Rarity per level|odds per level]])' % (
                ('`%s` gold' % fmt(r['price'])) if 'price' in r else 'not sold', rar),
            '**Types** %s · counts for [[Oaken Family Weighting]]' % (', '.join(r['types']) or '–'),
            '**Shop pool** %s · %s' % ({(): 'none (not sold in the shop)', ('Duos',): 'Duos only (typeless Duos pool)'}.get(tuple(pls)) or
                ', '.join('Base (typeless)' if x == 'Base' else x + ' pack' for x in pls), 'ranged' if r.get('ranged') else 'melee'),
            '**Base stats** ' + statline, '%% col-end %%', '',
            '## By star', 'Stats and price double with every star ([[Oaken Stars and Merging]]); bonuses from vials and buffs come on top.', '']
    cols = (['price'] if 'price' in r else []) + [k for k in SCALE if k in st]
    body += ['| Stars | ' + ''.join('%s | ' % ('Price' if k == 'price' else SLAB[k]) for k in cols) + 'Effect |', '|---|' + '---|' * len(cols) + '---|']
    for i, (lab, tx) in enumerate(zip(STARS, r['texts'])):
        vals = ''.join('`%s` | ' % fmt((r['price'] if k == 'price' else st[k]) * 2 ** i) for k in cols)
        body.append('| %s | %s%s |' % (lab, vals, tx.replace('|', '\\|') or '–'))
    keep = [SLAB[k] + (' `%s s`' % fmt(st[k]) if k == 'cooldown' else ' `%s`' % fmt(st[k])) for k in ('cooldown', 'charges', 'lifesteal') if k in st]
    if keep: body += ['', 'Same at every star: ' + ' · '.join(keep) + ' (a merge keeps the lowest cooldown and the highest charges and lifesteal of the copies).']
    body += ['', '> [!info] Source', '> `gml_Object_%s_Create_0` (stats, types, rarity, price) and `locales/en.json` (`item.%s`). Generated by `.generator/items.py`; growth per star from `scr_merge`; checked in the code only. See [[About Oaken Tower]].' % (r['obj'], r.get('key', '?'))]
    open(os.path.join(IT, fname + '.md'), 'w').write('\n'.join(fm + body) + '\n')

# ---------- index notes ----------
from collections import Counter
cnt = Counter((r.get('rarity') or 'special') for r in items)
gal = []
for rar in RAR:
    group = sorted([r for r in items if (r.get('rarity') or 'special') == rar], key=lambda r: (r.get('price', 0), r['name']))
    if not group: continue
    gal += ['## %s (%d)' % (rar.capitalize(), len(group)), '| | Item | Price | Types | Damage | Cooldown |', '|---|---|---|---|---|---|']
    for r in group:
        gal.append('| ![[%s\\|48]] | [[%s\\|%s]] | %s | %s | %s | %s |' % (r['img'], r['note'], r['name'], fmt(r['price']) if 'price' in r else '–',
                   ', '.join(r['types']), fmt(r['stats'].get('damage') or '–'), fmt(r['stats'].get('cooldown') or '–')))
    gal.append('')
pk = Counter(x for r in items for x in r['pools'])
note_of = {r['obj']: r for r in items}
def cell(objs_):
    return '<br>'.join('[[%s\\|%s]]' % (note_of[o]['note'], note_of[o]['name']) if o in note_of else re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', o[4:]).title() + ' (Duos, no note)' for o in objs_) or '–'
pooltab = ['## Shop pools', 'Every item the rarity roll can give, per pool. The base pool is always in; a pack pool only when the pack is in play ([[Oaken Shop Rolls#Pools]]). Duos uses a bigger base pool.', '',
           '| Pool | Common | Rare | Epic | Legendary |', '|---|---|---|---|---|']
for k in ['Typeless'] + PACKS + ['TypelessDuos']:
    lab = {'Typeless': 'Base', 'TypelessDuos': 'Base (Duos)'}.get(k, k)
    v = POOLS[k] if k != 'TypelessDuos' else {r: [o for o in POOLS[k][r] if o not in POOLS['Typeless'][r]] for r in POOLS[k]}
    pooltab.append('| **%s**%s | %s |' % (lab, ' (extra items only)' if k == 'TypelessDuos' else '', ' | '.join(cell(v[r]) for r in ['common', 'rare', 'epic', 'legendary'])))
pooltab += ['', 'Items in two pack pools: ' + ', '.join('[[%s\\|%s]] (%s)' % (r['note'], r['name'], ' + '.join(r['pools'])) for r in sorted(items, key=lambda r: r['name']) if len([x for x in r['pools'] if x in PACKS]) > 1) + '.', '']
idx = ['---', 'tags:', '  - oaken/index', '---', '# Oaken Items', '',
       '[[Oaken Tower]] › Items · also: [[Oaken Potions]], [[Oaken Perks]], [[Oaken Shop Rolls]]', '',
       '> [!summary] %d items, one note each' % len(items),
       '> Each note has the picture, price, rarity, types, base stats, and stats, price and effect for every star (0★–3★).',
       '> ' + ' · '.join('%s: `%d`' % (k.capitalize(), cnt[k]) for k in RAR if cnt[k]) + ' · sortable: [[Oaken Items.base]]', '',
       '%% col-start %%', '%% col-break:50,b:blue-soft,sb:1,bc:blue %%', '**Items per shop pool** (from `init_itemPools`; an item can be in two packs)',
       ' · '.join('%s `%d`' % (k, pk[k]) for k in PACKS if pk[k]), '**Base pool**: `%d` · **Duos only**: `%d` · **never in the shop**: `%d`' % (pk['Base'], pk['Duos'], sum(1 for r in items if not r['pools'])),
       '%% col-break:50,b:secondary,sb:1,bc:gray %%',
       '**Stars:** every note lists stats, price and effect for 0★ to 3★; stats and price double per star, see [[Oaken Stars and Merging]].',
       '**Not in the shop:** Special, Cursed and Forged items come from encounters, lucky rolls and events, not from the rarity roll.',
       '%% col-end %%', '', '![[Oaken Items.base]]', ''] + pooltab + gal
open(os.path.join(OUT, 'Oaken Items.md'), 'w').write('\n'.join(idx))
open(os.path.join(OUT, 'Oaken Items.base'), 'w').write('''filters:
  and:
    - file.inFolder("Games/Oaken Tower/Items")
properties:
  note.name:
    displayName: Item
  note.rarity:
    displayName: Rarity
  note.price:
    displayName: Price
  note.types:
    displayName: Types
  note.pools:
    displayName: Shop pool
  note.damage:
    displayName: Damage
  note.cooldown:
    displayName: Cooldown
views:
  - type: table
    name: All
    order:
      - file.name
      - rarity
      - price
      - types
      - pools
      - damage
      - cooldown
    sort:
      - property: price
        direction: ASC
  - type: cards
    name: Pictures
    order:
      - file.name
      - rarity
      - price
      - types
    image: note.image
    imageFit: contain
''')
# potions
pt = ['---', 'tags:', '  - oaken/index', '---', '# Oaken Potions', '', '[[Oaken Tower]] › Potions · also: [[Oaken Items]], [[Oaken Lucky Rerolls]]', '',
      '> [!summary] %d potions, vials, essences and candies' % len(potions),
      '> Used from the pouch; they are not items and never count for [[Oaken Family Weighting]]. Texts from `locales/en.json`.', '']
# potion shop lists, in the order scr_refresh_enabled_items builds them (vialArray, essenceArray, lesser, regular, major)
SHOPGRP = ['Vial', 'Essence', 'Lesser potion', 'Potion', 'Major potion']; grp_of, gi = {}, 0
for k, v in tokens(fn['gml_Script_scr_refresh_enabled_items']):
    if k == 'ref' and v[0] == 0x1000000 and gi < len(SHOPGRP): grp_of[objs[v[1]]['name'].removesuffix('Shop')] = SHOPGRP[gi]
    elif k == 'var' and v == 'array_push' and grp_of: gi += 1
for r in potions: r['grp'] = grp_of.get(r['obj']) or ('Candy' if 'Candy' in r['types'] else 'Shard' if 'Shard' in r['types'] else 'Not in the potion shop')
for grp in SHOPGRP + ['Candy', 'Shard', 'Not in the potion shop']:
    g = sorted([r for r in potions if r['grp'] == grp], key=lambda r: r['name'])
    if not g: continue
    pt += ['## %s (%d)' % (grp, len(g)), '| | Name | Effect |', '|---|---|---|']
    for r in g:
        r['img'] = save_img(r['sprite'], 'Oaken Potion %s.png' % clean(r['name']))
        pt.append('| ![[%s\\|40]] | **%s** | %s |' % (r['img'], r['name'], r['text'].replace('|', '\\|')))
    pt.append('')
rest = [r for r in potions if 'img' not in r]
if rest:
    pt += ['## Other (%d)' % len(rest), '| | Name | Types | Effect |', '|---|---|---|---|']
    for r in sorted(rest, key=lambda r: r['name']):
        r['img'] = save_img(r['sprite'], 'Oaken Potion %s.png' % clean(r['name']))
        pt.append('| ![[%s\\|40]] | **%s** | %s | %s |' % (r['img'], r['name'], ', '.join(r['types']), r['text'].replace('|', '\\|')))
pt += ['', '> [!info] Source', '> `obj_potionParent` children in `data.win`, their Create events, `locales/en.json` (`potions.*`). Generated by `.generator/items.py`. See [[About Oaken Tower]].', '']
open(os.path.join(OUT, 'Oaken Potions.md'), 'w').write('\n'.join(pt))
# perks
e = L['encounters']; pr = ['---', 'tags:', '  - oaken/index', '  - oaken/perks', '---', '# Oaken Perks', '',
     '[[Oaken Tower]] › Perks · effect on the odds: [[Oaken Perks and Odds]]', '', '| | # | Perk | Effect | Unlock |', '|---|---|---|---|---|']
n = 0
while 'perk%dName' % n in e:
    si = sidx.get('spr_perk%d' % n)
    img = save_img(si, 'Oaken Perk %d.png' % n) if si is not None else None
    pr.append('| %s | %d | **%s** | %s | %s |' % ('![[%s\\|48]]' % img if img else '', n, e['perk%dName' % n].title(),
              e['perk%dText' % n], e.get('perk%dUnlock' % n, '–')))
    n += 1
pr += ['', '> [!info] Source', '> Texts from `locales/en.json` (`encounters.perkN*`), pictures `spr_perkN` from `data.win`. Generated by `.generator/items.py`. See [[About Oaken Tower]].', '']
open(os.path.join(OUT, 'Oaken Perks.md'), 'w').write('\n'.join(pr))
# encounter portraits (used by the hand-written Oaken Encounters note)
for o in objs:
    if o['parent'] == oidx['obj_encounterParent'] and o['sprite'] >= 0:
        save_img(o['sprite'], 'Oaken Encounter %s.png' % o['name'].replace('obj_choose', '').replace('obj_', '').title(), scale=1)
shutil.rmtree(TMP)
print(len(items), 'items,', len(potions), 'potions,', n, 'perks')
