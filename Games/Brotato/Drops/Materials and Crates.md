---
tags:
  - brotato/drops
---
# Materials and Crates

[[Brotato]] › Drops · related: [[Evolution Drops]]

> [!summary] At a glance
> - Materials: `100%` in waves `1–4`, then `1 − 1.5%·wave` from wave `5` (floor `50%`). Horde waves `×0.65`.
> - Crate chance is divided by `1 + crates already dropped this wave`.
> - Luck counts **added up across players** in co-op.

^glance

## Materials
- Wave 10: 85%. Wave 20: 70%.
- Elites and bosses always drop.
- Meca, mutant and cursed enemies give **+33% material value**. See [[Evolved Enemies]], [[Cursed Enemies]].

## Bonus materials
- Materials still on the ground when the wave ends go into a **bag** (shown next to your HP) instead of being lost.
- Next wave, every material that drops is doubled from the bag until it's empty: `value + min(value, bag)`. Each material gives `1` XP per value, so the XP comes back too.
- Leaving materials only delays them by a wave. Prices rise meanwhile ([[Spend gold every wave, especially in endless]]).
- [[Builder]] turns every `5` bonus materials into `+1` Structure range and `+1` Structure attack speed, so for Builder, materials left at wave end also give stats.

## Consumables
Every kill first rolls for a consumable:
```
consumable = enemy base chance × (1 + luck)
```
- Most enemies: 1%. Trees: 100%. Elites and bosses: always.
- In endless this is divided by `(1 + endless factor)`.
- If no consumable drops, fruit-drop effects (Fruit Basket etc.) get their own roll.

## Crates
If a consumable drops, it becomes a crate with:
```
crate = enemy crate chance × (1 + luck) × (1 + crate %) / (1 + crates dropped this wave)
```
- The second crate this wave is half as likely, the third a third.
- Trees: 20% crate before the falloff.
- Bosses and elites drop a **legendary crate** (before endless): elites are bosses in the code.
- Dig sites can dig up crates, with their own falloff.

## Fruit
- Poisoned fruit effects can swap a normal fruit for poisoned fruit.
- Evolution consumables have their own rolls: [[Evolution Drops]].
