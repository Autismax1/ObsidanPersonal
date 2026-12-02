---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "City"
water: true
water_area: 0
ground: "Land"
tracks: 1
track_length: 1251
los_blockers: 4
los_blocker_area: 62144
removables: 0
removables_cost: 0
mechanics: 4
---

# Tinkerton

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** City
> **Tracks** 1 · **Length** 1,251 units (a red bloon needs 50s)
> **Water** yes, but only under obstacles or removables, or added later in the game
> **Line-of-sight blockers** 4, 62,144 units²
> **Removables** none
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Tinkerton.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,251 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons move ×0.6 speed on parts of the track.
- The map attacks bloons itself: 50 damage, stuns for 3s; 3 damage.
- Has objects you click to trigger them.
- Map-specific code the data can't describe: ReverseModeTrigger.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
