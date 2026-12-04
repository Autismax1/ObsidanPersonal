---
tags:
  - brotato/mechanic
  - brotato/enemy
  - brotato/dlc/abyssal-terrors
  - brotato/dlc/primal-dread
---
# Enemy Variants

[[Brotato]] › Enemy Variants · details: [[Cursed Enemies]] · [[Evolved Enemies]] · every enemy's numbers: [[Enemies]]

> [!summary] At a glance
> - **Cursed** needs curse ([[Curse]], Abyssal Terrors). **Meca / mutant** need evolution ([[Evolution]], Primal Dread). Both rolls happen on every spawn, independently.
> - An enemy can be **cursed and meca** or **cursed and mutant**, never meca and mutant.
> - **Cursed + evolved = cursed stats only.** The curse boost goes first and blocks the evolution boost. The enemy still keeps both labels: both outlines, **+66% materials**, meca parts / mutation fruit, and every on-kill item of both.
> - Evolved elites and bosses lose their early-wave HP and damage cut, so they're much tankier than the normal ones.

^glance

## How each variant happens
%% col-start %%
%% col-break:25,b:blue-soft,sb:1,bc:blue %%
**Normal**
Any enemy that fails both rolls.
Loot aliens are always normal.
%% col-break:25,b:pink-soft,sb:1,bc:pink %%
**Cursed**
Chance `50%·(1 − 1/(1 + curse/50))` per player, averaged ([[Cursed Enemies#Chance per spawn]]).
Never: bosses, elites, loot aliens, and enemies marked as not cursable (see the *Can be cursed* column in [[Enemies]]).
%% col-break:25,b:orange-soft,sb:1,bc:orange %%
**Meca**
Chance `50%·(1 − 1/(1 + |evo|/50))` per player, averaged ([[Evolved Enemies#Chance per normal enemy]]). The side is drawn by meca vs mutant evolution weight.
Never: loot aliens.
%% col-break:25,b:purple-soft,sb:1,bc:purple %%
**Mutant**
Same roll as meca, other side. Solo you only get your own side; [[Mad Scientist]] (dual evolution) gets both.
Never: loot aliens.
%% col-end %%

- Both chances rise in endless.
- Enemies spawned by a meca or mutant enemy are the same side, with no roll. They can still be cursed by their own curse roll.
- **Cursed and evolved at once:** the two rolls don't affect each other, so the chance is `curse chance × evolution chance`. At 50 curse and 50 evolution: `25% × 25%` ≈ 6% of normal enemies.

## Stats by strength
Strength = your curse for cursed (HP uses the **whole team's** curse, the chance uses each player's), and the average |evolution| of that side's players for meca and mutant. Chance is before endless and the [[Evolved Enemies|enemy evolution chance]] stat.

| Strength | Chance | Cursed HP / dmg / speed | Meca HP / dmg / speed | Mutant HP / dmg / speed |
|---|---|---|---|---|
| 5 | 4.5% | `+160%` / `+25%` / `+15%` | `+60%` / `+30%` / `+9%` | `+37%` / `+17%` / `+9%` |
| 10 | 8.3% | `+170%` / `+25%` / `+15%` | `+70%` / `+33%` / `+11%` | `+49%` / `+19%` / `+11%` |
| 25 | 16.7% | `+200%` / `+25%` / `+15%` | `+100%` / `+37%` / `+15%` | `+85%` / `+25%` / `+15%` |
| 50 | 25% | `+250%` / `+25%` / `+15%` | `+150%` / `+43%` / `+19%` | `+145%` / `+36%` / `+19%` |
| 75 | 30% | `+300%` / `+25%` / `+15%` | `+200%` / `+47%` / `+22%` | `+205%` / `+47%` / `+22%` |
| 100 | 33.3% | `+350%` / `+25%` / `+15%` | `+250%` / `+50%` / `+25%` | `+265%` / `+58%` / `+25%` |
| 150 | 37.5% | `+450%` / `+25%` / `+15%` | `+350%` / `+50%` / `+25%` | `+385%` / `+80%` / `+25%` |
| 300 | 42.9% | `+750%` / `+25%` / `+15%` | `+650%` / `+50%` / `+25%` | `+745%` / `+80%` / `+25%` |

- Formulas: [[Cursed Enemies#Stats]], [[Evolved Enemies#Stats]]. HP stops growing at 300, meca damage and all speed at 100, mutant damage at 150.
- **Cursed** always has more HP at equal strength. Meca hits harder from 2 strength on, mutant from 26.
- All variants: `+33%` materials. Damage applies to contact hits and projectiles alike. Armor isn't changed.
- The percent multiplies the enemy's normal value (after wave growth, danger, endless). Example values per enemy: [[Enemies]].

## Cursed and evolved at once
Each spawn runs the curse roll first, then the evolution roll (fixed order in the game's scene behaviours). A boosted enemy refuses any further boost, so:

%% col-start %%
%% col-break:50,b:pink-soft,sb:1,bc:pink %%
**From the curse**
- HP, damage and speed: **only the curse boost**. The meca or mutant boost is skipped completely, even when it would be stronger (e.g. damage at high evolution).
- Pink outline, `+33%` materials.
- [[Black Flag]] material on kill.
%% col-break:50,b:orange-soft,sb:1,bc:orange %%
**From the evolution (still added)**
- Meca or mutant label and outline, its meca / mutant skin if the enemy has one, `+33%` materials → **`+66%` total**.
- Meca drops [[Evolution Drops#Meca parts|meca parts]], mutant drops [[Evolution Drops#Mutation fruit|mutation fruit]], no [[Evolution Drops#Meca and mutant fruit|meca / mutant fruit]].
- [[Flare]], [[Eldritch Figurine]], [[Jamming Backpack]], [[Exothermic Reaction]] all trigger.
%% col-end %%

- Example at wave 20, curse 50 and evolution 50: a [[Bruiser]] has 229 HP normal, 573 meca, 802 cursed, and **802** cursed + meca.
- Checked in the code only.

## Evolved elites and bosses
- **Elites are never cursed**, **bosses are never cursed**. So the cursed + evolved combo only exists on regular enemies.
- **Elites in the Jungle** (Primal Dread zone) are swapped for a meca or mutant version at `4×` the evolution chance (max 100%) and never evolve otherwise. **Elites in the Crash Zone and Abyss** have no such version: they roll the normal evolution chance and keep their normal look under the outline.
- In the Jungle, [[Spinosaurus]] and [[Quetzalcoatlus]] have no normal version: they only appear when the elite evolution roll succeeds. [[Therizinosaurus]] has no evolved version, so it never evolves.
- **Bosses** are always evolved past `±30` team evolution (sum of all players), otherwise the normal chance.
- **Evolved elites and bosses lose their early-wave cut.** Normally an elite gets `×0.5` HP up to wave 8, `×0.75` HP and `−25%` damage on waves 9–12, and the final boss `×0.9` HP on Danger 0 outside the Crash Zone. The evolution boost recalculates HP and damage from the full value, so none of these cuts apply. It also replaces the extra HP and damage from "stronger elites on kill" effects.
  - Wave 11 elite at 50 evolution: normal **5,626** HP, meca **18,753** (`3.3×` the normal one, not `2.5×`).
- Checked in the code only.

## Other differences
- **No buffs on variants:** a Buffer can't boost a cursed, meca or mutant enemy (variants are marked as not boostable until they die).
- **[[Sailor]]'s bonus damage against cursed enemies** (`+200%` with naval weapons) also works on meca and mutant enemies: their code reads the same effect. On a cursed + evolved enemy it counts **twice** (`+400%`). Checked in the code only.

| Effect | Cursed | Meca | Mutant |
|---|---|---|---|
| [[Black Flag]]: material on cursed kill | ✓ | – | – |
| [[Sailor]]: bonus damage vs cursed (naval) | ✓ | ✓ | ✓ |
| [[Flare]]: material on evolved kill | – | ✓ | ✓ |
| [[Exothermic Reaction]]: explode on evolved death | – | ✓ | ✓ |
| [[Eldritch Figurine]]: heal on mutant kill | – | – | ✓ |
| [[Jamming Backpack]]: slow meca on hit | – | ✓ | – |
| `+33%` materials | ✓ | ✓ | ✓ |
| Meca parts / mutation fruit | – | parts | fruit |
