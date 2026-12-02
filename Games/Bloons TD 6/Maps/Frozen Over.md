---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Snow"
water: true
water_area: 8143
ground: "Land"
tracks: 1
track_length: 1503
los_blockers: 2
los_blocker_area: 19196
removables: 0
removables_cost: 0
mechanics: 1
---

# Frozen Over

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Snow
> **Tracks** 1 · **Length** 1,503 units (a red bloon needs 60s)
> **Water** yes, 8,143 units² (≈ 90×90 square)
> **Line-of-sight blockers** 2, 19,196 units²
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Frozen Over.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,503 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- The map can place its own units: Cave Monkey.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
