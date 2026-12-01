---
tags:
  - btd6
---
# About Bloons TD 6

[[Bloons TD 6]] › About

- **Source:** the game's own model file `sim_model` (in `game_model_assets_all_*.bundle`), from the Steam install, **version 57.4** (build 26122510), read on 1 Dec 2026. Names and descriptions come from the game's English text table; the pictures in `Images/` are the game's own portraits and bloon sprites (`asset_references` and `sprite_atlases` bundles): one per note at 256 px, plus every upgrade tier's portrait and the hero level portraits (levels 3, 7, 10, 20 and a few others) at 160 px for the cards, the 14 paragon portraits and the elite boss portraits.
- **How it was read:** `sim_model` is a binary written by the game's generated `GameModelLoader`. Its reader functions were disassembled from `GameAssembly.dll` with REA (reverse engineering tool) and the IL2CPP metadata, turning each `Set_v_<Type>_Fields` function into a field-read recipe. The decoder reads the whole file in sync (all 354,277 objects, ending on the `GameModel` root), so every number is the game's value, not a wiki's.
- **Checked against:** Blooncyclopedia's own game dumps (version 55.1): 1,287 of 1,339 compared values (range, cooldown, pierce, damage of every pure-path tier) match. The rest are towers whose first projectile differs in the two dumps (e.g. a mortar shell vs its explosion) or changes since 55.1. MOAB-class RBE and hero XP curves match known values. **Checked in-game:** no.
- **Not from the model file:** only the difficulty price rounding, a code constant taken from Blooncyclopedia ([[Costs and XP]] says so). Hero XP per level is in the model (each level is an upgrade with an XP cost).
- **Left out:** Rogue Legends and Frontier content (Glass and other legends-only bloons, artifacts), and the **Sheriff** tower, which is in the data but has no in-game text yet (likely unreleased).
- **Rounds:** the `DefaultRoundSet` and `AlternateRoundSet` ScriptableObjects from `game_data_assets_all_*.bundle` (rounds 1–100 shown), with their linked income set (pop-cash multipliers by round). RBE, cash per bloon and needed popping power are computed from the bloon models. The end-of-round bonus ($100 + round) and lower cash for small bloons after round 80 are code-side, taken from Blooncyclopedia; the resulting cash matches their round list exactly (e.g. $178,994 total by round 100).
- **Paragon degrees:** power per degree, power caps and rates, and the per-degree bonus constants are game data (`ParagonDegreeDataModel`); the formulas combining them, and the 2,000 power of a Paragon Power Totem, follow Blooncyclopedia (their numbers match every constant).
- **What can pop what:** computed from the model. A tower pops a bloon when one of its damage sources (attacks, abilities, sub-towers like sentries, beasts and drones) has none of the bloon's properties in its "can't damage" flags, and, for camo, sits in an attack that can target camo. Every legal upgrade state (crosspaths included) is checked and the cheapest ones are listed. Help from other towers comes from their support models (village buffs, ability zones, bloon debuffs, camo/lead removal), with tower filters (e.g. water towers only). Two things are code-side and taken from the game's own text: Acidic Mixture Dip granting Lead popping, and Geraldo's See Invisibility Potion. Frozen is left out (it's a state, not a bloon type).
- **Stat wording:** fields that only affect visuals or sound are dropped; the rest is shown with the game's names, lightly renamed (see [[Reading Stat Blocks]]). A few rarely used model types set fields through reflection in a way the decoder can't name exactly; those fall back to the field order and may be misnamed. Headline stats (cost, range, damage, pierce, cooldown, camo, bonus damage, health, speed) are all named directly.

## Generated notes
Every note in `Towers/`, `Heroes/`, `Bloons/`, `Bosses/`, plus [[Towers]], [[Heroes]], [[Bloons]], [[Damage and Immunities]] and [[Costs and XP]], is generated. Hand edits there are lost on the next run; put your own notes in separate notes and link the tower. Written by hand: [[Bloons TD 6]], [[Reading Stat Blocks]] and this note.

## Regenerating after a patch
Scripts are in the hidden folder `.generator/`. They need Python with `UnityPy`, `capstone` and `pefile`.
1. With REA, run `inspect_il2cpp_metadata` on `BloonsTD6_Data/il2cpp_data/Metadata/global-metadata.dat` with `binary_path` = `GameAssembly.dll`, then `export_evidence_bundle` to `<work>/out/meta_bundle.json`.
2. `PY=<that python> sh .generator/run.sh <BloonsTD6 game folder> <work folder> "<this folder>" <version>`
3. The decode step stops with "decoder out of sync" if a patch changed the format. Build-specific bits to check then: the BinaryReader vtable offsets and the `0x180003f20` slot helper in `extract.py`, and the image base `0x180000000`.

## Tags
`#btd6/tower` (+ `/primary`, `/military`, `/magic`, `/support`), `#btd6/hero`, `#btd6/bloon` (+ `/basic`, `/moab`), `#btd6/boss`, `#btd6/reference`, `#btd6/index`
