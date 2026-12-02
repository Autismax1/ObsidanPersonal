---
tags:
  - btd6/map
  - btd6/map/advanced
difficulty: "Advanced"
difficulty_rank: 3
theme: "Dark grass"
water: false
water_area: 0
ground: "Land"
tracks: 8
track_length: 684
los_blockers: 4
los_blocker_area: 11842
removables: 1
removables_cost: 2000
mechanics: 4
---

# X Factor

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Advanced** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Advanced · **Theme** Dark grass
> **Tracks** 8 · **Length** 478–684 units (a red bloon needs 19s–27s)
> **Water** no
> **Line-of-sight blockers** 4, 11,842 units²
> **Removables** 1, $2,000 to clear all
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 X Factor.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **8** entrance(s) at the start; route lengths: 8 routes, 478–684 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Object | 1 | $2,000 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Rounds alternate between sets of entrances.
- Bosses take their own route.
- Bloons can't be hit on parts of the track (64 track points, e.g. tunnels or covers).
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
