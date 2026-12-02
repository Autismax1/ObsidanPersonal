---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "City"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 1253
los_blockers: 0
los_blocker_area: 0
removables: 2
removables_cost: 1000
mechanics: 1
---

# KartsNDarts

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** City
> **Tracks** 1 · **Length** 1,253 units (a red bloon needs 50s)
> **Water** no
> **Line-of-sight blockers** none
> **Removables** 2, $1,000 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 KartsNDarts.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,253 units, off-screen part included

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Tyre Pile | 2 | $500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons can't be hit on parts of the track (6 track points, e.g. tunnels or covers).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
