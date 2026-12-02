---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Water"
water: true
water_area: 1896
ground: "Land"
tracks: 4
track_length: 396
los_blockers: 1
los_blocker_area: 369
removables: 1
removables_cost: 1000
mechanics: 6
---

# Ship Capture

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Water
> **Tracks** 4 · **Length** 334–396 units (a red bloon needs 13s–16s)
> **Water** yes, 1,896 units² (≈ 44×44 square)
> **Line-of-sight blockers** 1, 369 units²
> **Removables** 1, $1,000 to clear all
> **Special mechanics** 6 (below)
%% col-break:40 %%
![[BTD6 Ship Capture.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 334, 334, 396, 396 units, off-screen part included
- Bosses use a separate route
- 1 track section(s) only open during the game

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Area Land | 1 | $1,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bloons are split between paths as they spawn.
- Bosses take their own route.
- 1 track section(s) start closed and open during the game.
- Bloons can't be hit on parts of the track (10 track points, e.g. tunnels or covers).
- Removing some objects changes the map (new placement areas or track).
- Map-specific code the data can't describe: ShipCaptureController.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
