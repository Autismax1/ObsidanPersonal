---
tags:
  - brotato/mechanic
---
# Endless

[[Brotato]] › Endless · tips: [[Banned level-ups return from wave 20]], [[Keep curse low for endless]]

> [!summary] At a glance
> - Everything scales with the **endless factor** `f`, which is `0` until wave 20 and grows fast: about `1` at wave 30, `6` at wave 40, `23` at wave 50.
> - Enemies get `×(1 + 2.25f)` HP and `×(1 + f)` damage. Your **Curse** stat makes both grow faster.
> - Drops get rarer, harvesting shrinks each wave, iframes get shorter from wave 30, and character level-up bans stop applying from wave 20.

^glance

From the game code (public build). `n = wave − 20`.

## Endless factor
```
f = n·(n+1)/2 / 100 × (2 + max(0, (wave − 35) × 0.2))
```

| Wave | `f` | Enemy HP | Enemy damage | Enemy speed | Prices | Drop chance | Your iframes |
|---|---|---|---|---|---|---|---|
| 22 | 0.06 | ×1.14 | ×1.06 | ×1 | ×1.01 | ÷1.06 | normal |
| 25 | 0.3 | ×1.7 | ×1.3 | ×1.02 | ×1.06 | ÷1.3 | normal |
| 30 | 1.1 | ×3.5 | ×2.1 | ×1.08 | ×1.22 | ÷2.1 | ÷1.1 |
| 35 | 2.4 | ×6.4 | ×3.4 | ×1.18 | ×1.48 | ÷3.4 | ÷2.4 |
| 40 | 6.3 | ×15 | ×7.3 | ×1.47 | ×2.26 | ÷7.3 | ÷6.3 |
| 45 | 13 | ×30 | ×14 | ×1.98 | ×3.6 | ÷14 | ÷13 |
| 50 | 23 | ×53 | ×24 | ×2.74 | ×5.7 | ÷24 | ÷23 |

Enemy values are on top of danger level and accessibility settings, with Curse `0`.

## Enemies
- **HP:** `×(1 + 2.25f × (1 + √curse / 10))`. **Damage:** `×(1 + f × (1 + √curse / 25))`. **Speed:** `×(1 + min(1.75, f / 13.33))`, so at most `×2.75`.
- **Curse:** your average Curse stat (negative counts as 0) speeds up the HP and damage scaling. Curse 25: HP scaling `×1.5`, damage scaling `×1.2`. See [[Keep curse low for endless]].
- **Extra elites:** elite waves get `ceil((wave − 20) / 10)` extra elites.
- **Evolved and cursed enemies** are more likely: their chance is `×(1 + f/2)` ([[Evolved Enemies]], [[Cursed Enemies]]).
- **Charm** chance is `÷ max(1, f/2)`.
- **Current-HP damage** (e.g. [[Giant Belt]] crits) is `÷ max(1, 0.2f)`: only from about wave 39.

## You
- **Iframes** after a hit: normally `0.2–0.4s`, divided by `f` once `f > 1` (wave 30+). At wave 40 they're only `0.03–0.06s`.
- **Harvesting** no longer grows: it **loses 20%** (rounded up) every wave instead.
- **Level-up bans** of your character stop applying from the wave-20 level-ups: [[Banned level-ups return from wave 20]].

## Keeping up
To keep the same time to kill, your damage has to grow as fast as enemy HP. The endless factor alone gives:

| Wave | Enemy HP | Enemy damage | HP vs previous wave | Damage vs previous wave |
|---|---|---|---|---|
| 23 | ×1.3 | ×1.1 | +12% | +6% |
| 25 | ×1.7 | ×1.3 | +16% | +8% |
| 30 | ×3.5 | ×2.1 | +15% | +11% |
| 35 | ×6.4 | ×3.4 | +12% | +10% |
| 38 | ×11 | ×5.4 | +19% | +17% |
| 40 | ×15 | ×7.3 | +17% | +16% |
| 45 | ×30 | ×14 | +14% | +13% |
| 50 | ×53 | ×24 | +11% | +11% |
| 60 | ×130 | ×58 | +8% | +8% |

The jump at wave 36+ comes from the extra multiplier `(wave − 35) × 0.2`.

What still grows on your side:
- Stats from per-wave items and level-ups.
- **Meca:** meca parts still drop at `2.5%` per meca kill with pity, not reduced by the endless factor, and meca damage has no cap ([[Meca#Meca power]]).
- Shop items, at `×(1 + f/5)` prices with shrinking harvesting.

What shrinks: harvesting `−20%` per wave, consumable drops `÷(1 + f)`, iframes from wave 30, mutation fruit from wave 30. Curse makes enemy growth faster: [[Keep curse low for endless]].

## Shop and drops
- **Prices** `×(1 + f/5)`, reroll steps `×√(1 + f)` ([[Prices and Rerolls]]).
- [[Piggy Bank]] and [[Crown]] no longer appear in the shop. Piggy Bank's gold at wave start stops.
- **Consumables** (fruit and crates) drop `÷(1 + f)` as often ([[Materials and Crates]]).
- **Loot aliens** no longer drop a guaranteed crate: their crate gets the same falloff as other crates ([[Kill loot aliens after trees]]).
- **Bosses** drop a normal crate instead of a legendary one.
- **Meca parts** keep their normal drop chance.
- **Mutation fruit:** from wave 30, `−1%` drop chance every 10 waves, down to `1%` ([[Evolution Drops]]).
