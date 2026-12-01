---
tags:
  - lifegame/bereich
mutator: "Ein-Fach-Fokus"
mutator_woche: 2026-W49
streak_minimum: 25 min
---
# 📚 Studium

[[🏠 Hub]] · Modi: 🔥 Streak · ⏱️ Ninja Tracks · 🎲 Runs · 🎯 Farming · 🧩 Puzzles

**CP = XP, Fachsemester = Level, Module = Ninja Tracks** (bestehen ist die Medaille, keine Noten-Medaillen).
XP-Stand: [[Studium Roadmap.canvas|Studium Roadmap]]

## ⏱️ Aktive Ninja Tracks
```base
filters:
  and:
    - file.inFolder("Studium")
    - file.hasTag("lifegame/track")
properties:
  file.name:
    displayName: Modul
  kuerzel:
    displayName: Kürzel
  cp:
    displayName: CP
  pruefung:
    displayName: Prüfung
  status:
    displayName: Status
views:
  - type: table
    name: Module
    order:
      - file.name
      - kuerzel
      - cp
      - pruefung
      - status
    sort:
      - property: pruefung
        direction: ASC
```

## 🔥 Streak
Minimum: **25 min** lernen (`studium_min` in der Daily Note). 2 Freezes pro Monat (`freeze_studium`).

## 🎲 Runs: Lernblock
1. **Fach (d6):** [[Software Engineering|SE]] · [[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme|ARBKVS]] · [[Digitale Signalverarbeitung|DSV]]
   RNG beeinflussen: nächste Prüfung 3 Seiten, zweitnächste 2, Rest 1 (aus `pruefung` in den Modulnotizen). Ohne Termine alle gleich. Selbst wählen geht auch.
2. **Draft:** 3× d20, 1 aussuchen. 1 freier Reroll pro Woche.
3. Am Handy: **LG Würfeln** startet den Run (Draft, Reroll, Wochen-Mutator), **LG Run beenden** bewertet ihn. Von Hand: Vorlage `LifeGame – Run`.

%% col-start %%
%% col-break:b:secondary,sb:1,bc:muted %%
**⚪ Common · 1–12**
1. Bibliothek
2. Café
3. Lerngruppe / mit jemandem
4. Altklausur-Aufgabe
5. Übungsblatt
6. Karteikarten erstellen
7. Karteikarten wiederholen
8. Vorlesung nacharbeiten
9. Zusammenfassung schreiben (max. 1 Seite)
10. Pomodoro 25/5
11. Pomodoro 50/10
12. Handy in anderem Raum
%% col-break:b:blue-soft,sb:1,bc:blue %%
**🔵 Rare · 13–18**
13. Feynman: Thema laut erklären
14. Nur aus dem Kopf, kein Skript
15. Mindmap eines Kapitels
16. Eigene Klausurfrage ausdenken und lösen
17. Fehlerjagd: alte Fehler nochmal lösen
18. Thema jemandem beibringen
%% col-break:b:yellow-soft,sb:1,bc:yellow %%
**🟡 Legendary · 19–20**
19. ☠️ Altklausur ohne Lösung in Sicht. Bonus: +1 Freeze (max. 3)
20. ✨ Freie Wahl + Lieblingssnack
%% col-end %%

### Wochen-Mutator (d6, sonntags)
1. Ortswechsel-Woche: jeden Tag ein anderer Ort
2. Altklausur-Woche
3. Ein-Fach-Fokus
4. Früher Vogel: vor 10 Uhr anfangen
5. Lehr-Woche: jedes Thema einmal erklären
6. Kein Mutator

## 🎯 Farming / 🧩 Puzzles
Pro Modul in der Modulnotiz: Aufgabentypen farmen, bis sie sitzen (Drop = Typ sitzt).
