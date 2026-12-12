---
tags:
  - oaken/tip
  - oaken/tip/stars
topic: stars
applies_to:
  - Starlight Potion
  - merging
verified: code
impact: core
added: 2026-12-11
---
# Starlight a spare copy for an instant 2-star

[[Oaken Tower]] › [[Oaken Tips|Tips]]

> [!tip]
> With a 1★ item and one plain copy of it, use the **Starlight Potion** on the plain copy: it becomes 1★ and merges with the other 1★ right away into a **2★**. That takes `4` copies instead of `6`.

## Why
- Starlight Potion turns a 0★ item into a 1★ (stats `+Orig`, price `×2`) and then runs the merge check (`scr_merge`) ([[Oaken Stars and Merging#Potions that add stars]]).
- Two 1★ copies of the same item merge into a 2★. Without the potion that needs `6` plain copies (`3` per 1★); with it `3 + 1`.
- That merge spawns a Triple Chest too ([[Oaken Tip - Reach level 5 before the copy that completes a merge]]).

## Good with
- Expensive Epic and Legendary items: copies are rare in their pool ([[Oaken Items#Shop pools]])
- [[Oaken Tip - Vials on a merge copy are not lost]]

## Bad with
- A 0★ item with no 1★ copy: then the potion only gives one star (`×2`).
