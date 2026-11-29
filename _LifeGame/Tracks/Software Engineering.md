---
tags:
  - lifegame/track
bereich: Studium
kuerzel: SE
cp: 5
pruefung:
status: offen
---
# Software Engineering (SE)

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
