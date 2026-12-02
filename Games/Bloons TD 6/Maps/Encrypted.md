---
tags:
  - btd6/map
  - btd6/map/intermediate
difficulty: "Intermediate"
difficulty_rank: 2
theme: "Dark grass"
water: true
water_area: 1184
ground: "Land"
tracks: 2
track_length: 1003
los_blockers: 9
los_blocker_area: 11068
removables: 4
removables_cost: 1000
mechanics: 4
---

# Encrypted

[[Bloons TD 6]] › [[BTD6 Maps|Maps]] · **Intermediate** · game data v57.4

%% col-start %%
%% col-break:60 %%
> [!summary] At a glance
> **Difficulty** Intermediate · **Theme** Dark grass
> **Tracks** 2 · **Length** 1,003 units (a red bloon needs 40s)
> **Water** yes, 1,184 units² (≈ 34×34 square)
> **Line-of-sight blockers** 9, 11,068 units²
> **Removables** 4, $1,000 to clear all
> **Special mechanics** 4 (below)
%% col-break:40 %%
![[BTD6 Encrypted.png|320]]
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Track

- **2** entrance(s) at the start; route lengths: 1,003, 1,003 units, off-screen part included
- Bosses use a separate route

## Removable objects

| Object | Count | Cost each | Note |
|---|---|---|---|
| Primary | 1 | $250 |  |
| Military | 1 | $250 |  |
| Magic | 1 | $250 |  |
| Support | 1 | $250 |  |

Base prices as stored in the map; not checked whether difficulty changes them.
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Special mechanics

- Bosses take their own route.
- Removing some objects changes the map (new placement areas or track).
- The map can place its own units: Spooky Creature.
- Map-specific code the data can't describe: EncryptedTrigger.

Read from the map's scripted events in the scene data; what triggers each one is only shown where the data says it plainly.
%% col-end %%

## Setups for this map

```dataview
TABLE WITHOUT ID file.link AS "Setup", mode AS "Mode", version AS "Version", hero AS "Hero", towers AS "Towers"
FROM "Games/Bloons TD 6/Setups"
WHERE contains(maps, this.file.link)
SORT version DESC
```
