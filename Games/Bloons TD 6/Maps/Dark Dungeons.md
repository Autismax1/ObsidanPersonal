---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Dark grass"
water: true
water_area: 873
ground: "Land"
tracks: 3
track_length: 413
los_blockers: 5
los_blocker_area: 82506
removables: 0
removables_cost: 0
mechanics: 8
---

# Dark Dungeons

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Dark grass
> **Tracks** 3 · **Length** 336–413 units (a red bloon needs 13s–17s)
> **Water** yes, 873 units² (≈ 30×30 square)
> **Line-of-sight blockers** 5, 82,506 units²
> **Removables** none
> **Special mechanics** 8 (below)
%% col-break:40 %%
![[BTD6 Dark Dungeons.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **3** entrance(s) at the start; route lengths: 336, 376, 413 units, off-screen part included
- MOAB-class bloons use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

> [!info]- 8 mechanics
> - MOAB-class bloons take their own route.
> - Bloons can't be hit on parts of the track (15 track points, e.g. tunnels or covers).
> - Bloons move ×2 speed on parts of the track.
> - 5 exits.
> - The map attacks bloons itself: extra damage to some bloon types, 5 damage, stuns for 6s; extra damage to some bloon types, 5 damage, stuns for 1s.
> - Has objects you click to trigger them (cooldowns in the data: 60s).
> - A statue can be activated for $30,000.
> - The map can place its own units: Dungeon Statue.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
