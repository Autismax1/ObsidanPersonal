---
tags:
  - btd6/map
  - btd6/map/expert
difficulty: "Expert"
difficulty_rank: 4
theme: "Dark grass"
water: true
water_area: 5244
ground: "Land"
tracks: 6
track_length: 411
los_blockers: 4
los_blocker_area: 10805
removables: 1
removables_cost: 1000
mechanics: 3
---

# Bloody Puddles

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Expert** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Expert · **Theme** Dark grass
> **Tracks** 6 · **Length** 408–411 units (a red bloon needs 16s–16s)
> **Water** yes, 5,244 units² (≈ 72×72 square)
> **Line-of-sight blockers** 4, 10,805 units²
> **Removables** 1, $1,000 to clear all
> **Special mechanics** 3 (below)
%% col-break:40 %%
![[BTD6 Bloody Puddles.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **6** entrance(s) at the start; route lengths: 408, 408, 409, 410, 411, 411 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Fake Haha | 1 | $1,000 |  |
| Helicopter | 1 | $500 | appears later |
| Jeep | 1 | $500 | appears later |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Rounds alternate between sets of entrances.
- Bosses take their own route.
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
