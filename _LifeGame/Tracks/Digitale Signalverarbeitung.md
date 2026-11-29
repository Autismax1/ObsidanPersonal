---
tags:
  - lifegame/track
bereich: Studium
kuerzel: DSV
cp: 6
pruefung:
status: offen
---
# Digitale Signalverarbeitung (DSV)

[[Studium]] · Ninja Track: bestehen = Ziel erreicht.

## 🎯 Farming: Aufgabentypen
| Typ | Versuche | Sitzt? |
| --- | -------- | ------ |
|     |          |        |

## 🧩 Puzzles
- [ ] 

## Runs
```base
filters:
  and:
    - file.hasTag("lifegame/run")
    - file.hasLink(this.file)
views:
  - type: table
    name: Runs
    order:
      - file.name
      - datum
      - modifier
      - rating
```
