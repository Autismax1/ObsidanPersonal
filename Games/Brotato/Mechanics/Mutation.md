---
tags:
  - brotato/mechanic
  - brotato/dlc/primal-dread
---
# Mutation

[[Brotato]] › [[Evolution]] › Mutation · flowchart: [[Evolution Flow.canvas|Evolution Flow]]

> [!summary] At a glance
> - Needs **evolution < 0** (dual evolution: anything but 0), otherwise the fruit does nothing. One mutation per mutation fruit, at **wave end**.
> - Picks a **uniformly random item** (your character counts, weapons never).
> - Coin flip: **delete a downside** of that item, or **copy a good effect** into the Tumor.
> - Copies scale with evolution: `0.1 + 0.9·√(|evo|/130)`. The Tumor always gets `−1` evolution.
> - Pets and structures are copyable only at scale ≥ `0.7` (about `−58` evolution).

^glance

## When it happens
- Picking up a [[Evolution Drops#Mutation fruit|mutation fruit]] adds one pending mutation (not for meca-only characters).
- [[Variant]] also mutates at wave end automatically, and can mutate items as you buy them.

## Step 1: pick the item
- Never picked: cursed or meca items, the Tumor, Axolotl, Builder turrets, Evolved Leap.

## Step 2: better-tier roll (optional)
- Only with **Wildfire Mutation** (25%, legendary, max 1) or **Chimera Cells**.
- The item is replaced by a random item **one tier higher**, preferring one that shares a tag.
- The new item then goes through step 3.
- Never for characters, mutant items or legendaries.

## Step 3: remove or copy
The game builds two lists:
- **Removable:** negative effects on the picked item. Characters have none.
- **Copyable:** positive effects on **all** your items, including your character, but not the Tumor. Cursed items count too: a copy takes the effect's current value, curse boost included, before scaling down.

If both lists have entries, it flips a **coin**:
- **Remove:** one random downside is deleted and the item becomes mutant.
- **Copy:** one random good effect is copied, scaled down, and **added to the Tumor**. The picked item stays as it was.

### What counts as copyable
Not only plain stats. Any **positive** effect with a stat behind it qualifies, for example:
- weapon class bonuses ([[Brawler]]: unarmed +50% attack speed)
- "+X% gains of a stat"
- "+X stat for every Y", stat per wave or per level
- explosion and burn effects

Each character note lists exactly which of its effects can be copied.

### Never copyable
- **negative** effects, and effects the tooltip hides ([[Hidden Effects]])
- effects without a stat behind them (e.g. [[Romantic]]'s "melee weapons +50 range")
- price, reroll and shop effects (e.g. Coupon), starting items and weapons, mutation fruit chance
- on/off effects (e.g. dual evolution, meca only), multiply or convert effects, Builder effects
- stats already at their cap, chances already at 100%
- some strong effects also need scale 0.7: HP regen bonus, mutate-on-equip, better-tier mutation, projectiles on death, dig sites and a few others

## Copy strength
```
scale = 0.1 + 0.9 × √( min(|evolution|, 130) / 130 )
copied = ceil(source value × scale)
```
| \|evolution\| | 5 | 10 | 15 | 30 | 63 | 130+ |
|---|---|---|---|---|---|---|
| scale | 0.28 | 0.35 | 0.41 | 0.53 | 0.73 | 1.0 |
| +15 dodge copies as | +5 | +6 | +7 | +8 | +11 | +15 |

- Example: [[Brawler]]'s +15 dodge at −12 evolution gives the Tumor +6 dodge.

## Step 4: the Tumor grows
- Mutation counter +1.
- The copied effect, if any. Same-type effects merge into one line.

## How copies merge
From `dlc_2_data.gd` `add_effect_to_tumor_effects`:
- **Plain values** (stats, %): added.
- **"Deal damage when …"** ([[Lucky]], [[Baby Elephant]], [[Cyberball]], [[Riposte]]): damage % **and** chance are added. Copying never stops, so past `100%` chance every copy adds damage: [[Tumor copies of chance damage stack without a cap]]. [[Lich]]'s heal damage can't be copied.
- **Explosions:** merged by expected damage (`chance × damage`). Chance is capped at `100%`, the rest goes into damage. Death and consumable explosions stop being copied once your total chance is `100%`; only explode-on-hit damage is scaled by copy strength.
- **Chance effects that saturate** (e.g. heal on kill or pickup, gold on crit kill, extra crate items): stop being copied once maxed.
- **Copied at full value, ignoring copy strength:** [[Will O The Wisp]]'s burning kill stat, [[Poacher]]'s zone kill stat and [[Builder]]'s material conversion. All three need copy strength 0.7 (about −58 evolution) to be copied at all.
- **Never copied:** price effects (items, weapons, rerolls), Hourglass, steals, weapon slots from upgrades and other one-off shop effects.
