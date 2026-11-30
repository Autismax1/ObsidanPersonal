---
tags:
  - lifegame/codex
typ: synergie
bereich:
status: vermutung
entdeckt: "{{date:YYYY-MM-DD}}"
---
%% Ein Satz reicht. typ: synergie · anti-synergie · glückswert. bereich als Link. status: vermutung → nach 3 passenden Runs bestätigt, sonst widerlegt. Im Run unter codex verlinken. %%
> [!abstract] Effekt
> Kombination → Wirkung

## Warum (vermutlich)
- 

## Belege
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
    name: Belege
    order:
      - file.name
      - datum
      - modifier
      - formula.bewertung
    sort:
      - property: datum
        direction: DESC
```
