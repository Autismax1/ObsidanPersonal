---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Grass"
water: true
water_area: 744
ground: "Land"
tracks: 2
track_length: 1043
los_blockers: 7
los_blocker_area: 8278
removables: 0
removables_cost: 0
mechanics: 1
---

# Ascent

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Grass
> **Tracks** 2 · **Length** 788–1,043 units (a red bloon needs 32s–42s)
> **Water** yes, 744 units² (≈ 27×27 square)
> **Line-of-sight blockers** 7, 8,278 units²
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Ascent.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 788, 1,043 units, off-screen part included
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
