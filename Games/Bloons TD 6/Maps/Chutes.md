---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Grass"
water: true
water_area: 2513
ground: "Land"
tracks: 2
track_length: 656
los_blockers: 2
los_blocker_area: 2601
removables: 2
removables_cost: 700
mechanics: 1
---

# Chutes

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Grass
> **Tracks** 2 · **Length** 654–656 units (a red bloon needs 26s–26s)
> **Water** yes, 2,513 units² (≈ 50×50 square)
> **Line-of-sight blockers** 2, 2,601 units²
> **Removables** 2, $700 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Chutes.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 654, 656 units, off-screen part included

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Left Statue | 1 | $350 |  |
| Right Statue | 1 | $350 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
