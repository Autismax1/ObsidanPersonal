---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Water"
water: true
water_area: 
ground: "Water"
tracks: 1
track_length: 1095
los_blockers: 7
los_blocker_area: 3201
removables: 0
removables_cost: 0
mechanics: 2
---

# Lotus Island

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Water
> **Tracks** 1 · **Length** 1,095 units (a red bloon needs 44s)
> **Water** yes, the default ground is water (25,650 units² of land areas)
> **Line-of-sight blockers** 7, 3,201 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Lotus Island.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,095 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- The map attacks bloons itself: stuns for 3s; stuns for 5s.
- Has objects you click to trigger them (cooldowns in the data: 180s).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
