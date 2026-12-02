---
tags:
  - lifegame/track
bereich: "[[Studium]]"
kuerzel: ARBKVS
cp: 8
pruefung: 2027-01-05
status: offen
---
# Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme (ARBKVS)

[[Studium]] · Ninja Track: bestehen = Ziel erreicht.

## 🎯 Farming: Aufgabentypen
| Typ | Versuche | Sitzt? |
| --- | -------- | ------ |
|     |          |        |

## 🧩 Puzzles
- [ ] 

## 📎 Material
Vorlesung und GoodNotes-Mitschriften aus Proton Drive landen in `attachments/` neben dieser Notiz (`_Utilities/pull-pdfs.sh`).
```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.ext == "pdf"
properties:
  file.name:
    displayName: Datei
  file.folder:
    displayName: Ordner
  file.mtime:
    displayName: Geändert
views:
  - type: table
    name: Material
    order:
      - file.name
      - file.folder
      - file.mtime
```

## 🔧 Praktikum
[[Praktikum ARBKVS]]: Lösungen zu A1–A3 mit Verweisen auf die Folien.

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
