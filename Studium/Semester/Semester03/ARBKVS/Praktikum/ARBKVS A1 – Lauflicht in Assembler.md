---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 1
status: abgegeben
abgabe: 2026-10-28
---
# A1 – Lauflicht in Assembler

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=6|Aufgaben S. 6–7]] · Code: `~/Code/fh-aachen/ARBKS/projects/A1/main.asm`

**Ziel:** Genau eine der 10 LEDs D0–D9 leuchtet, wandert alle ca. 200 ms eine Position weiter und kehrt an den Enden um. Die Wartezeit ist ein eigenes Unterprogramm (Aufruf mit `RCALL`), und man muss eine Formel für seine Laufzeit erklären können.

## Die Idee: ein 10-Bit-Muster in zwei Registern
Ein AVR-Register hat nur 8 Bit, es gibt aber 10 LEDs. Darum liegt das Muster im Registerpaar **r25:r24**:

```
r25                 r24
. . . . . . D9 D8 | D7 D6 D5 D4 D3 D2 D1 D0
            PB1 PB0  PD7 ...               PD0
```

`r24` geht 1:1 auf PORTD (LED D0–D7), die unteren zwei Bits von `r25` gehen auf PB0/PB1 (LED D8, D9). Pinbelegung: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=16|Aufgaben S. 16]].

## 1. Initialisierung
```asm
ldi r16, high(RAMEND)
out SPH, r16
ldi r16, low(RAMEND)
out SPL, r16
```
- **Stack Pointer ans Ende des SRAM** ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=9|Folie 9]]). Ohne Stack funktioniert `rcall` nicht: `rcall` legt die Rücksprungadresse (PC+1, 2 Byte) auf den Stack, `ret` holt sie wieder ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=52|Folie 52]]).
- **Ports als Ausgang**: `DDRD = 0xFF` (alle LED D0–D7), `DDRB = 0x3F` (PB0–PB5), `DDRC = 0x1F` (PC0–PC4). Prinzip DDRx/PORTx/PINx: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=44|Folie 44]], Beispiel mit PD6: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=48|Folie 48]].
- **7-Segment aus**: Die Segmente sind active low (1 = aus). Deshalb wird `PORTC = 0x1F` gesetzt, und `show` setzt PB2–PB5 immer auf 1.
- **Startmuster `0x0002`** (D1): Das Programm beginnt im Block `right`, schiebt also zuerst auf D0, erkennt dort das Ende und wechselt nach links. So braucht der Start keinen Sonderfall.

## 2. Schieben über das Carry-Flag
Ein 10-Bit-Wert lässt sich nicht mit einem Befehl schieben. Das Bit, das aus dem einen Register fällt, muss ins andere. Dafür sorgt das **Carry-Flag** C im Statusregister ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=10|Folie 10]]):

| Richtung | Befehle | Was passiert |
| -------- | ------- | ------------ |
| rechts (D9 → D0) | `lsr r25` dann `ror r24` | `lsr` schiebt Bit 0 von r25 (D8) ins Carry, `ror` rotiert das Carry in Bit 7 von r24 (D7) |
| links (D0 → D9) | `lsl r24` dann `rol r25` | `lsl` schiebt Bit 7 von r24 (D7) ins Carry, `rol` rotiert es in Bit 0 von r25 (D8) |

Logisches Schieben und Rotieren mit Carry: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=40|Folie 40]]. Die Reihenfolge ist wichtig: Erst das Register, aus dem das Bit herausfällt, dann das, in das es hinein soll.

## 3. Richtungswechsel mit `sbrs`
```asm
right:
    lsr r25
    ror r24
    rcall show
    sbrs r24, 0     ; D0 an? -> naechsten Befehl ueberspringen
    rjmp right      ; sonst weiter nach rechts
left:
    ...
    sbrs r25, 1     ; D9 an? -> ueberspringen
    rjmp left
    rjmp right
```
`sbrs` = *Skip if Bit in Register is Set*, ein bedingter „Kurzsprung“ ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=38|Folie 38]]). Solange das End-Bit 0 ist, wird `rjmp right` ausgeführt und die Schleife läuft weiter. Ist D0 an, wird der Sprung übersprungen, und das Programm fällt in den Block `left`. Die Richtung steckt also nicht in einer Variable, sondern darin, **in welcher Schleife** das Programm gerade ist.

