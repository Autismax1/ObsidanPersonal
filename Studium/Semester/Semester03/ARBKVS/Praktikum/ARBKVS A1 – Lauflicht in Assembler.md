---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 1
status: abgegeben
abgabe: 2026-10-28
---
# A1 – Lauflicht in Assembler

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=6|Aufgaben S. 6–7]] · Code: `~/Code/fh-aachen/ARBKS/projects/A1/main.asm`

## Worum geht's?
Auf dem Board sitzen 10 LEDs nebeneinander (D0 bis D9). Es soll immer genau eine leuchten, und dieses Licht soll alle 200 ms einen Schritt weiterwandern. Am Ende dreht es um und läuft zurück. Also: D0 → D9 → D0 → D9 …

Das Ganze in Assembler, mit einer selbst geschriebenen Warteschleife. Und beim Testat muss ich erklären können, **warum** diese Schleife genau 200 ms dauert.

## Der Plan in einem Satz
Ich merke mir, welche LED gerade an ist, als Bitmuster. Dann schiebe ich das Bit nach rechts, bis es bei D0 ankommt, danach nach links, bis es bei D9 ankommt, und so weiter. Nach jedem Schritt zeige ich das Muster an und warte 200 ms.

## Schritt 1: Wo kommen 10 LEDs hin, wenn ein Register nur 8 Bit hat?
Ein Register im AVR hat 8 Bit. Ich habe aber 10 LEDs. Also nehme ich zwei Register und behandle sie wie eine Zahl:

```
r25                  r24
. . . . . . D9 D8 |  D7 D6 D5 D4 D3 D2 D1 D0
```

Das passt praktischerweise genau zur Verdrahtung auf dem Board ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=16|Pinbelegung, Aufgaben S. 16]]):
- `r24` → **PORTD** → LED D0 bis D7
- die unteren 2 Bits von `r25` → **PB0 und PB1** → LED D8 und D9

## Schritt 2: Vorbereiten
Bevor das Licht laufen kann, muss ich drei Dinge einrichten.

**Den Stack.** Ich rufe die Warteschleife später mit `rcall` auf. `rcall` merkt sich dabei, wohin es danach zurück muss, und legt diese Adresse auf den Stack. `ret` holt sie wieder ab. Wenn der Stack Pointer nicht vorher aufs Ende des Speichers zeigt, geht das schief. Darum steht das ganz am Anfang:

```asm
ldi r16, high(RAMEND)
out SPH, r16
ldi r16, low(RAMEND)
out SPL, r16
```
Mehr dazu: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=9|Folie 9]] (Stack Pointer) und [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=52|Folie 52]] (was bei `rcall` passiert).

> [!example]- Folie 52: Was passiert bei einem Unterprogrammaufruf?
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=52]]

**Die Pins als Ausgang.** Jeder Port hat ein Register `DDRx`, das festlegt, ob ein Pin Eingang (0) oder Ausgang (1) ist ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=44|Folie 44]]). Ich setze alles, was ich brauche, auf Ausgang: `DDRD = 0xFF`, `DDRB = 0x3F`, `DDRC = 0x1F`.

**Die 7-Segment-Anzeige ausschalten.** Die hängt an denselben Ports. Ihre Segmente leuchten bei 0 (*active low*). Damit sie dunkel bleibt, schreibe ich überall dort Einsen hin.

Als Startwert nehme ich `0x0002`, also D1. Klingt komisch, hat aber einen Grund: Das Programm startet in der „nach rechts“-Schleife. Der erste Schritt schiebt das Licht auf D0, dort merkt das Programm „Ende erreicht“ und dreht um. So brauche ich keinen Extra-Code für den Start.

## Schritt 3: Das Licht verschieben
Einen 8-Bit-Wert verschieben ist einfach: `lsr` schiebt nach rechts, `lsl` nach links. Aber mein Wert ist auf zwei Register verteilt. Das Bit, das aus dem einen Register rausfällt, muss ins andere hinein.

Genau dafür gibt es das **Carry-Flag** ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=10|Folie 10]]). Man kann es sich als Zwischenablage für ein einzelnes Bit vorstellen:

**Nach rechts** (z. B. von D8 nach D7):
```asm
lsr r25    ; Bit 0 von r25 (D8) faellt raus -> landet im Carry
ror r24    ; Carry wird oben in r24 reingeschoben -> wird D7
```

**Nach links** (z. B. von D7 nach D8):
```asm
lsl r24    ; Bit 7 von r24 (D7) faellt raus -> landet im Carry
rol r25    ; Carry wird unten in r25 reingeschoben -> wird D8
```

Die Reihenfolge ist wichtig: immer zuerst das Register, aus dem das Bit rausfällt. Die Befehle stehen zusammen auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=40|Folie 40]].

## Schritt 4: Am Ende umdrehen
Es gibt keine Variable „Richtung“. Stattdessen gibt es zwei Schleifen: eine für rechts, eine für links. In welcher Schleife das Programm gerade ist, *ist* die Richtung.

```asm
right:
    lsr r25
    ror r24
    rcall show
    sbrs r24, 0     ; ist D0 an? dann den naechsten Befehl ueberspringen
    rjmp right      ; D0 noch nicht erreicht -> weiter nach rechts
left:
    lsl r24
    rol r25
    rcall show
    sbrs r25, 1     ; ist D9 an? dann ueberspringen
    rjmp left
    rjmp right
```

`sbrs` heißt *Skip if Bit in Register is Set*: Ist das Bit gesetzt, wird der nächste Befehl übersprungen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=38|Folie 38]]). Solange D0 aus ist, springt `rjmp right` also immer wieder zurück. Sobald D0 an ist, wird der Sprung übersprungen, und das Programm läuft einfach unten in `left` weiter. Mit D9 ist es genauso.

