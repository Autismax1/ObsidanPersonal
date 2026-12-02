---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Grass"
water: true
water_area: 8911
ground: "Land"
tracks: 1
track_length: 1571
los_blockers: 5
los_blocker_area: 11095
removables: 0
removables_cost: 0
mechanics: 4
---

# Spa Pits

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Grass
> **Tracks** 1 · **Length** 1,571 units (a red bloon needs 63s)
> **Water** yes, 8,911 units² (≈ 94×94 square)
> **Line-of-sight blockers** 5, 11,095 units²
> **Removables** none
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Spa Pits.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,571 units, off-screen part included
- 5 track section(s) only open during the game

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- 5 track section(s) start closed and open during the game.
- Bloons can't be hit on parts of the track (26 track points, e.g. tunnels or covers).
- Bloons move ×5 speed on parts of the track.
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
