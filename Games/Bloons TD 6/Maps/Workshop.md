---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "City"
water: false
water_area: 0
ground: "Land"
tracks: 1
track_length: 988
los_blockers: 17
los_blocker_area: 23339
removables: 0
removables_cost: 0
mechanics: 5
---

# Workshop

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** City
> **Tracks** 1 · **Length** 442–988 units (a red bloon needs 18s–40s)
> **Water** no
> **Line-of-sight blockers** 17, 23,339 units²
> **Removables** none
> **Special mechanics** 5 (below)
%% col-break:40 %%
![[BTD6 Workshop.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 16 routes, 442–988 units, off-screen part included
- MOAB-class bloons use a separate route
- 5 track section(s) only open during the game

## Removable objects

None.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- MOAB-class bloons take their own route.
- 5 track section(s) start closed and open during the game.
- Track extensions: active for 20s; cost $100 per 15 rounds played, +$150 per use.
- Reverse motor: runs bloons backwards for 30s; cost $50 per 10 rounds played, +$50 per use.
- Map-specific code the data can't describe: ReverseModeTrigger.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
