---
bereich: "[[Studium]]"
kuerzel: BWL
cp: 4
status: bestanden
---
# Betriebswirtschaftslehre (BWL)

[[Studium]] · bestanden.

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
