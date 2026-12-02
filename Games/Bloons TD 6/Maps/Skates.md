---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Snow"
water: true
water_area: 6584
ground: "Land"
tracks: 1
track_length: 1247
los_blockers: 3
los_blocker_area: 32802
removables: 1
removables_cost: 500
mechanics: 2
---

# Skates

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Snow
> **Tracks** 1 · **Length** 1,247 units (a red bloon needs 50s)
> **Water** yes, 6,584 units² (≈ 81×81 square)
> **Line-of-sight blockers** 3, 32,802 units²
> **Removables** 1, $500 to clear all
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Skates.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,247 units, off-screen part included

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Area | 1 | $500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Has objects you click to trigger them.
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
