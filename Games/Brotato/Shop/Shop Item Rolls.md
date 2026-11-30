---
tags:
  - brotato/shop
---
# Shop Item Rolls

[[Brotato]] › Shop · related: [[Rarity Odds]], [[Weapon Rolls]], [[Item Caps]]

> [!summary] At a glance
> - Slot → rarity → pool → bans and caps removed → wanted-tag filter → random pick → curse/meca roll.
> - **Wanted tag roll:** `5%` of item rolls (`10%` boosted, e.g. [[Beast Master]]) only offer items with a wanted tag. The other `95%` ignore tags.
> - Character bans apply only before the last wave: in endless, banned items come back. Endless instead bans **Piggy Bank** and **Crown**.

^glance

How one shop slot (or a crate) picks its item. Same logic for every slot.

## Order of operations
1. **Item or weapon?** See [[Weapon Rolls#How many weapons]].
2. **Rarity** is rolled from wave and luck. See [[Rarity Odds]].
3. **Pool** = all unlocked items of that rarity. With Primal Dread and evolution past ±2, the meca or mutant items are added. See [[Evolution#The ±2 threshold]].
4. **Removed from the pool:**
   - items already in the other shop slots
   - items you have the max number of. See [[Item Caps]].
   - your character's banned items and item groups. See [[#Character bans]].
   - tags removed by item effects
5. **Wanted tag filter**. See [[#Wanted tags]].
6. Pick one at random. If the pool is empty, a backup pool is used.
7. The item can turn [[Curse|cursed]] or [[Meca|meca]] (weapons). See [[Curse#Curse chance]].

## Wanted tags
- Every character has a hidden list of wanted tags. Your character note lists them.
- Wanted tags are a small nudge, not a weight.
- Which items each tag covers: [[Wanted Tags]].

## Character bans
- Banned items and [[Item Groups|banned item groups]] are removed from the pool.
- Banned level-ups are rerolled (up to 50 tries).

## Small rules
- **Axolotl** shows up at about half the normal rate (re-rolled once at 50%).
- Locked shop items count toward [[Item Caps]].
- **Lifeform Scanner** needs Danger 2+.

## Randomness
- **No run seed and no history:** every roll uses the engine's random generator, seeded from the clock once when the game starts (`progress_data.gd`, `utils.gd`). A seed function exists in the code but is never called. Chance rolls are `random(0–1) ≤ chance`.
- **The only thing from past runs is your unlocks:** the shop pool holds only unlocked items and weapons, so each new unlock makes every other item slightly rarer.
- **What differs between characters** within a run: bans ([[Characters]]), wanted tags (`5%` of item rolls), the same-weapon and same-class bonus from your weapons ([[Weapon Rolls]]), luck for rarity ([[Rarity Odds]]) and item caps ([[Item Caps]]). A character with more bans has a smaller pool, so each remaining item shows up more often.
- **Pity exists only for:** Fish Hook curses on locked items ([[Curse]]), meca parts and mutation fruit ([[Evolution Drops]]). Shop items, crates and meca/mutant fruit have none. Crates get rarer with each crate dropped in the wave instead ([[Materials and Crates#Crates]]).
