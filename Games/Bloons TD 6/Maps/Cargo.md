---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: true
water_area: 
ground: "Water"
tracks: 1
track_length: 589
los_blockers: 11
los_blocker_area: 10535
removables: 0
removables_cost: 0
mechanics: 4
---

# Cargo

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 1 · **Length** 589 units (a red bloon needs 24s)
> **Water** yes, the default ground is water (18,230 units² of land areas)
> **Line-of-sight blockers** 11, 10,535 units²
> **Removables** none
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Cargo.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 589 units, off-screen part included
- Bosses use a separate route
- MOAB-class bloons use a separate route
- 1 track section(s) only open during the game

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Round | 2 | $500 | appears later |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
- Bosses take their own route.
- 1 track section(s) start closed and open during the game.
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
