---
tags:
  - brotato/tip
  - brotato/tip/evolution
  - brotato/tip/exploit
topic: evolution
applies_to:
  - meca
verified: code
added: 2026-11-30
---

# Reroll meca stat choices by reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses quit and resume to manipulate the run. Skip it for a clean run.

> [!tip]
> When both stat choices after **Mechanize** are bad, don't pick: pause, exit to the main menu and resume. The weapon rolls 2 new choices, and no parts are spent.

## Why
- The 2 choices are rolled once per weapon and kept while the shop is open, so reopening the popup shows the same pair (`item_popup.gd`).
- Pausing in the shop saves the run, and parts are paid only when a stat is picked. Resume rebuilds the shop and rolls the choices again.
- Each pair still comes from 2 random [[Meca#The four stat groups|stat groups]], and Build damage always offers your highest damage stat.
- The beta stops leaving the choice by pausing or clicking elsewhere. Reloading rebuilds the shop, so it isn't affected.

## Good with
- [[Meca rank costs]]: late mechanizes cost the most parts
