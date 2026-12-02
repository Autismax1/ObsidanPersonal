---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 2
status: abgegeben
abgabe: 2026-11-15
---
# A2 – Lauflicht in C

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=7|Aufgaben S. 7–10]] · Code: `~/Code/fh-aachen/ARBKS/projects/arbk/` (`ledBar.c`, `button.c`, `task2.c`)

## Worum geht's?
Wieder ein Lauflicht wie in [[ARBKVS A1 – Lauflicht in Assembler|A1]], diesmal in C. Zwei Dinge kommen dazu:
- Es startet erst, wenn ich den Taster drücke.
- Bei jedem Umdrehen wird es 10 % schneller. Irgendwann ist es so schnell, dass alle LEDs angehen und es vorbei ist.

Es gibt ein Codegerüst von der FH. Ich muss drei Stellen ausfüllen: die LEDs ansteuern (`ledBar.c`), den Taster einrichten (`button.c`) und das Lauflicht selbst (`task2.c`).

## Vorwissen: einzelne Bits ändern, ohne den Rest kaputtzumachen
In der Vorlesung wird oft ein ganzes Register auf einmal geschrieben, zum Beispiel `DDRD = (1 << 6);` ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=46|Folie 46]]). Das setzt Pin 6 auf Ausgang, aber gleichzeitig **alle anderen Pins auf Eingang**. Die Folie warnt selbst davor.

> [!example]- Folie 46: Ganzes Register schreiben (DDRD)
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=46]]

> [!example]- Folie 47: Ganzes Register schreiben (PORTD)
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=47]]

Das ist ein Problem, sobald sich zwei Programmteile einen Port teilen. Und genau das passiert hier: Auf PORTB hängen zwei LEDs *und* die 7-Segment-Anzeige ([[Praktikum ARBKVS#Pinbelegung]]).

Die Lösung sind zwei Schreibweisen, die nur ein Bit anfassen ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=7|Aufgaben S. 7–8]]):

```c
PORTD |=  (1 << 3);   // Bit 3 auf 1, Rest bleibt
PORTD &= ~(1 << 3);   // Bit 3 auf 0, Rest bleibt
```

So kann man es lesen:
- `(1 << 3)` ist `0b00001000`: eine 1 genau an der Stelle, die ich ändern will. Das nennt man **Bitmaske**.
- `|=` (ODER) macht diese Stelle zu 1. Überall sonst steht in der Maske 0, und „x ODER 0“ bleibt x.
- `~` dreht die Maske um: `0b11110111`. Mit `&=` (UND) wird dann genau diese Stelle 0. Überall sonst steht 1, und „x UND 1“ bleibt x.

Zum Lesen gibt es `gbi(PINC, 5)` aus `util.h`. Das gibt einfach 0 oder 1 zurück.

## Die LEDs einrichten: `ledBar_init`
```c
DDRD = 0xFF;                       // PORTD gehoert ganz den LEDs, darf ich komplett setzen
DDRB |= (1 << PB0) | (1 << PB1);   // auf PORTB nur meine zwei Pins anfassen
```
Hätte ich `DDRB = 0x03` geschrieben, wären die Pins der 7-Segment-Anzeige auf Eingang gestellt worden. In A2 merkt man davon nichts, in [[ARBKVS A3 – Lauflicht-Spiel|A3]] bliebe die Anzeige dann dunkel.

## Die LEDs setzen: `ledBar_set`
Ich bekomme eine 10-Bit-Zahl und muss sie auf die beiden Ports verteilen. Das ist dieselbe Aufteilung wie `r25:r24` in A1:

```c
PORTD = leds;                       // die unteren 8 Bit -> D0 bis D7
PORTB &= ~((1 << 0) | (1 << 1));    // PB0 und PB1 erst auf 0 ...
PORTB |= (leds >> 8) & 0b11;        // ... dann Bit 8 und 9 drauf -> D8, D9
```
Warum erst löschen? Mit `|=` kann ich nur Einsen hinzufügen. Eine LED, die vorher an war, ginge nie wieder aus.

