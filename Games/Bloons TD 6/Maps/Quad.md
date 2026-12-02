---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "City"
water: true
water_area: 2914
ground: "Land"
tracks: 4
track_length: 712
los_blockers: 4
los_blocker_area: 13876
removables: 4
removables_cost: 6000
mechanics: 2
---

# Quad

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** City
> **Tracks** 4 · **Length** 675–712 units (a red bloon needs 27s–28s)
> **Water** yes, 2,914 units² (≈ 54×54 square)
> **Line-of-sight blockers** 4, 13,876 units²
> **Removables** 4, $6,000 to clear all
> **Special mechanics** 2 (below)
%% col-break:40 %%
![[BTD6 Quad.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 675, 690, 702, 712 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Quad Garden | 4 | $1,500 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Bloons can't be hit on parts of the track (46 track points, e.g. tunnels or covers).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
