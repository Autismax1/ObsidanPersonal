---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Mountain/cave"
water: true
water_area: 4121
ground: "Land"
tracks: 2
track_length: 657
los_blockers: 7
los_blocker_area: 73927
removables: 2
removables_cost: 2000
mechanics: 1
---

# Sunken Columns

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Mountain/cave
> **Tracks** 2 · **Length** 641–657 units (a red bloon needs 26s–26s)
> **Water** yes, 4,121 units² (≈ 64×64 square)
> **Line-of-sight blockers** 7, 73,927 units²
> **Removables** 2, $2,000 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Sunken Columns.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 641, 657 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Puddle | 2 | $1,000 |  |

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
