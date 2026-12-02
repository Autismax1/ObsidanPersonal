---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Dirt"
water: true
water_area: 901
ground: "Land"
tracks: 1
track_length: 1335
los_blockers: 8
los_blocker_area: 17992
removables: 6
removables_cost: 188435
mechanics: 1
---

# Three Mines 'Round

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Dirt
> **Tracks** 1 · **Length** 1,335 units (a red bloon needs 53s)
> **Water** yes, 901 units² (≈ 30×30 square)
> **Line-of-sight blockers** 8, 17,992 units²
> **Removables** 6, $188,435 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Three Mines 'Round.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,335 units, off-screen part included

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Ore | 1 | $100,000 | takes 20 rounds, pays $160,000 |
| Ore | 1 | $50,000 | takes 10 rounds, pays $72,000 |
| Ore | 1 | $10,000 | takes 10 rounds, pays $15,000 |
| Ore | 1 | $3,000 | takes 10 rounds, pays $4,600 |
| Ore | 1 | $25,000 | takes 10 rounds, pays $37,000 |
| Ore | 1 | $435 | takes 10 rounds, pays $870 |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Fog of war hides parts of the map.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
