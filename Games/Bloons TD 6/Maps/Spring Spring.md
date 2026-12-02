---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Water"
water: true
water_area: 
ground: "Water"
tracks: 2
track_length: 1076
los_blockers: 6
los_blocker_area: 23487
removables: 0
removables_cost: 0
mechanics: 1
---

# Spring Spring

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Water
> **Tracks** 2 · **Length** 1,067–1,076 units (a red bloon needs 43s–43s)
> **Water** yes, the default ground is water (54,362 units² of land areas)
> **Line-of-sight blockers** 6, 23,487 units²
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Spring Spring.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 1,067, 1,076 units, off-screen part included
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
