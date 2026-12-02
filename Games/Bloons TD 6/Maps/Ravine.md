---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Dark grass"
water: true
water_area: 4011
ground: "Land"
tracks: 2
track_length: 503
los_blockers: 20
los_blocker_area: 25144
removables: 0
removables_cost: 0
mechanics: 4
---

# Ravine

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Dark grass
> **Tracks** 2 · **Length** 334–503 units (a red bloon needs 13s–20s)
> **Water** yes, 4,011 units² (≈ 63×63 square)
> **Line-of-sight blockers** 20, 25,144 units²
> **Removables** none
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Ravine.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 334, 370, 458, 503 units, off-screen part included

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.
- Rounds alternate between sets of entrances.
- The map attacks bloons itself: 3 damage.
- Has objects you click to trigger them.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
