---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
---
# Praktikum ARBKVS

[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme|ARBKVS]] · Aufgabenblatt: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf|Aufgaben.pdf]] · Code: `~/Code/fh-aachen/ARBKS/`

Board: ATmega328P mit 16 MHz, Shield A (LED-Bargraph, Taster SW1, zwei 7-Segment-Anzeigen, Poti).

## Aufgaben
```base
filters:
  and:
    - file.inFolder(this.file.folder)
    - file.ext == "md"
    - file.name != this.file.name
properties:
  file.name:
    displayName: Notiz
  note.aufgabe:
    displayName: Nr.
  note.status:
    displayName: Status
  note.abgabe:
    displayName: Abgabe
views:
  - type: table
    name: Aufgaben
    order:
      - aufgabe
      - file.name
      - status
      - abgabe
    sort:
      - property: aufgabe
        direction: ASC
```

## Noch offen
| Nr. | Thema | Aufgabe | Passende Folien |
| --- | ----- | ------- | --------------- |
| A4 | Analog-Digital-Wandlung | [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=13\|S. 13–14]] | [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/04_EinAusgabe.pdf#page=58\|Poti]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/04_EinAusgabe.pdf#page=60\|ADC]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/03_Zahlenformate.pdf#page=26\|Gleitkomma: keine exakte Konversion]] |
| A5 | Synchronisierung (C++) | [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=15\|S. 15]] | [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=9\|Race Conditions]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=16\|Semaphor]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=17\|Mutex]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=18\|Mutex vs. Semaphor]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_Zusatzmaterial Synchronisierung.pdf#page=11\|Semaphor (Zusatz)]] |

## Pinbelegung
Quelle: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=16|Aufgaben S. 16]]

| Port | Pins | Belegung |
| ---- | ---- | -------- |
| D | PD0–PD7 | LED D0–D7 |
| B | PB0, PB1 | LED D8, D9 |
| B | PB2, PB3, PB5 | 7-Segment g, DP, a |
| B | PB4 | 7-Segment A (Umschalter zwischen den zwei Anzeigen) |
| C | PC0–PC4 | 7-Segment b–f |
| C | PC5 | Taster SW1 (active low) |
| ADC | ADC7 | Poti |

PORTB teilen sich LED-Bargraph und 7-Segment-Anzeige. Darum dürfen Bargraph-Funktionen dort nur PB0 und PB1 anfassen (siehe [[ARBKVS A2 – Lauflicht in C#Vorwissen: einzelne Bits ändern, ohne den Rest kaputtzumachen|A2: einzelne Bits ändern]] und [[ARBKVS A3 – Lauflicht-Spiel#Kleiner Fehler: zwei Programmteile auf einem Port|A3: zwei Programmteile auf einem Port]]).

## Rote Fäden durch alle Aufgaben
- **Register DDRx / PORTx / PINx** steuern jeden Pin: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=44|Folie 44]]. A1 setzt sie in Assembler, A2 in C mit Bitmasken.
- **Warten**: A1 zählt Takte selbst ([[ARBKVS A1 – Lauflicht in Assembler#Schritt 6: 200 ms warten|Delay-Formel]]), A2 ruft `_delay_ms(1)` in einer Schleife auf, A3 wartet per Polling auf den Taster.
- **Polling vs. Interrupt**: Der Taster wird abgefragt (Polling), die 7-Segment-Anzeige läuft per Timer-Interrupt im Hintergrund ([[ARBKVS A3 – Lauflicht-Spiel#Teil 2: Das Level anzeigen|A3: Level anzeigen]]).
