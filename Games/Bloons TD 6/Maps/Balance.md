---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Grass"
water: true
water_area: 0
ground: "Land"
tracks: 2
track_length: 904
los_blockers: 8
los_blocker_area: 19182
removables: 0
removables_cost: 0
mechanics: 1
---

# Balance

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Grass
> **Tracks** 2 · **Length** 869–904 units (a red bloon needs 35s–36s)
> **Water** yes, but only under obstacles or removables, or added later in the game
> **Line-of-sight blockers** 8, 19,182 units²
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Balance.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 8 routes, 869–904 units, off-screen part included
- Bosses use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
