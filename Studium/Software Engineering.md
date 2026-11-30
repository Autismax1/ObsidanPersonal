---
tags:
  - lifegame/track
bereich: "[[Studium]]"
kuerzel: SE
cp: 5
pruefung: 2027-02-10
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
formulas:
  bewertung: 'if(note.bewertung == 4, "🌟 Godrun", if(note.bewertung == 3, "👍 Gut", if(note.bewertung == 2, "😐 Ok", if(note.bewertung == 1, "💀 Bad", "—"))))'
properties:
  file.name:
    displayName: Run
  note.datum:
    displayName: Datum
  note.modifier:
    displayName: Modifier
  formula.bewertung:
    displayName: Bewertung
views:
  - type: table
    name: Runs
    order:
      - file.name
      - datum
      - modifier
      - formula.bewertung
```
