---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Dirt"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 697
los_blockers: 10
los_blocker_area: 22706
removables: 0
removables_cost: 0
mechanics: 2
---

# Sunset Gulch

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Dirt
> **Tracks** 1 · **Length** 697 units (a red bloon needs 28s)
> **Water** no
> **Line-of-sight blockers** 10, 22,706 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Sunset Gulch.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 697 units, off-screen part included
- Bosses use a separate route
- MOAB-class bloons use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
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