> [!warning] Hier versteckt sich ein Problem für A3
> Diese Zeilen lesen PORTB, ändern es und schreiben es zurück. Das sind mehrere Schritte. Sobald in A3 ein Interrupt dazwischenfunken kann, wird das heikel: [[ARBKVS A3 – Lauflicht-Spiel#Kleiner Fehler: zwei Programmteile auf einem Port]].

## Den Taster einrichten: `button_init`
Der Taster verbindet Pin C5 mit Masse, wenn man ihn drückt. Gedrückt ist also **0**, losgelassen … ja, was eigentlich? Ohne weitere Hilfe hängt der Pin dann einfach in der Luft, und man liest Zufallswerte.

Dafür gibt es den eingebauten **Pull-Up-Widerstand**. Er zieht den Pin sanft auf 1, solange niemand drückt. Eingeschaltet wird er, indem man bei einem *Eingang* eine 1 ins PORT-Register schreibt ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=72|Folie 72]], in C: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|02, Folie 4]]):

```c
DDRC  &= ~(1 << 5);   // C5 ist Eingang
PORTC |=  (1 << 5);   // Pull-Up an
_delay_ms(5);         // kurz warten, der Kondensator am Taster muss sich erst aufladen
```

Ab jetzt gilt: `gbi(PINC, PINC5) == 0` heißt „gedrückt“.

> [!example]- Folie 72: Taster mit internem Pull-Up
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=72]]

## Auf den Taster warten
Die Funktion `button_waitForPressRelease(timeout_ms)` kommt aus dem Gerüst. Sie schaut jede Millisekunde nach, ob der Taster gedrückt ist. Wenn ja, wartet sie noch aufs Loslassen und gibt `true` zurück. Wenn die Zeit abläuft, gibt sie `false` zurück.

Dieses ständige Nachschauen nennt man **Polling** ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|02, Folie 4–5]]). Der Prozessor macht in der Zeit nichts anderes.

Für den Start will ich einfach so lange warten, bis jemand drückt:
```c
while (!button_waitForPressRelease(1000))
    ;   // nichts passiert? nochmal eine Sekunde warten
```

## Das Lauflicht: `task2_barAnimation`
Ich starte mit drei Variablen:
- `ledBar = 1`: D0 leuchtet.
- `direction = DIR_LEFT`: Von D0 aus geht es nach links.
- `delay_ms = 200`: So lange bleibt jede LED an.

Dann läuft immer wieder dieselbe Runde:

1. **Anzeigen:** `ledBar_set(ledBar);`
2. **Warten:** `for (i = 0; i < delay_ms; i++) _delay_ms(1);`
   Warum so umständlich? `_delay_ms` rechnet die Wartezeit schon beim Kompilieren in Takte um und nimmt deshalb nur feste Zahlen. `_delay_ms(delay_ms)` geht nicht. Also warte ich `delay_ms`-mal je 1 ms. Im Grunde ist `_delay_ms` dieselbe Zählschleife wie in A1, nur dass der Compiler sie für mich baut.
3. **Am Rand?** Ist D0 an und es ging nach rechts, oder D9 an und es ging nach links, dann drehe ich um …
4. **… und werde schneller:** `delay_ms *= 0.9;`
5. **Einen Schritt weiter:** `ledBar <<= 1` nach links, `ledBar >>= 1` nach rechts.
6. **Zu schnell?** Wenn `delay_ms` unter 2 ist, schalte ich alle LEDs an (`0x3FF`) und höre auf. Danach wartet das Programm wieder auf den Taster.

### Wie lange dauert ein Durchgang?
`delay_ms` ist eine Ganzzahl. Beim Malnehmen mit 0,9 wird der Rest nicht gerundet, sondern **abgeschnitten**. Die Wartezeiten sind also:

200 → 180 → 162 → 145 → 130 → 117 → 105 → 94 → 84 → 75 → 67 → 60 → 54 → 48 → 43 → 38 → 34 → 30 → 27 → 24 → 21 → 18 → 16 → 14 → 12 → 10 → 9 → 8 → 7 → 6 → 5 → 4 → 3 → 2 → 1

Nach **34-mal Umdrehen** ist Schluss. Das Abschneiden kommt in A4 wieder: Dort soll eine Kommazahl auf der Anzeige richtig gerundet werden ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=14|Aufgaben S. 14]]).

## A1 und A2 nebeneinander
| | A1 (Assembler) | A2 (C) |
| - | -------------- | ------ |
| Wo steht das Muster? | in `r25:r24` | in einem `uint16_t` |
| Wie wird geschoben? | über das Carry-Flag | mit `<<` und `>>` |
| Woher weiß ich die Richtung? | aus der Schleife, in der ich bin | aus der Variable `direction` |
| Wie wird gewartet? | Takte selbst gezählt | `_delay_ms(1)` in einer Schleife |
