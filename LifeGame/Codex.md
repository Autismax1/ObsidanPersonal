---
tags:
  - lifegame
---
# 📜 Codex

[[🏠 Hub]] · Synergien und RNG-Wissen, ein Eintrag pro Erkenntnis. Würfel kann ich nicht kontrollieren, die Glückswerte schon.

**Neuer Eintrag:** Notiz in `LifeGame/Codex/` anlegen, Vorlage `LifeGame – Codex-Eintrag`. Ein Satz reicht.
**Freischalten:** 🔍 Vermutung → nach 3 passenden Runs ✅ bestätigt, sonst ❌ widerlegt. Runs verlinken den Eintrag unter `codex`.

```base
filters:
  and:
    - file.hasTag("lifegame/codex")
formulas:
  typ_anzeige: 'if(note.typ == "synergie", "🤝 Synergie", if(note.typ == "anti-synergie", "⚠️ Anti-Synergie", if(note.typ == "glückswert", "🍀 Glückswert", "—")))'
  status_anzeige: 'if(note.status == "bestätigt", "✅ bestätigt", if(note.status == "widerlegt", "❌ widerlegt", "🔍 Vermutung"))'
  belege: 'file.backlinks.length'
properties:
  file.name:
    displayName: Eintrag
  formula.typ_anzeige:
    displayName: Typ
  note.bereich:
    displayName: Bereich
  formula.status_anzeige:
    displayName: Status
  formula.belege:
    displayName: Belege
  note.entdeckt:
    displayName: Entdeckt
views:
  - type: table
    name: Alle
    order:
      - file.name
      - formula.typ_anzeige
      - bereich
      - formula.status_anzeige
      - formula.belege
      - entdeckt
    sort:
      - property: entdeckt
        direction: DESC
  - type: table
    name: Ernährung
    filters:
      and:
        - bereich.toString().contains("Ernährung")
    order:
      - file.name
      - formula.typ_anzeige
      - formula.status_anzeige
      - formula.belege
  - type: table
    name: Studium
    filters:
      and:
        - bereich.toString().contains("Studium")
    order:
      - file.name
      - formula.typ_anzeige
      - formula.status_anzeige
      - formula.belege
  - type: table
    name: Zu testen
    filters:
      and:
        - status == "vermutung"
    order:
      - file.name
      - formula.typ_anzeige
      - bereich
      - formula.belege
  - type: table
    name: Anti-Synergien
    filters:
      and:
        - typ == "anti-synergie"
    order:
      - file.name
      - bereich
      - formula.status_anzeige
      - formula.belege
```
