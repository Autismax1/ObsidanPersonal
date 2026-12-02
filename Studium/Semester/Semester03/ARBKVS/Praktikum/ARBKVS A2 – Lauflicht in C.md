---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 2
status: abgegeben
abgabe: 2026-11-15
---
# A2 – Lauflicht in C

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=7|Aufgaben S. 7–10]] · Code: `~/Code/fh-aachen/ARBKS/projects/arbk/` (`ledBar.c`, `button.c`, `task2.c`)

**Ziel:** Dasselbe Lauflicht wie in [[ARBKVS A1 – Lauflicht in Assembler|A1]], jetzt in C im vorgegebenen Codegerüst. Es startet erst nach einem Tastendruck und wird bei jedem Richtungswechsel um 10 % schneller.

## Bitmasken: einzelne Bits ändern
Die Vorlesung schreibt ganze Register: `DDRD = (1 << 6);` setzt zwar PD6 als Ausgang, aber **alle anderen Pins auf Eingang** ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=46|Folie 46]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=47|Folie 47]]). Das reicht nur, wenn ein Port einem Programmteil allein gehört. Sonst braucht man Lesen, Ändern, Schreiben ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=7|Aufgaben S. 7]]):

| Ziel | Code | Wirkung |
| ---- | ---- | ------- |
| Bit 3 setzen | `PORTD \|= (1 << 3);` | ODER mit `0b00001000` |
| Bit 3 löschen | `PORTD &= ~(1 << 3);` | UND mit `0b11110111` |
| Bit 3 lesen | `gbi(PINC, 3)` aus `util.h` | `(PINC >> 3) & 1` |

## ledBar_init
```c
DDRD = 0xFF;                          // PORTD gehoert komplett dem Bargraph
DDRB |= (1 << PB0) | (1 << PB1);      // auf PORTB nur PB0/PB1, Rest ist 7-Segment
```
PORTD darf komplett überschrieben werden. PORTB nicht, weil dort auch die 7-Segment-Anzeige hängt ([[Praktikum ARBKVS#Pinbelegung]]). Würde man hier `DDRB = 0x03` schreiben, wäre die Anzeige in [[ARBKVS A3 – Lauflicht-Spiel|A3]] kaputt.

## ledBar_set
```c
PORTD = leds;                          // Bits 0-7 -> D0-D7 (der Rest wird abgeschnitten)
PORTB &= ~((1 << 0) | (1 << 1));       // PB0/PB1 loeschen
PORTB |= (leds >> 8) & 0b11;           // Bits 8/9 -> PB0/PB1
```
Erst löschen, dann setzen: Nur mit `|=` könnte eine LED nie wieder ausgehen. Dasselbe Prinzip wie die Aufteilung `r25:r24` in A1, nur in C.

> [!warning] Diese drei Zeilen sind nicht atomar
> Ab A3 schreibt auch ein Interrupt auf PORTB. Was dabei schiefgehen kann: [[ARBKVS A3 – Lauflicht-Spiel#Fallstrick: PORTB gehört zwei Programmteilen]].

## button_init: Taster mit Pull-Up
```c
DDRC &= ~(1 << 5);   // PC5 = Eingang
PORTC |= (1 << 5);   // bei einem Eingang schaltet PORTx den internen Pull-Up ein
_delay_ms(5);        // Kondensator am Taster laedt sich ueber den Pull-Up auf
```
Der Taster zieht PC5 bei Druck auf GND (**active low**). Ohne Pull-Up wäre der Pegel im losgelassenen Zustand undefiniert. In Assembler zeigt das [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=72|Folie 72]], in C [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|02, Folie 4]].

Gedrückt heißt also: `gbi(PINC, PINC5) == 0`.

## Warten auf den Taster: Polling
`button_waitForPressRelease(timeout_ms)` (vorgegeben) fragt PC5 jede Millisekunde ab, bis gedrückt wurde oder der Timeout abläuft, und wartet dann aufs Loslassen. Das ist **Polling** ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|02, Folie 4–5]]): Die CPU tut in dieser Zeit nichts anderes.

```c
while (!button_waitForPressRelease(1000))
    ;   // so lange erneut warten, bis einmal gedrueckt und losgelassen wurde
```

## task2_barAnimation: der Ablauf
Startzustand: `ledBar = 1` (D0), `direction = DIR_LEFT`, `delay_ms = 200`.

1. Auf Tastendruck warten (siehe oben).
2. `ledBar_set(ledBar)`.
3. Warten: `for (i = 0; i < delay_ms; i++) _delay_ms(1);`
   `_delay_ms` braucht eine **Konstante**, weil die Wartezeit schon beim Kompilieren in Takte umgerechnet wird. Eine Variable geht nicht, daher die Schleife aus 1-ms-Stücken. Im Prinzip ist das die Zählschleife aus [[ARBKVS A1 – Lauflicht in Assembler#5. Delay 200 ms und die Laufzeitformel|A1]], nur vom Compiler gebaut.
4. Am Rand umdrehen: `ledBar == 1` und `DIR_RIGHT` → links, `ledBar == (1 << 9)` und `DIR_LEFT` → rechts.
5. Beim Umdrehen schneller werden: `delay_ms *= 0.9`.
6. Eine LED weiter: `ledBar <<= 1` (links) oder `>>= 1` (rechts).
7. Ist `delay_ms < 2`: alle LEDs an (`0x3FF`), Funktion verlassen. `task2()` ruft sie in einer Endlosschleife erneut auf, also wartet sie wieder auf den Taster.

**Wie lange läuft es?** `delay_ms` ist ein `uint16_t`. Das Ergebnis von `delay_ms * 0.9` wird beim Zurückschreiben **abgeschnitten, nicht gerundet**:

200 → 180 → 162 → 145 → 130 → 117 → 105 → 94 → 84 → 75 → 67 → 60 → 54 → 48 → 43 → 38 → 34 → 30 → 27 → 24 → 21 → 18 → 16 → 14 → 12 → 10 → 9 → 8 → 7 → 6 → 5 → 4 → 3 → 2 → 1

Nach **34 Richtungswechseln** ist der Wert unter 2, und alle LEDs gehen an. Das Abschneiden wird in A4 wichtig, wenn Kommazahlen gerundet angezeigt werden sollen ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=14|Aufgaben S. 14]]).

## Assembler vs. C
| | A1 (Assembler) | A2 (C) |
| - | -------------- | ------ |
| 10-Bit-Muster | `r25:r24`, Schieben über Carry | `uint16_t`, `<<` / `>>` |
| Richtung | in welcher Schleife man gerade ist | Variable `direction_t` |
| Warten | Takte selbst gezählt | `_delay_ms(1)` in einer Schleife |
| Einzelne Port-Bits | `ori` vor `out` | `\|=` und `&= ~` |
