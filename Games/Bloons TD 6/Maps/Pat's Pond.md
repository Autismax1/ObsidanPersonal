---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Water"
water: true
water_area: 16267
ground: "Land"
tracks: 2
track_length: 811
los_blockers: 6
los_blocker_area: 61006
removables: 4
removables_cost: 2000
mechanics: 1
---

# Pat's Pond

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Water
> **Tracks** 2 · **Length** 779–811 units (a red bloon needs 31s–32s)
> **Water** yes, 16,267 units² (≈ 128×128 square)
> **Line-of-sight blockers** 6, 61,006 units²
> **Removables** 4, $2,000 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Pat's Pond.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 779, 811 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Pond Rocks | 2 | $500 |  |
| Swamp Trees | 2 | $500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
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
