---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Snow"
water: true
water_area: 14819
ground: "Land"
tracks: 1
track_length: 646
los_blockers: 16
los_blocker_area: 45569
removables: 0
removables_cost: 0
mechanics: 2
---

# Glacial Trail

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Snow
> **Tracks** 1 · **Length** 646 units (a red bloon needs 26s)
> **Water** yes, 14,819 units² (≈ 122×122 square)
> **Line-of-sight blockers** 16, 45,569 units²
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Glacial Trail.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 646 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons can't be hit on parts of the track (4 track points, e.g. tunnels or covers).
- Every 10 rounds all towers freeze for 2 rounds (not: Ice Monkey, Silas).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
