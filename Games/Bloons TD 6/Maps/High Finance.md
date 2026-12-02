---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: true
water_area: 1147
ground: "Land"
tracks: 2
track_length: 1152
los_blockers: 28
los_blocker_area: 53058
removables: 15
removables_cost: 12550
mechanics: 2
---

# High Finance

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 2 · **Length** 830–1,152 units (a red bloon needs 33s–46s)
> **Water** yes, 1,147 units² (≈ 34×34 square)
> **Line-of-sight blockers** 28, 53,058 units²
> **Removables** 15, $12,550 to clear all
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 High Finance.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 830, 1,152 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Building | 4 | $1,500 |  |
| Building | 2 | $750 |  |
| Building | 3 | $350 |  |
| Building | 4 | $500 |  |
| Building | 2 | $1,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.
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