## Schritt 5: Anzeigen
```asm
show:
    out PORTD, r24      ; D0 bis D7
    mov r16, r25
    ori r16, 0x3C       ; PB2 bis PB5 auf 1, damit die 7-Segment-Anzeige aus bleibt
    out PORTB, r16      ; D8 und D9
    rcall delay200
    ret
```

## Schritt 6: 200 ms warten
Das ist der Teil, den man beim Testat erklären muss.

### Wie wartet ein Prozessor?
Gar nicht. Er kann nur Befehle ausführen. Also lasse ich ihn Befehle ausführen, die nichts Sinnvolles tun, und zähle, wie lange das dauert ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=60|Folie 60]]).

Der Prozessor läuft mit 16 MHz. Ein Takt dauert also 1 / 16.000.000 s = **62,5 ns**. Für 200 ms brauche ich:

$$\frac{200\,\text{ms}}{62{,}5\,\text{ns}} = 3.200.000 \text{ Takte}$$

Erlaubt sind ±5 %, also alles zwischen 190 und 210 ms ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=67|Folie 67]]).

> [!example]- Folie 67: Was beim Testat zum Delay verlangt wird
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=67]]

### Die Schleife
3,2 Millionen ist viel. Ein Register zählt nur bis 255. Darum stecke ich drei Zählschleifen ineinander, so wie bei einer Uhr mit Stunden, Minuten und Sekunden:

```asm
delay200:
    ldi r18, 17     ; aussen
    ldi r19, 60     ; mitte  (Startwert nur beim ersten Mal)
    ldi r20, 202    ; innen  (Startwert nur beim ersten Mal)
d_loop:
    dec r20         ; innen runterzaehlen
    brne d_loop     ; noch nicht 0? weiter
    dec r19         ; mitte runterzaehlen
    brne d_loop
    dec r18         ; aussen runterzaehlen
    brne d_loop
    ret
```

**Der Kniff:** Wenn ein Zähler bei 0 ankommt und danach wieder `dec` abbekommt, wird aus 0 eine 255. Die Schleife läuft dann also 256-mal. Das heißt:
- Die innere Schleife läuft beim ersten Mal 202-mal, danach immer 256-mal.
- Die mittlere läuft beim ersten Mal 60-mal, danach immer 256-mal.
- Die äußere läuft 17-mal.

### Takte zählen
Was jeder Befehl kostet, steht auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=62|Folie 62]] und [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=64|Folie 64]]:
- `dec` = 1 Takt
- `brne` = 2 Takte, wenn es springt, sonst 1
- `ldi` = 1, `rcall` = 3, `ret` = 4

Eine Schleife mit *n* Durchläufen aus `dec` + `brne` kostet also **3n − 1** Takte. Bei jedem Durchlauf 3 Takte, nur beim letzten springt `brne` nicht, das spart einen.

> [!example]- Folie 62: So zählt die Vorlesung die Takte einer Schleife
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=62]]

> [!example]- Folie 64: Aufruf und Rücksprung mitzählen
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=64]]

Wie oft läuft die innere Schleife insgesamt? Einmal pro Durchlauf der mittleren. Das sind beim ersten äußeren Durchlauf 60, danach 16-mal je 256:

$$N = 60 + 16 \cdot 256 = 4156$$

Jetzt alles zusammenzählen:

| Was | Rechnung | Takte |
| --- | -------- | ----: |
| Aufruf, 3× `ldi`, Rücksprung | 3 + 3 + 4 | 10 |
| erste innere Schleife (202 Durchläufe) | 3 · 202 − 1 | 605 |
| alle anderen inneren Schleifen (je 256) | 4155 · (3 · 256 − 1) | 3.186.885 |
| `dec`/`brne` der mittleren Schleife | 3 · 4156 − 17 | 12.451 |
| `dec`/`brne` der äußeren Schleife | 3 · 17 − 1 | 50 |
| **zusammen** | | **3.200.001** |

$$3.200.001 \cdot 62{,}5\,\text{ns} = 200{,}00006\,\text{ms}$$

Fast genau 200 ms. 🎯

> [!tip] Zum Vergleich
> Die Vorlesung macht ein einfacheres Beispiel mit zwei Schleifen und festen Startwerten und kommt für 5 ms auf 80.247 Takte ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=63|Folie 63]]). Meine Version mit dem 0→255-Kniff ist genauer, aber schwerer zu erklären. Also die Rechnung oben vorher einmal laut durchgehen.

> [!note] Was ich nicht mitgezählt habe
> Das Anzeigen und Schieben drumherum kostet pro Schritt noch etwa 15 Takte, also rund 1 µs. Das ist nichts im Vergleich zu 200 ms.

## Im Simulator nachprüfen
Einen Breakpoint vor und einen nach `rcall delay200` setzen und den **Cycle Counter** vergleichen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=65|Folie 65]]). Vorher die Taktrate des Simulators auf 16 MHz stellen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=59|Folie 59]]).

## Falls der Betreuer fragt
- **Warum den Stack initialisieren?** Weil `rcall` dort die Rücksprungadresse ablegt.
- **Um wie viel ändert sich der Stack Pointer bei `rcall`?** Um 2, weil Adressen im Flash 16 Bit groß sind ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=52|Folie 52]]).
- **Was passiert, wenn ein Zähler mit 0 startet?** Er läuft 256-mal, nicht 0-mal. `dec` macht aus 0 eine 255.
- **Warum zuerst `lsr`, dann `ror`?** Weil `lsr` das Bit ins Carry schiebt und `ror` es von dort abholt.
