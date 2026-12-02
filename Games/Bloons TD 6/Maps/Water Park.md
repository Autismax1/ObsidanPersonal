---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "City"
water: true
water_area: 20345
ground: "Land"
tracks: 2
track_length: 944
los_blockers: 13
los_blocker_area: 34977
removables: 0
removables_cost: 0
mechanics: 2
---

# Water Park

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** City
> **Tracks** 2 · **Length** 685–944 units (a red bloon needs 27s–38s)
> **Water** yes, 20,345 units² (≈ 143×143 square)
> **Line-of-sight blockers** 13, 34,977 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Water Park.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 685, 944 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.
- Bloons move ×0.9 speed on parts of the track.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
