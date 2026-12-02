---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "City"
water: true
water_area: 245
ground: "Land"
tracks: 4
track_length: 773
los_blockers: 7
los_blocker_area: 119095
removables: 0
removables_cost: 0
mechanics: 6
---

# Castle Revenge

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** City
> **Tracks** 4 · **Length** 667–773 units (a red bloon needs 27s–31s)
> **Water** yes, 245 units² (≈ 16×16 square)
> **Line-of-sight blockers** 7, 119,095 units²
> **Removables** none
> **Special mechanics** 6 (below)
%% col-break:40 %%
![[BTD6 Castle Revenge.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **4** entrance(s) at the start; route lengths: 667, 698, 740, 773 units, off-screen part included
- Bosses use a separate route
- MOAB-class bloons use a separate route
- 6 track section(s) only open during the game

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Activate Pressure Valve | | $500, comes back after use | |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
- Bosses take their own route.
- 6 track section(s) start closed and open during the game.
- Bloons can't be hit on parts of the track (126 track points, e.g. tunnels or covers).
- Bloons move ×2 / ×3 speed on parts of the track.
- The map attacks bloons itself: stops bloons for 1s.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
