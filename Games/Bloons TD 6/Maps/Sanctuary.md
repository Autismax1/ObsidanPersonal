---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Mountain/cave"
water: true
water_area: 323
ground: "Land"
tracks: 2
track_length: 450
los_blockers: 0
los_blocker_area: 0
removables: 0
removables_cost: 0
mechanics: 2
---

# Sanctuary

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Mountain/cave
> **Tracks** 2 · **Length** 340–450 units (a red bloon needs 14s–18s)
> **Water** yes, 323 units² (≈ 18×18 square)
> **Line-of-sight blockers** none
> **Removables** none
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Sanctuary.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 340, 340, 450, 450 units, off-screen part included
- Bosses use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- 8 platforms move at the start of rounds, carrying the towers on them.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
