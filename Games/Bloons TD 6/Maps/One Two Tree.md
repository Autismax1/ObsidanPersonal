---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Snow"
water: true
water_area: 0
ground: "Land"
tracks: 1
track_length: 1330
los_blockers: 27
los_blocker_area: 50666
removables: 0
removables_cost: 0
mechanics: 2
---

# One Two Tree

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Snow
> **Tracks** 1 · **Length** 1,330 units (a red bloon needs 53s)
> **Water** yes, but only under obstacles or removables, or added later in the game
> **Line-of-sight blockers** 27, 50,666 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 One Two Tree.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,330 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Buff zones (all towers): +1 damage, +1 pierce, +15% range, attack cooldown ×0.85, price −10%.
- Placement areas change after rounds 2, 4, 5, 7, 8, 15, 16, 18, 19, 21, 23, 24, 25, 27, 28, 55, 56, 58, 59, 71, 72, 76, 77.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
