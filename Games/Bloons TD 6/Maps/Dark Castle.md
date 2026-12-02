---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Dark grass"
water: true
water_area: 16767
ground: "Land"
tracks: 4
track_length: 537
los_blockers: 6
los_blocker_area: 53852
removables: 4
removables_cost: 4000
mechanics: 3
---

# Dark Castle

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Dark grass
> **Tracks** 4 · **Length** 503–537 units (a red bloon needs 20s–21s)
> **Water** yes, 16,767 units² (≈ 129×129 square)
> **Line-of-sight blockers** 6, 53,852 units²
> **Removables** 4, $4,000 to clear all
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Dark Castle.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 503, 503, 535, 537 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Rock | 4 | $1,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Bloons can't be hit on parts of the track (18 track points, e.g. tunnels or covers).
- 2 exits.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
