---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 552
los_blockers: 0
los_blocker_area: 0
removables: 0
removables_cost: 0
mechanics: 1
---

# Geared

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 1 · **Length** 552 units (a red bloon needs 22s)
> **Water** no
> **Line-of-sight blockers** none
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Geared.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 552 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- 2 placement areas rotate (45°, 108° at a time), carrying the towers on them.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
