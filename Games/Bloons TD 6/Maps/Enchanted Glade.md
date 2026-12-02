---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Dark grass"
water: true
water_area: 3345
ground: "Land"
tracks: 2
track_length: 571
los_blockers: 6
los_blocker_area: 50225
removables: 0
removables_cost: 0
mechanics: 5
---

# Enchanted Glade

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Dark grass
> **Tracks** 2 · **Length** 489–571 units (a red bloon needs 20s–23s)
> **Water** yes, 3,345 units² (≈ 58×58 square)
> **Line-of-sight blockers** 6, 50,225 units²
> **Removables** none
> **Special mechanics** 5 (below)
%% col-break:40 %%
![[BTD6 Enchanted Glade.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 489, 571 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.
- Bloons can't be hit on parts of the track (6 track points, e.g. tunnels or covers).
- Bloons move ×5 / ×10 speed on parts of the track.
- 2 exits.
- The map changes when lives fall below 0, 0%, 25%, 50%, 75%.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