## 4. Ausgabe: `show`
```asm
show:
    out PORTD, r24      ; D0-D7
    mov r16, r25
    ori r16, 0x3C       ; PB2-PB5 immer 1 (7-Segment aus)
    out PORTB, r16      ; D8, D9
    rcall delay200
    ret
```

## 5. Delay 200 ms und die Laufzeitformel
Die CPU kann nicht „warten“. Sie muss beschäftigt werden, und man zählt die Takte ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=60|Folie 60]]):

$$T_{Cycle} = \frac{1}{16\,\text{MHz}} = 62{,}5\,\text{ns} \qquad \text{Takte} = \frac{200\,\text{ms}}{62{,}5\,\text{ns}} = 3.200.000$$

Erlaubt sind ±5 %, also 190–210 ms ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=67|Folie 67]]).

```asm
delay200:
    ldi r18, 17     ; a: aeussere Schleife
    ldi r19, 60     ; b: mittlere Schleife, nur im 1. Durchlauf
    ldi r20, 202    ; c: innere Schleife, nur im 1. Durchlauf
d_loop:
    dec r20
    brne d_loop
    dec r19
    brne d_loop
    dec r18
    brne d_loop
    ret
```

**Der Trick:** Alle drei `brne` springen an dieselbe Marke. Nach dem ersten Durchlauf steht ein Zähler auf 0, und das nächste `dec` macht daraus 255. Die Schleife läuft dann also **256-mal**. Nur der erste Durchlauf nutzt die Startwerte `b` und `c`.

**Takte der Bausteine** (wie auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=62|Folie 62]]):
- `dec` = 1 Takt, `brne` = 2 Takte mit Sprung, 1 Takt ohne.
- Eine Schleife mit *n* Durchläufen kostet `3n − 1` Takte (der letzte `brne` springt nicht).
- `rcall` = 3, `ret` = 4, `ldi` = 1 ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=64|Folie 64]]).

**Formel** mit $a = 17$, $b = 60$, $c = 202$. Anzahl innerer Durchläufe: $N = b + (a-1)\cdot 256 = 60 + 16 \cdot 256 = 4156$.

| Teil | Formel | Takte |
| ---- | ------ | ----: |
| `rcall` + 3× `ldi` + `ret` | $3 + 3 + 4$ | 10 |
| erste innere Schleife | $3c - 1$ | 605 |
| restliche innere Schleifen | $(N-1)\cdot(3\cdot 256 - 1)$ | 3.186.885 |
| mittleres `dec`/`brne` | $3N - a$ | 12.451 |
| äußeres `dec`/`brne` | $3a - 1$ | 50 |
| **Summe** | | **3.200.001** |

$$3.200.001 \cdot 62{,}5\,\text{ns} = 200{,}00006\,\text{ms}$$

Zum Vergleich: Die Vorlesung baut ihr 5-ms-Beispiel aus zwei Schleifen mit festen Startwerten und kommt auf 80.247 Takte ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=63|Folie 63]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=64|Folie 64]]). Die Lösung hier spart Register und trifft 200 ms fast exakt, ist dafür aber schwerer zu erklären. Genau davor warnt [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=67|Folie 67]].

> [!note] Nicht mitgezählt
> `show` selbst (`out`, `mov`, `ori`, `out`, `rcall show`, `ret`) und das Schieben kosten pro Schritt rund 15 Takte zusätzlich, also etwa 1 µs. Das ist weit unter der 5-%-Toleranz.

## Im Simulator prüfen
Breakpoint vor und nach `rcall delay200` setzen und den **Cycle Counter** ablesen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=65|Folie 65]]). Die Taktrate des Simulators muss auf 16 MHz stehen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=59|Folie 59]]).

## Typische Fragen der Betreuer
- *Warum muss der Stack initialisiert werden?* Weil `rcall` die Rücksprungadresse dort ablegt.
- *Warum verringert sich der Stack Pointer bei `rcall` um 2?* Die Adressen im Flash sind 16 Bit groß ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=52|Folie 52]]).
- *Was passiert, wenn man ein Schleifenregister mit 0 startet?* `dec` macht daraus 255. Die Schleife läuft 256-mal, nicht 0-mal.
