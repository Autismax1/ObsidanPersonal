---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Dirt"
water: true
water_area: 30492
ground: "Land"
tracks: 1
track_length: 1334
los_blockers: 6
los_blocker_area: 76147
removables: 0
removables_cost: 0
mechanics: 6
---

# Quarry

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Dirt
> **Tracks** 1 · **Length** 1,334 units (a red bloon needs 53s)
> **Water** yes, 30,492 units² (≈ 175×175 square)
> **Line-of-sight blockers** 6, 76,147 units²
> **Removables** none
> **Special mechanics** 6 (below)
%% col-break:40 %%
![[BTD6 Quarry.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,334 units, off-screen part included
- Bosses use a separate route
- MOAB-class bloons use a separate route
- 1 track section(s) only open during the game

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
- Bosses take their own route.
- 1 track section(s) start closed and open during the game.
- Bloons move ×1.12 / ×1.25 speed on parts of the track.
- Has objects you click to trigger them.
- Placement areas change after rounds 39.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
