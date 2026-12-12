---
tags:
  - oaken
---
# About Oaken Tower

[[Oaken Tower]] › About

- **Source:** the game's own code, Steam build `26700742` (app `3400960`, game files from 18 Nov 2026), analysed on 11 Dec 2026.
- **Checked in-game:** no. All values are from the code, and a patch can change them.
- **How it was read:** Oaken Tower is a GameMaker game compiled with YYC, so its logic is native x64 code in `oakenTower.exe` (`data.win` holds only assets and texts). The exe was decompiled with Ghidra 12.2 through REA (reverse engineering tool). GameMaker function names, variable names and object indices come from the exe's own name tables and `data.win`. Texts come from `locales/en.json`.
- **Functions behind each note:**
  - [[Oaken Shop Rolls]]: `obj_itemSpawner` User Event 0, `scr_refresh_enabled_items`
  - [[Oaken Family Weighting]]: `__pick_weighted_by_owned_types`, `__owned_type_units_from_inventory`, `__get_types_for_shop_obj`
  - [[Oaken Lucky Rerolls]]: `obj_reroll` User Event 0
  - [[Oaken Encounters]]: `obj_spawnEncounter` Alarm 1
  - [[Oaken Perks and Odds]]: `scr_initPerk`
  - [[Oaken Items]] and the item notes in `Items/`: each item's `gml_Object_<item>_Create_0` (price, rarity, types, base stats, ranged), texts `item.*`
  - [[Oaken Potions]]: `obj_potionParent` children, shop lists from `scr_refresh_enabled_items`, texts `potions.*`
  - [[Oaken Perks]]: texts `encounters.perkN*`
  - Shop pools per pack in [[Oaken Items]] and each item note: `init_itemPools` (Ghidra pseudocode, parsed by `.generator/pools.py`)
  - [[Oaken Stars and Merging]]: `scr_merge`, `obj_starlightPotion` / `obj_crownforgeBrew` Mouse 56, `setOriginalValues`, `obj_itemParent` Draw GUI, `scr_gainTripleStats`
- **Pictures** (`Images/`): decoded from `data.win` (texture pages are bzip2-compressed GameMaker QOI, cut out by the sprite's texture-page entry, frame 0, scaled 2× without smoothing). Items, potions, perks and encounter portraits.
- **Re-check on 11 Dec 2026** (same build `26700742`): the Ghidra project of the first run was gone, so the code was re-read with REA's objdump route and a constant reader (`.generator/items.py`). Everything the notes say still matches the code:
  - rarity table `75/25 … 20/30/30/20` in `obj_itemSpawner` User Event 0
  - weighting constants `0.4, 0.5, 0.7, 1.0, 1.7, 4, 0.999` in `__pick_weighted_by_owned_types` (the `1.2 − 0.5·p` in [[Oaken Family Weighting]] is the same as `1 − 0.5·(p − 0.4)`); owned units `1` / `3` (triple) in `__owned_type_units_from_inventory`
  - lucky roll limits `25`, `60`, `99`, `999` in `obj_reroll` User Event 0
  - the whole encounter schedule (days 2, 3, 5, 7, 8, 10, 13, 17, perk 14 check) in `obj_spawnEncounter` Alarm 1
- **Not read:** exact luck values of potions and items, the Goblet spawner ("Goblets are much more likely to appear" from King Midas).
- **Ghidra on this machine** (11 Dec 2026): Ghidra 12.2 + Temurin JDK 25.0.5.1 in `~/tools`, project `~/tools/ghidra-projects/oaken.gpr` (light analysis, 155 s), names applied from `.generator/mklabels.py` (5 468 functions, 19 971 variable and constant labels). Pseudocode in `~/tools/oaken-work/decomp/`.
- **Written by hand** from the decompiled code: the `Mechanics/` notes, the `Tips/` notes and [[Oaken Tips]], [[Oaken Tower]], this note.
- **Generated** by `.generator/items.py` (change the generator, not the note): `Items/`, `Images/`, [[Oaken Items]], `Oaken Items.base`, [[Oaken Potions]], [[Oaken Perks]].

## Tags
- `#oaken/index`, `#oaken/shop`, `#oaken/encounters`, `#oaken/perks`, `#oaken/item` (with `#oaken/item/<rarity>`)
