---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Dark grass"
water: false
water_area: 0
ground: "Land"
tracks: 2
track_length: 806
los_blockers: 6
los_blocker_area: 56289
removables: 5
removables_cost: 1400
mechanics: 3
---

# Mushroom Grotto

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Dark grass
> **Tracks** 2 · **Length** 805–806 units (a red bloon needs 32s–32s)
> **Water** no
> **Line-of-sight blockers** 6, 56,289 units²
> **Removables** 5, $1,400 to clear all
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Mushroom Grotto.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 805, 806 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Mushroom | 4 | $250 |  |
| Area Trigger Mushroom Main | 1 | $400 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Fog of war hides parts of the map.
- Removing some objects changes the map (new placement areas or track).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
