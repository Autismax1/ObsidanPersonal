---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Water"
water: true
water_area: 
ground: "Water"
tracks: 2
track_length: 1003
los_blockers: 17
los_blocker_area: 6269
removables: 8
removables_cost: 4000
mechanics: 5
---

# Polyphemus

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Water
> **Tracks** 2 · **Length** 1,003 units (a red bloon needs 40s)
> **Water** yes, the default ground is water (19,276 units² of land areas)
> **Line-of-sight blockers** 17, 6,269 units²
> **Removables** 8, $4,000 to clear all
> **Special mechanics** 5 (below)
%% col-break:40 %%
![[BTD6 Polyphemus.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 1,003, 1,003 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Trees | 8 | $500 |  |
| Trees | 1 | $1,000 | appears later |
| Eye Closed Cover | | $0, +$500 every 10 rounds from round 16, comes back after use | |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Buff zones (all towers): attack cooldown ×0.85, camo detection, price −15%.
- Towers in one area are switched off at times.
- Placement areas change after rounds 6.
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
