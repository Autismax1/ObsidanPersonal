---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Snow"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 641
los_blockers: 22
los_blocker_area: 97017
removables: 2
removables_cost: 500
mechanics: 1
---

# Dark Path

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Snow
> **Tracks** 1 · **Length** 641 units (a red bloon needs 26s)
> **Water** no
> **Line-of-sight blockers** 22, 97,017 units²
> **Removables** 2, $500 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Dark Path.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 641 units, off-screen part included

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Cave B Tap | 2 | $1,000 | appears later |
| Cave A Tap | 2 | $1,000 | appears later |
| Cave B Tap | 1 | $250 |  |
| Cave A Tap | 1 | $500 | appears later |
| Cave A Tap | 1 | $250 |  |
| Cave B Tap | 1 | $500 | appears later |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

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
