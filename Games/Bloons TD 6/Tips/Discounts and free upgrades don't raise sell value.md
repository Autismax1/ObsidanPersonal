---
tags:
  - btd6/tip
  - btd6/tip/economy
topic: economy
applies_to:
  - Monkey Village
  - Monkey Buccaneer
  - selling
verified: code
impact: niche
added: 2026-12-02
---
# Discounts and free upgrades don't raise sell value

[[Bloons TD 6]] › [[BTD6 Tips|Tips]]

> [!tip]
> A tower sells for a share of what you **actually paid**. Village discounts and the free upgrades from Primary Mentoring / Primary Expertise don't add sell value, so buy-and-sell loops with discounts plus Favored Trades lose money. A village discount is worth exactly its percentage; don't count on getting it back when selling.

## Why
- In the code, an upgrade adds `upgradeCost × costMultiplier` to the cash you pay, but only `upgradeCost` to the tower's worth. A normal upgrade passes the discounted price from `GetTowerUpgradeCost` (village zones, area discounts, free upgrades) as `upgradeCost`, with `costMultiplier = 1`. So worth = price paid, and a free upgrade adds $0.
- Selling pays worth × sell share. Discounts available: [[Monkey Village]] 0-0-1 −10% and 0-0-2 a further −5% from up to 3 villages, on tiers up to 3 (−25% at most). The sell share with [[Monkey Buccaneer]] 0-0-4 Favored Trades is at most 70% + 3 × 4% = 82%. Buying at 75% and selling for 82% of 75% (61.5%) still loses 13.5% of the list price (game data, [[One village covers every bloon type and camo|village tip]]).
- [[Banana Farm]]s sell for +10% (game data), and the [[Buy Geraldo's action figure as early as possible|action figure]] is the one item whose sell value grows.

## Good with
- Planning moves: selling a discounted tower refunds less than its list price suggests, so count the real refund when re-placing towers.

## Bad with
- Expecting profit from free upgrades: [[Monkey Village]] 4-0-0 / 5-0-0 give Primary towers free tier 1 / tier 2 upgrades, but those sell for nothing.
