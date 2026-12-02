---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Dark grass"
water: true
water_area: 2422
ground: "Land"
tracks: 1
track_length: 714
los_blockers: 14
los_blocker_area: 35292
removables: 0
removables_cost: 0
mechanics: 5
---

# Ancient Portal

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Dark grass
> **Tracks** 1 · **Length** 588–714 units (a red bloon needs 24s–29s)
> **Water** yes, 2,422 units² (≈ 49×49 square)
> **Line-of-sight blockers** 14, 35,292 units²
> **Removables** none
> **Special mechanics** 5 (below)
%% col-break:40 %%
![[BTD6 Ancient Portal.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **1** entrance(s) at the start; route lengths: 588, 714 units, off-screen part included
- Bosses use a separate route
- 2 track section(s) only open during the game

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Realign Portal | | free, comes back after use | |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- 2 track section(s) start closed and open during the game.
- Buff zones (heroes): +1 damage, +2 pierce, +30% range, ability recharge ×1.25, attack cooldown ×0.7, camo detection, damage type Normal, hero XP ×1.25.
- The map attacks bloons itself: 50 damage, +3 damage per round, stuns for 9s.
- Has objects you click to trigger them (cooldowns in the data: 10s).

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
