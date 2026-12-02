---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: false
water_area: 0
ground: "Land"
tracks: 2
track_length: 645
los_blockers: 13
los_blocker_area: 62449
removables: 2
removables_cost: 500
mechanics: 5
---

# Midnight Mansion

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 2 · **Length** 645 units (a red bloon needs 26s)
> **Water** no
> **Line-of-sight blockers** 13, 62,449 units²
> **Removables** 2, $500 to clear all
> **Special mechanics** 5 (below)
%% col-break:40 %%
![[BTD6 Midnight Mansion.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 645, 645 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Left | 1 | $250 |  |
| Right | 1 | $250 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Bloons can't be hit on parts of the track (15 track points, e.g. tunnels or covers).
- Bloons move ×5 / ×10 speed on parts of the track.
- 3 exits.
- Some placement areas switch on and off between rounds (every 2 rounds).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
