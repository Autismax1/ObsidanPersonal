---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "City"
water: false
water_area: 0
ground: "Land"
tracks: 6
track_length: 479
los_blockers: 5
los_blocker_area: 24433
removables: 0
removables_cost: 0
mechanics: 4
---

# Tricky Tracks

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** City
> **Tracks** 6 · **Length** 360–479 units (a red bloon needs 14s–19s)
> **Water** no
> **Line-of-sight blockers** 5, 24,433 units²
> **Removables** none
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Tricky Tracks.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **6** entrance(s) at the start; route lengths: 360, 369, 380, 386, 467, 479 units, off-screen part included
- Bosses use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Bloons move ×0.12 / ×1.4 / ×3.5 / ×4 / ×5 speed on parts of the track.
- Has objects you click to trigger them.
- 3 train launchers that send a damaging train along the track.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
