---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Dirt"
water: true
water_area: 7224
ground: "Land"
tracks: 2
track_length: 765
los_blockers: 15
los_blocker_area: 22905
removables: 4
removables_cost: 2000
mechanics: 2
---

# Bazaar

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Dirt
> **Tracks** 2 · **Length** 743–765 units (a red bloon needs 30s–31s)
> **Water** yes, 7,224 units² (≈ 85×85 square)
> **Line-of-sight blockers** 15, 22,905 units²
> **Removables** 4, $2,000 to clear all
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Bazaar.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 743, 765 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Palm Trees | 4 | $500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 2 routes every round.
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
