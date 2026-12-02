---
tags:
  - btd6/map
  - btd6/map/expert
aliases:
  - "#Ouch"
difficulty: "Expert"
difficulty_rank: 4
theme: "City"
water: true
water_area: 2569
ground: "Land"
tracks: 4
track_length: 580
los_blockers: 0
los_blocker_area: 0
removables: 1
removables_cost: 1000
mechanics: 1
---

# #Ouch

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** City
> **Tracks** 4 · **Length** 500–580 units (a red bloon needs 20s–23s)
> **Water** yes, 2,569 units² (≈ 51×51 square)
> **Line-of-sight blockers** none
> **Removables** 1, $1,000 to clear all
> **Special mechanics** 1 (below)
%% col-break:40 %%
![[BTD6 Ouch.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 500, 502, 576, 580 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Puddle | 1 | $1,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
