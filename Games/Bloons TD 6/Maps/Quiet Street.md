---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Snow"
water: true
water_area: 0
ground: "Land"
tracks: 2
track_length: 882
los_blockers: 8
los_blocker_area: 24673
removables: 7
removables_cost: 2250
mechanics: 3
---

# Quiet Street

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Snow
> **Tracks** 2 · **Length** 882 units (a red bloon needs 35s)
> **Water** yes, but only under obstacles or removables, or added later in the game
> **Line-of-sight blockers** 8, 24,673 units²
> **Removables** 7, $2,250 to clear all
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Quiet Street.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 882, 882 units, off-screen part included
- Bosses use a separate route
- MOAB-class bloons use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Car | 5 | $250 |  |
| Ice Top | 1 | $500 |  |
| Ice Bottom | 1 | $500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
- Bosses take their own route.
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
