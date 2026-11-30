---
tags:
  - lifegame
---
# 🏠 LifeGame Hub

[[Ernährung]] · [[Studium]] · [[Shop]] · [[Item-Kompendium]] · [[Spielmodi]] · [[Codex]] · [[Achievements]]

## Tage
Daily Note öffnen, `kcal`, `protein`, `studium_min` eintragen, `prep` (Abend-Prep) und `einkauf` (Wocheneinkauf Grundvorrat) abhaken. Medaille und Streak rechnet die Tabelle. Auch an schlechten Tagen anlegen, sonst fehlt der Tag einfach.
Neues Jahr: Tagesnotizen-Ordner in den Einstellungen auf `_Daily/<Jahr>` umstellen (auf jedem Gerät).
```base
filters:
  and:
    - file.path.startsWith("_Daily/")
formulas:
  medaille: 'if(note.kcal >= 2500 && note.protein >= 120, "💎 Autor", if(note.kcal >= 2500, "🥇 Gold", if(note.kcal >= 2000, "🥈 Silber", if(note.kcal >= 1500, "🥉 Bronze", "—"))))'
  essen: 'if(note.kcal >= 1500, "🔥", if(note.freeze_essen, "🧊", "❌"))'
  lernen: 'if(note.studium_min >= 25, "🔥", if(note.freeze_studium, "🧊", "❌"))'
  prep: 'if(note.prep, "🌙", "❌")'
  einkauf: 'if(note.einkauf, "🛒", "—")'
properties:
  file.name:
    displayName: Tag
  note.kcal:
    displayName: kcal
  note.protein:
    displayName: Protein (g)
  note.studium_min:
    displayName: Lernen (min)
  formula.medaille:
    displayName: Medaille
  formula.essen:
    displayName: Essen
  formula.lernen:
    displayName: Lernen
  formula.prep:
    displayName: Prep
  formula.einkauf:
    displayName: Einkauf
views:
  - type: table
    name: Tage
    order:
      - file.name
      - kcal
      - protein
      - formula.medaille
      - formula.essen
      - studium_min
      - formula.lernen
      - formula.prep
      - formula.einkauf
    sort:
      - property: file.name
        direction: DESC
    limit: 14
  - type: table
    name: Einkäufe
    filters:
      and:
        - einkauf == true
    order:
      - file.name
    sort:
      - property: file.name
        direction: DESC
    limit: 8
```

## Letzte Runs
```base
filters:
  and:
    - file.hasTag("lifegame/run")
formulas:
  bewertung: if(note.bewertung == 4, "🌟 Godrun", if(note.bewertung == 3, "👍 Gut", if(note.bewertung == 2, "😐 Ok", if(note.bewertung == 1, "💀 Bad", "—"))))
properties:
  file.name:
    displayName: Run
  note.datum:
    displayName: Datum
  note.dauer_min: dauer_min
	displayName: Dauer
  note.bereich:
    displayName: Bereich
  note.modifier:
    displayName: Modifier
  formula.bewertung:
    displayName: Bewertung
views:
  - type: table
    name: Letzte Runs
    order:
      - file.name
      - datum
      - bereich
      - formula.bewertung
      - modifier
    sort:
      - property: file.name
        direction: ASC
      - property: datum
        direction: DESC
    limit: 10

```

## Tracks & Medaillen
```base
filters:
  and:
    - file.hasTag("lifegame/track")
properties:
  file.name:
    displayName: Track
  note.bereich:
    displayName: Bereich
  note.pb:
    displayName: Bestzeit
  note.medaille:
    displayName: Medaille
  note.status:
    displayName: Status
views:
  - type: table
    name: Tracks
    order:
      - file.name
      - bereich
      - pb
      - medaille
      - status
```
