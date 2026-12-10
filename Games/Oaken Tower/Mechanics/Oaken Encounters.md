---
tags:
  - oaken/encounters
---
# Oaken Encounters

[[Oaken Tower]] › Run › Encounters · related: [[Oaken Perks and Odds]]

> [!summary] At a glance
> - Encounters depend **only on the day**. Each encounter day has a fixed pool.
> - Pool days: the pool is shuffled and the first **2** are shown (**3** with the Gathering perk). Every encounter in the pool has the same chance.
> - Fixed days always show the same encounter.
> - Luck, level, items, perks (except Gathering) and past runs don't change which encounters you get.
> - After a **revive**, the whole schedule moves one day later.

^glance

## Day schedule
| Day | Kind | Encounters |
|---|---|---|
| 2 | fixed | Priest |
| 3 | pool, pick 2 of 8 | Pirate · Warrior · Potion Seller · Shieldbearer · Blacksmith · Home-Brewer · Traveller · Katya |
| 5 | pool, pick 2 of 8 | Chronomancer · Elder · Enchanter · Elven Archer · Salesman · Granny (potion shop) · Sage · Backpack Girl |
| 7 | fixed | Cleric |
| 8 | pool, pick 2 of 7 | Celestia · Master Alderos · Carmen · King Midas · Lyra · Count Vlado · Drakk'Zar |
| 10 | fixed | Bishop |
| 13 | event | fountain with Holy Water |
| 17 | only if flagged | Shady Dealer (needs the `spawnShadyDealer` flag) |

- "Revive" adds `1` to every day above, so after a revive Priest comes on day 3, the first pool on day 4, and so on.
- Chance to see one encounter of an 8-pool: `2/8 = 25%` (`3/8 = 37.5%` with Gathering). Day 8: `2/7 ≈ 29%` (`3/7 ≈ 43%`).
- Internal names: Count Vlado is `obj_chooseDraven`, Master Alderos is `obj_chooseEldrin`.

## Not in the schedule
- **Miriel** comes from the revive path (`obj_spawnMiriel`), not from a day.
- **Seer** is created by the Priest, Cleric and Bishop reward choices (probably for duos, not checked).
- **Mr. Spook** and **Nicholas** have code and texts, but nothing in this build spawns them (seasonal, switched off).
- The potion shop and the normal shop (`obj_chooseShop`, `obj_choosePotions`) are shop screens, not encounters.

## Gathering perk
- Perk 14 ("You will have 3 encounter options instead of 2") is checked on days 3, 5 and 8 and adds a third encounter from the same shuffled pool.
- Its unlock ("Talk to every encounter") is tracked by `scr_register_encounter_try`.

> [!info] Source
> `obj_spawnEncounter` Alarm 1. Checked in the code only. See [[About Oaken Tower]].
