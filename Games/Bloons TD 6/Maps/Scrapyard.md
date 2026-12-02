---
tags:
  - btd6/map
  - btd6/map/beginner
difficulty: "Beginner"
difficulty_rank: 1
theme: "Dirt"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 1825
los_blockers: 12
los_blocker_area: 11764
removables: 0
removables_cost: 0
mechanics: 2
---

# Scrapyard

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Beginner** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Beginner · **Theme** Dirt
> **Tracks** 1 · **Length** 1,825 units (a red bloon needs 73s)
> **Water** no
> **Line-of-sight blockers** 12, 11,764 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Scrapyard.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 1,825 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- The map attacks bloons itself: extra damage to some bloon types, stuns for 6s, 5 damage.
- Has objects you click to trigger them (cooldowns in the data: 60s).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
