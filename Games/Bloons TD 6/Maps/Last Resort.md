---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Snow"
water: true
water_area: 0
ground: "Land"
tracks: 4
track_length: 1135
los_blockers: 6
los_blocker_area: 9995
removables: 1
removables_cost: 1000
mechanics: 4
---

# Last Resort

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Snow
> **Tracks** 4 · **Length** 424–1,135 units (a red bloon needs 17s–45s)
> **Water** yes, but only under obstacles or removables, or added later in the game
> **Line-of-sight blockers** 6, 9,995 units²
> **Removables** 1, $1,000 to clear all
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Last Resort.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 424, 565, 748, 1,135 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Water | 1 | $1,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons switch between 4 routes every round.
- Bosses take their own route.
- Bloons move ×1.15 / ×1.25 / ×1.4 / ×1.8 speed on parts of the track.
- Removing some objects changes the map (new placement areas or track).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
