---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Dark grass"
water: true
water_area: 10975
ground: "Land"
tracks: 1
track_length: 904
los_blockers: 4
los_blocker_area: 26493
removables: 0
removables_cost: 0
mechanics: 3
---

# Bloonarius Prime

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Dark grass
> **Tracks** 1 · **Length** 904 units (a red bloon needs 36s)
> **Water** yes, 10,975 units² (≈ 105×105 square)
> **Line-of-sight blockers** 4, 26,493 units²
> **Removables** none
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Bloonarius Prime.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 904 units, off-screen part included
- Bosses use a separate route
- 3 track section(s) only open during the game

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Prime-numbered rounds use a different route.
- Bosses take their own route.
- 3 track section(s) start closed and open during the game.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
