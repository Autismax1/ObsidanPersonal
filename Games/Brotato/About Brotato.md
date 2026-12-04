---
tags:
  - brotato
---
# About Brotato

[[Brotato]] › About

- **Source:** the game's own data and scripts, unpacked from `Brotato.pck` with REA (reverse engineering tool) and decompiled. Game files from 24 Nov 2026.
- **Checked in-game:** no. These are values from the code, and a patch can change them.
- **Names:** characters and items use their internal IDs, cleaned up. A few in-game names differ slightly.
- **Generated notes:** every note in `Characters/`, `Items/` and `Weapons/`, plus [[Items]], [[Weapons]], [[Weapon Classes]], [[Wanted Tags]], [[Item Groups]] and [[Item Caps]], was generated from the game data. On 26 Nov 2026 they were restructured so each fact appears once per note (the old layout is in the git history before that date). The generator for character and item notes is no longer on this machine, so regenerating those would need a new script that writes this layout. Weapon notes have their own generator (see **Weapon notes** below). Put your own notes in [[Tips]] and link the item instead.
- **Effect text** is built from the game's internal effect keys, so it is close to the tooltip but not word for word.
- **Cursed values** are computed with the game's own curse rules at the worst (+10%) and best (+110%) roll. A few effects with special curse rules are described in words instead.
- **Layout:** on 29 Nov 2026, hub, cheat sheet, character, item and weapon notes got side-by-side boxes using the Advanced Multi Column plugin (`%% col-start %%` … `%% col-end %%`). Colours: blue = shop/weapon facts, green = good for you (favoured by, starting choice), red = banned. Without the plugin, the markers stay hidden and the content reads top to bottom.
- **Character pictures** (1 Dec 2026): each character's icon from the game files, in `Images/` as `Brotato <Character>.png`, shown next to the At a glance box and in [[Character lookup]]. Generator: `.generator/images.py`, run `python3 -I .generator/images.py <unpacked Brotato.pck> .` from the Brotato folder.
- **Weapon notes** (30 Nov 2026): one grid per note, a column per tier and a row each for base stats (blue), cursed worst/best roll (pink) and meca after 1 → 8 mechanizes (orange). Each base card also shows that tier's max damage: cursed best roll vs meca after 8 mechanizes. Single-tier weapons show the three side by side. Meca and turret/effect damage come from the game scripts; cursed landmines and dart traps only spawn faster (the curse flag on structures is visual only). Generator: `.generator/weapon_layout.py` (hidden folder in the vault), run `python3 -I .generator/weapon_layout.py <unpacked Brotato.pck> Weapons`. It keeps the old note text in `sections.json`, so edit weapon notes by hand only if you won't regenerate.
- **Enemy notes** (4 Dec 2026, game files from 3 Dec 2026): one note per enemy in `Enemies/` (stats as properties, picture plus meca / mutant skins in `Images/` as `Brotato Enemy <Name>.png`), and [[Enemies]] compares them with Dataview and Meta Bind, plus `Enemies.base`. Generator: `.generator/enemy_layout.py`, run `python3 -I .generator/enemy_layout.py <unpacked Brotato.pck> .` from the Brotato folder. Bat, Dino Egg and Tentacle are named "(enemy)" because items use those names; the loot alien Evil Mob is named per zone. [[Enemy Variants]] is hand-written from the decompiled scripts; `.generator/gdsc.py` decodes a `.gdc` script.
- **Lookup properties** (30 Nov 2026): item notes got `favoured_by` and `never_offered_to`, character notes `starting_weapons`, copied from their own text. [[Character lookup]] reads them with Dataview and Meta Bind.
- **Written by hand:** mechanic, shop and drop notes, summarizing the decompiled code.

## Tags
- `#brotato/character`, `#brotato/mechanic`, `#brotato/shop`, `#brotato/drops`, `#brotato/enemy`, `#brotato/reference`, `#brotato/index`
- DLC: `#brotato/base-game`, `#brotato/dlc/abyssal-terrors`, `#brotato/dlc/primal-dread`
- Tips: `#brotato/tip` plus one per topic (`#brotato/tip/curse`, `…/evolution`, `…/healing`, `…/shopping`, `…/stats`, `…/drops`), and `#brotato/tip/exploit` for tips that rely on reloading or bugs
