---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: true
water_area: 2778
ground: "Land"
tracks: 4
track_length: 968
los_blockers: 14
los_blocker_area: 64893
removables: 4
removables_cost: 8000
mechanics: 1
---

# Spillway

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 4 · **Length** 952–968 units (a red bloon needs 38s–39s)
> **Water** yes, 2,778 units² (≈ 53×53 square)
> **Line-of-sight blockers** 14, 64,893 units²
> **Removables** 4, $8,000 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Spillway.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 952, 953, 957, 968 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Wall Piece | 4 | $2,000 |  |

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
