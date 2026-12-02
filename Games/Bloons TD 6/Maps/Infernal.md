---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Mountain/cave"
water: true
water_area: 1537
ground: "Land"
tracks: 2
track_length: 656
los_blockers: 0
los_blocker_area: 0
removables: 0
removables_cost: 0
mechanics: 1
---

# Infernal

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Mountain/cave
> **Tracks** 2 · **Length** 656 units (a red bloon needs 26s)
> **Water** yes, 1,537 units² (≈ 39×39 square)
> **Line-of-sight blockers** none
> **Removables** none
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Infernal.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 656, 656 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
