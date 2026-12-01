---
tags:
  - btd6/tip
  - btd6/tip/economy
topic: economy
applies_to:
  - Geraldo
  - Rare Quincy Action Figure
verified: code
impact: build
added: 2026-12-02
---
# Buy Geraldo's action figure as early as possible

[[Bloons TD 6]] › [[BTD6 Tips|Tips]]

> [!tip]
> With [[Geraldo]], buy the **Rare Quincy Action Figure** ($650, from level 2) as soon as it unlocks and keep it. Its sell value grows **10% per round, compounding**, until round 30, then 5% until round 80, then 2%. Bought on round 4 it sells for about **$7,400 at round 30, $31,800 at round 60 and $84,400 at round 80**.

## Why
- The figure's tower model has `IncreaseTowerWorthOverRoundsModel`: +10% per round up to round 30, +5% up to round 80, +2% after (game data).
- In the code, `GetWorthMultiplier` raises each rate to the number of rounds held in its bracket and multiplies the brackets: growth compounds. The sell function multiplies the figure's sell share by that and skips the usual sell cap (`ignoreMaxSellPercent`). Its sell share is +25% over the normal one (`sellbackModifierAdd`), so 95% with the usual 70% base.
- Sell value ≈ $650 × 95% × growth, by the round you buy it:

| Bought on | Round 30 | Round 50 | Round 60 | Round 80 | Round 100 |
|---|---|---|---|---|---|
| 4 | $7,359 | $19,527 | $31,807 | $84,394 | $125,405 |
| 10 | $4,154 | $11,022 | $17,954 | $47,638 | $70,788 |
| 20 | $1,602 | $4,250 | $6,922 | $18,367 | $27,292 |
| 30 | — | $1,638 | $2,669 | $7,081 | $10,522 |

- Early rounds matter most: buying on round 10 instead of 4 costs almost half the value, because the 10% bracket ends at round 30. For scale, popping everything pays $97,604 by round 80 ([[Rounds]]).
- Geraldo reaches level 2 after 180 XP, i.e. after round 3 if placed on round 1 ([[Geraldo]]). The shop holds one figure; a new one restocks 4 rounds after you sell it, and only while none is placed (game data).
- Read in the code, not tried in a game: check the sell price on the figure's panel after a few rounds.

## Good with
- Games where Geraldo is your hero anyway; selling it is a big cash boost when a hard round or boss tier is coming ([[Bloons#Bosses|bosses]], [[Paragons]])
- Long games: Alternate Bloons Rounds and normal modes up to round 100 ([[Alternate Bloons Rounds]])

## Bad with
- CHIMPS (no selling), Deflation and Boss Rush: the item is banned there (game data).
- Late Geraldo picks: from round 30 on it only grows 5% a round.
