"""Step 1: pull sim_model and English text out of the game, index the IL2CPP metadata, disassemble Load.

Run from the work folder (it writes out/). Needs out/meta_bundle.json from REA first:
  REA inspect_il2cpp_metadata(path=global-metadata.dat, binary_path=GameAssembly.dll) → export_evidence_bundle(out/meta_bundle.json)
"""
import glob
import json
import os
import pickle
import re
import sys

import UnityPy

GAME = sys.argv[1]  # .../steamapps/common/BloonsTD6
AA = os.path.join(GAME, 'BloonsTD6_Data/StreamingAssets/aa/StandaloneWindows64/Full')
os.makedirs('out', exist_ok=True)


def text_asset(bundle_glob, name):
    env = UnityPy.load(glob.glob(os.path.join(AA, bundle_glob))[0])
    for o in env.objects:
        if o.type.name == 'TextAsset':
            d = o.read()
            if d.m_Name == name:
                s = d.m_Script
                return s.encode('utf-8', 'surrogateescape') if isinstance(s, str) else bytes(s)
    raise SystemExit(f'{name} not found in {bundle_glob}')


open('out/sim_model.bin', 'wb').write(text_asset('game_model_assets_all_*.bundle', 'sim_model'))
open('out/english.txt', 'wb').write(text_asset('localization_assets_all_*.bundle', 'English'))

# round sets are ScriptableObjects with a type tree; keep standard and Alternate Bloons Rounds with their income sets
objs = {o.path_id: o for o in UnityPy.load(glob.glob(os.path.join(AA, 'game_data_assets_all_*.bundle'))[0]).objects}
sets = {}
for o in objs.values():
    if o.type.name == 'MonoBehaviour' and o.peek_name() in ('DefaultRoundSet', 'AlternateRoundSet'):
        t = o.read_typetree()
        inc = objs[t['linkedIncomeSet']['m_PathID']].read_typetree()
        sets[o.peek_name()] = {'rounds': t['rounds'], 'income': inc['thresholds']['items'], 'finalMultiplier': inc['finalMultiplier']}
json.dump(sets, open('out/roundsets.json', 'w'))

b = json.load(open('out/meta_bundle.json'))
r = next(x for x in b['records'] if x['normalized_result'] and 'types' in x['normalized_result'])['normalized_result']
pickle.dump({k: r[k] for k in ['types', 'methods', 'method_addresses', 'fields', 'field_types']}, open('out/meta.pkl', 'wb'))
json.dump([s['value'] for s in r['string_literals']], open('out/strlits.json', 'w'))
json.dump({'types_field': r['binary']['types_field']}, open('out/registration.json', 'w'))
addr = {}
for i, m in enumerate(r['methods']):
    a = r['method_addresses'][i]['address']
    if a:
        t = r['types'][m['declaring_type']]['name'] if m['declaring_type'] >= 0 else '?'
        addr.setdefault(int(a, 16), []).append(f"{t}.{m['name']}")
pickle.dump(addr, open('out/addr.pkl', 'wb'))

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x86dis import dis  # noqa: E402
load = next(a for a, v in addr.items() if 'GameModelLoader.Load' in v)
out = []
for i in dis(load - 0x180000000, 100000):
    s = f'0x{i.address:x} {i.mnemonic} {i.op_str}'
    m = re.search(r'call (0x[0-9a-f]+)$', s)
    if m:
        s += '   ; ' + addr.get(int(m.group(1), 16), ['?'])[0]
    out.append(s)
open('out/load_annot.asm', 'w').write('\n'.join(out))
print('prep ok: sim_model', os.path.getsize('out/sim_model.bin'), 'bytes, Load at', hex(load))
