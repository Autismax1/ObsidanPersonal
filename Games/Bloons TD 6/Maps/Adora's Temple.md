---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Grass"
water: true
water_area: 2771
ground: "Land"
tracks: 4
track_length: 1263
los_blockers: 3
los_blocker_area: 17205
removables: 0
removables_cost: 0
mechanics: 3
---

# Adora's Temple

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Grass
> **Tracks** 4 · **Length** 1,153–1,263 units (a red bloon needs 46s–51s)
> **Water** yes, 2,771 units² (≈ 53×53 square)
> **Line-of-sight blockers** 3, 17,205 units²
> **Removables** none
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Adora's Temple.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 1,153, 1,153, 1,263, 1,263 units, off-screen part included
- Bosses use a separate route

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Rounds alternate between sets of entrances.
- Bosses take their own route.
- Map-specific code the data can't describe: AdoraSunGodDarkMapTrigger.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
