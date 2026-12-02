---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Water"
water: true
water_area: 
ground: "Water"
tracks: 6
track_length: 531
los_blockers: 0
los_blocker_area: 0
removables: 0
removables_cost: 0
mechanics: 3
---

# Erosion

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Water
> **Tracks** 6 · **Length** 321–531 units (a red bloon needs 13s–21s)
> **Water** yes, the default ground is water (72,912 units² of land areas)
> **Line-of-sight blockers** none
> **Removables** none
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Erosion.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **6** entrance(s) at the start; route lengths: 321, 380, 381, 400, 496, 531 units, off-screen part included
- Bosses use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 6 routes every 18 rounds.
- Bosses take their own route.
- Placement areas change after rounds 18, 36, 54, 72, 90.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
