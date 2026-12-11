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

## Who you meet

**Day 2**

| ![[Oaken Encounter Priest.png\|64]]<br>Priest |
|---|

**Day 3**

| ![[Oaken Encounter Pirate.png\|64]]<br>Pirate | ![[Oaken Encounter Warrior.png\|64]]<br>Warrior | ![[Oaken Encounter Potionseller.png\|64]]<br>Potion Seller | ![[Oaken Encounter Shieldbearer.png\|64]]<br>Shieldbearer | ![[Oaken Encounter Blacksmith.png\|64]]<br>Blacksmith | ![[Oaken Encounter Homebrewer.png\|64]]<br>Home-Brewer | ![[Oaken Encounter Traveller.png\|64]]<br>Traveller | ![[Oaken Encounter Katya.png\|64]]<br>Katya |
|---|---|---|---|---|---|---|---|

**Day 5**

| ![[Oaken Encounter Chronomancer.png\|64]]<br>Chronomancer | ![[Oaken Encounter Elder.png\|64]]<br>Elder | ![[Oaken Encounter Enchanter.png\|64]]<br>Enchanter | ![[Oaken Encounter Archer.png\|64]]<br>Elven Archer | ![[Oaken Encounter Salesman.png\|64]]<br>Salesman | ![[Oaken Encounter Potionshop.png\|64]]<br>Granny | ![[Oaken Encounter Sage.png\|64]]<br>Sage | ![[Oaken Encounter Backpackgirl.png\|64]]<br>Backpack Girl |
|---|---|---|---|---|---|---|---|

**Day 7 · 8 · 10**

| ![[Oaken Encounter Cleric.png\|64]]<br>Cleric (7) | ![[Oaken Encounter Celestia.png\|64]]<br>Celestia | ![[Oaken Encounter Eldrin.png\|64]]<br>Master Alderos | ![[Oaken Encounter Carmen.png\|64]]<br>Carmen | ![[Oaken Encounter Kingmidas.png\|64]]<br>King Midas | ![[Oaken Encounter Lyra.png\|64]]<br>Lyra | ![[Oaken Encounter Draven.png\|64]]<br>Count Vlado | ![[Oaken Encounter Sirdrakk.png\|64]]<br>Drakk'Zar | ![[Oaken Encounter Bishop.png\|64]]<br>Bishop (10) |
|---|---|---|---|---|---|---|---|---|

**Other**

| ![[Oaken Encounter Shadydealer.png\|64]]<br>Shady Dealer | ![[Oaken Encounter Miriel.png\|64]]<br>Miriel | ![[Oaken Encounter Seer.png\|64]]<br>Seer | ![[Oaken Encounter Mrspook.png\|64]]<br>Mr. Spook | ![[Oaken Encounter Nicholas.png\|64]]<br>Nicholas |
|---|---|---|---|---|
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
