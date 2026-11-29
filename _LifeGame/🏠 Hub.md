---
tags:
  - lifegame
---
# 🏠 LifeGame Hub

Spielmechaniken, die mich von selbst motivieren, auf echte Lebensbereiche übertragen.
Regeln: [[Spielmodi]] · Wissen: [[Codex]] · Erfolge: [[Achievements]]

## Bereiche
- [[Ernährung]] · [[Shop]] · [[Item-Kompendium]]
- [[Studium]]

## Tage
Daily Note öffnen, `kcal`, `protein`, `studium_min` eintragen. Medaille und Streak rechnet die Tabelle.
```base
filters:
  and:
    - file.inFolder("_Daily")
formulas:
  medaille: 'if(note.kcal >= 2500 && note.protein >= 120, "💎 Autor", if(note.kcal >= 2500, "🥇 Gold", if(note.kcal >= 2000, "🥈 Silber", if(note.kcal >= 1500, "🥉 Bronze", ""))))'
  essen: 'if(note.kcal >= 1500, "🔥", if(note.freeze_essen, "🧊", "❌"))'
  lernen: 'if(note.studium_min >= 25, "🔥", if(note.freeze_studium, "🧊", "❌"))'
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
    sort:
      - property: file.name
        direction: DESC
    limit: 14
```

## Letzte Runs
```base
filters:
  and:
    - file.hasTag("lifegame/run")
views:
  - type: table
    name: Letzte Runs
    order:
      - file.name
      - datum
      - bereich
      - rating
      - modifier
    sort:
      - property: datum
        direction: DESC
    limit: 10
```

## Tracks & Medaillen
```base
filters:
  and:
    - file.hasTag("lifegame/track")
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

## Grundregeln
- Loggen dauert **unter 30 Sekunden**, sonst wird das System selbst zum Grind.
- Ein schlechter Run ist ein schlechter Seed, kein Urteil.
- Nur gamifizieren, wo ich Zug brauche, nicht was schon Spaß macht.
- Wenn die Zahl zum Ziel wird und ich anfange zu cheaten: Regel ändern, nicht mich.
