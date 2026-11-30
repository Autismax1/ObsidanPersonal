---
tags:
  - brotato/tip
  - brotato/tip/exploit
topic: runs
applies_to:
  - quit and resume
  - Fish Hook
  - Candy Bag
  - meca
  - Gangster
  - rerolls
verified: tested
impact: core
added: 2026-11-30
---
# Reroll by reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses quit and resume, or closing the game, to reroll or undo parts of the run. Skip it for a clean run.

> [!tip]
> The run is saved only in the shop: when it opens, when you pause, and when you press **Go**. **Exit to the main menu and resume** to go back to that save and reroll everything rolled after it. **Closing the game without pausing** (Alt+F4 or Steam's Stop button) also undoes shop actions since the last save.

## Save points
- Saved: shop opens, pause in the shop, **Go** (`base_shop.gd` `save_run_state`). Nothing is saved during the wave.
- **Resume** always loads the last shop save: same items, locks, materials, rerolls and pity.
- When the last player dies, the save is deleted (`main.gd` `_on_player_died`): quit **before** dying.

## Quit and resume
Rolled after the save on Go, so pressing Go again rolls them again. Quit right at the start of the wave; the wave restarts anyway.

| What | How to check | Notes |
|---|---|---|
| [[Fish Hook]] curse on locked items | pity in the pause menu: `0` = an item got cursed | tested in a run. Each locked item rolls `pity + Fish Hook %` ([[Curse#Other ways to get curses]]). Keep only good rolls: [[Skip low-rolled cursed limited items]] |
| [[Candy Bag]] stats | pause menu at wave start | each point is a random primary stat |
| [[Candy Bag]] extra elite (`10%`) | elite spawns `1` second into the wave | every elite drops a legendary crate up to wave 20 ([[Getting caught stealing gives a legendary crate]]) |
| Meca stat choices | press Mechanize, look at the pair | rolled once per weapon while the shop is open. Pause, quit, resume: 2 new choices, no parts spent |

## Replay the wave
Quitting any time before the wave ends and resuming replays the whole wave from the shop save, with new random drops and spawns:
- **Evolution fruit:** how many drop (`2%` per normal kill) and, while your evolution is between `−2` and `+2`, which side (50/50 per fruit). Past `±2` the side is fixed ([[Evolution Drops#Meca and mutant fruit]]). Fruit applies on pickup but is only saved at the next shop.
- **Meca parts, mutation fruit, crates:** drop chances roll again ([[Evolution Drops]], [[Materials and Crates]]).
- **Evolved and cursed enemies, loot aliens, trees:** spawn rolls again.
- Quit before the wave timer ends: the end-of-wave screen comes before the shop save, but quitting there loses the wave's level-ups and crates too.

## Retry
- **Retry** after dying restores the start-of-wave state instead: it rerolls Candy Bag's stats, but not the Fish Hook curse or the extra elite.
- **Clean record:** quitting before dying and resuming replays the wave without the **R** (retried) tag on your best result. The retry count is used for nothing else, and the wave replays with the same build, so it only helps for waves lost to a mistake.

## Close the game without pausing
Shop actions between two saves aren't saved. Pause once (that saves), act, then close the game if the result is bad and resume.

| Undo | Why it helps |
|---|---|
| A caught steal ([[Gangster]]) | the elite icon shows on stealing; resume gives the steal back. With a strong build, being caught is a gain: [[Getting caught stealing gives a legendary crate]] |
| Failed rerolls | gold and reroll price come back; later rerolls are new random rolls, so only rerolls that found something cost gold ([[Prices and Rerolls]]) |

Purchases and steals since the last save are undone too: pause right after a good buy.

## What reloading can't change
- Shop items and locks: they're saved.
- Wave events (elite and horde waves, fog, bullet hell): decided at the start of the run.
- Level-up and crate choices, mutations: they happen at the end of the wave, before the shop saves. Quitting there loses the whole wave.
- There's no run seed: reloaded rolls are new random rolls ([[Shop Item Rolls#Randomness]]).

## Good with
- [[Fish Hook]] (stacks up to 3), [[Creature]] (starts with a cursed Fish Hook), [[Sailor]]
- [[Candy Bag]] and builds that kill elites easily
- [[Meca rank costs]]: late mechanizes cost the most parts

## Bad with
- [[Gangster]]: Fish Hook never shows up in its shop ([[Hidden Effects]])
