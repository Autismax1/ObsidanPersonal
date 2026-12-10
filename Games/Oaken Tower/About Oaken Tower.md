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
- **Not read:** exact luck values of potions and items, the Goblet spawner ("Goblets are much more likely to appear" from King Midas), item lists per pack.
- **Written by hand** from the decompiled code.

## Tags
- `#oaken/index`, `#oaken/shop`, `#oaken/encounters`, `#oaken/perks`
