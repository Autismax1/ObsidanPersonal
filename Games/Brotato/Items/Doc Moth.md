---
tags:
  - brotato/item
  - brotato/item/tier-2
  - brotato/base-game
tier: 2
price: 55
max: 4
item_tags:
  - Hp regeneration
  - Lifesteal
  - Pet
dlc: Base game
in_shop: true
favoured_by:
  - "[[Beast Master]]"
  - "[[Bull]]"
  - "[[Doctor]]"
  - "[[Lich]]"
  - "[[Masochist]]"
  - "[[Pacifist]]"
  - "[[Sick]]"
  - "[[Vampire]]"
never_offered_to:
  - "[[Droid]]"
  - "[[Druid]]"
  - "[[Golem]]"
  - "[[Wounded]]"
---

# Doc Moth

[[Brotato]] › [[Items]] · **Tier 2** · Base game

%% col-start %%
%% col-break:40,b:blue-soft,sb:1,bc:blue %%
**Shop**
**Price** `55` base, grows with the wave ([[Prices and Rerolls#Item price|formula]]) · **Max** `4` ([[Item Caps]])
**Tags** [[Wanted Tags#Hp regeneration|Hp regeneration]], [[Wanted Tags#Lifesteal|Lifesteal]], [[Wanted Tags#Pet|Pet]]
%% col-break:30,b:green-soft,sb:1,bc:green %%
**Shows up more often for** [[Beast Master]], [[Bull]], [[Doctor]], [[Lich]], [[Masochist]], [[Pacifist]], [[Sick]], [[Vampire]]
%% col-break:30,b:red-soft,sb:1,bc:red %%
**Never offered to** [[Droid]], [[Druid]], [[Golem]], [[Wounded]] (until endless)
%% col-end %%

## Effects
| Effect | [[Curse#Curse strength\|Cursed]] (worst → best) | [[Mutation#Step 3: remove or copy\|Mutation]] ([[Mutation#Copy strength\|copies scaled down]]) |
|---|---|---|
| Pet: Doc Moth | boost zone `×1.10 → ×2.10 bigger` | – |
| Curse stat | added `+2 → 5` | |

## How it works
- Creates a zone. **While you stand in it:** HP regeneration heals twice as much (while below full HP), and every lifesteal proc heals 2 HP instead of 1. See [[Healing]].
- Zone size ×1 (×1.10 → ×2.10 when cursed).
- **Overlapping zones (up to 4 moths):**
  - **HP regen stacks:** each zone adds `+100%`, so regen is `×2` in one zone, `×3` in two, `×5` in four (`hp_regen_bonus`, summed per zone).
  - **Lifesteal doesn't stack:** a proc heals `2` HP in any number of zones (`double_lifesteal_bonus` is on or off).
  - **Bug:** all moths share one lifesteal effect, which saves the flag on zone entry and restores it on exit. Once you've stood in two zones at once, the saved value is "on", so double lifesteal stays on after you leave, for the rest of the run: [[Overlap two Doc Moth zones for permanent double lifesteal]]. Checked in the code only.
