---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 3
status: abgegeben
abgabe: 2026-11-29
---
# A3 – Lauflicht-Spiel

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=10|Aufgaben S. 10–12]] · Code: `~/Code/fh-aachen/ARBKS/projects/arbk/` (`task3.c`, `sevenSeg.c`)

**Ziel:** Das Lauflicht aus [[ARBKVS A2 – Lauflicht in C|A2]] dreht nicht mehr von selbst um. Der Spieler muss den Taster drücken, während eine der zwei äußersten LEDs an einem Ende leuchtet. Zu früh oder zu spät: verloren. Das aktuelle Level steht auf den zwei 7-Segment-Anzeigen.

## Spiellogik mit Bitmasken
```c
#define LED_BAR_OUTER  0b1100000011   // D0, D1, D8, D9: hier darf man druecken
#define LED_BAR_INNER  0b0011111100   // D2-D7: hier ist ein Druck zu frueh
```
Weil immer genau ein Bit in `ledBar` gesetzt ist, beantwortet ein einziges `&` die Frage, wo das Licht gerade ist.

```c
while (1) {
    ledBar_set(ledBar);
    if (button_waitForPressRelease(delay_ms)) {         // statt fest zu warten
        if (ledBar & LED_BAR_INNER)
            return GAME_OVER_TOO_EARLY;
        level++;
        sevenSeg_displayDecimal(level);
        delay_ms *= DELAY_DECREMENT_FACTOR;
        direction = (ledBar & 0b11) ? DIR_LEFT : DIR_RIGHT;   // rechter Rand -> nach links
    }
    // eine LED weiter (wie in A2)
    if (!(ledBar & 0x3FF))
        return GAME_OVER_OUT_OF_BOUNDS;                  // aus dem Bargraph geschoben
}
```

Was hier passiert:
- **Warten = Zuhören.** `button_waitForPressRelease(delay_ms)` wartet genauso lange wie A2s Schleife, kommt aber sofort zurück, wenn gedrückt wurde. Das ist weiter [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|Polling]].
- **Pause.** Die Funktion kehrt erst nach dem Loslassen zurück. Wer den Taster hält, friert das Spiel ein, so wie es die Aufgabe will.
- **Neue Richtung** hängt nur davon ab, an welchem Ende das Licht ist: `ledBar & 0b11` (D0/D1) heißt rechter Rand, also nach links. Bei D1 dreht das Licht sofort um, statt erst noch D0 zu zeigen ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=10|Aufgaben S. 10, Punkt 3]]).
- **Zu spät** muss nicht extra erkannt werden. Rechts wird aus `1 >> 1` die 0, links wird `1 << 9 << 1` zu Bit 10. In beiden Fällen ist `ledBar & 0x3FF == 0`.

Nach Spielende zeigt der vorgegebene Code die Animation (äußere oder innere LEDs blinken je nach Grund) und `showScore(level)`.

## 7-Segment-Anzeige per Timer-Interrupt
Beide Anzeigen hängen an **denselben** Segment-Pins. PB4 („7-Segment A“) entscheidet, welche der zwei gemeinsamen Anoden gerade Strom bekommt. Schaltet man schnell genug hin und her (mindestens 50 Hz), sieht man beide Ziffern gleichzeitig ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=11|Aufgaben S. 11]]).

Das Umschalten kann nicht im Spiel-Code passieren, denn der wartet ständig. Darum erledigt es ein **Interrupt**: Die Hardware unterbricht das Hauptprogramm, führt die ISR aus und macht danach dort weiter, wo es war ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=6|02, Folie 6]], Ablauf: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=9|02, Folie 9]]).

### Timer 0 einrichten
```c
TCCR0A = 0;               // Normal Mode: zaehlt 0..255, dann Ueberlauf
sbi(TCCR0B, CS02);        // CS02:0 = 100 -> Prescaler 256
sbi(TIMSK0, TOIE0);       // Overflow-Interrupt freischalten ("demaskieren")
sei();                    // Interrupts global an (I-Bit im SREG)
```
Die vier Vorbereitungsschritte aus [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=7|02, Folie 7]]: ISR schreiben, Vektor eintragen (macht in C das `ISR(...)`-Makro), Interrupt aktivieren, global freigeben.

**Frequenz** (Rechenweg wie auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=17|02, Folie 17]] und [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=18|Folie 18]]):

$$f_{OVF} = \frac{16\,\text{MHz}}{256 \cdot 256} \approx 244\,\text{Hz} \quad\Rightarrow\quad \text{pro Anzeige} \approx 122\,\text{Hz} > 50\,\text{Hz}$$

Normal Mode und Overflow: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=14|02, Folie 14]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=15|Folie 15]].

### Die ISR
```c
ISR(TIMER0_OVF_vect) {
    ibi(PORTB, PB4);                                  // andere Anzeige waehlen
    uint8_t value = sevenSegValue;                    // volatile: einmal lesen
    uint8_t digit = gbi(PORTB, PB4) ? value / 10      // PB4 high: Zehner
                                    : value % 10;     // PB4 low:  Einer
    uint8_t mask = digits[digit];
    if (sevenSegDot && gbi(PORTB, PB4))
        cbi(mask, 7);                                 // Punkt an (fuer A4)
    sevenSeg_set(mask);
}
```
- **Kurz halten.** Eine ISR soll wenig Zeit brauchen, damit keine Interrupts verloren gehen und das Hauptprogramm weiterläuft ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=21|02, Folie 21]]). Hier: ein Bit kippen, eine Division, 8 Pins setzen.
- **`volatile`** bei `sevenSegValue` und `sevenSegDot`: Das Hauptprogramm schreibt, die ISR liest. Ohne `volatile` dürfte der Compiler den Wert in einem Register zwischenspeichern und Änderungen übersehen. Bei einem 8-Bit-Wert ist das Lesen in einem Takt erledigt, also sicher. Warum das bei 16 Bit schon nicht mehr gilt: [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=3|08, Folie 3]].
- **Active low.** In `digits[]` heißt 0 „Segment leuchtet“. Darum ist `0b11000000` eine 0 (nur g und DP aus), und für den Punkt wird Bit 7 **gelöscht**.
- **`sevenSeg_set`** verteilt die 8 Bits der Maske auf die verstreuten Pins (a = PB5, b–f = PC0–PC4, g = PB2, DP = PB3), jeweils mit `ubi` = Bit setzen oder löschen.

## Level-Anzeige auf dem Bargraph (vorgegeben)
`showScore(level)` ruft `ledBar_setProgress(level * 5)` auf, das macht daraus `(level*5 + 5) / 10` LEDs. Level 1 ergibt 1 LED, und jede weiteren 2 Level eine mehr. Der Balken selbst entsteht mit einem Trick:

```c
uint16_t bar(uint8_t n) { return ((int16_t)0x8000 >> (15 - n)) ^ 0xFFFF; }
```
`0x8000` als `int16_t` ist negativ. Beim Rechtsschieben einer negativen Zahl füllt der Compiler links mit **Einsen** auf (arithmetisches Schieben, `ASR` auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=40|01, Folie 40]]). Danach invertiert `^ 0xFFFF`, und es bleiben genau `n` Einsen rechts übrig. Beispiel n = 3: `0x8000 >> 12 = 0xFFF8`, invertiert `0x0007` = 3 LEDs. (Streng genommen ist das Schieben negativer Zahlen in C implementierungsabhängig, avr-gcc schiebt aber arithmetisch.)

## Fallstrick: PORTB gehört zwei Programmteilen
`ledBar_set` (Hauptprogramm) und die ISR schreiben beide auf PORTB. Das kompilierte Programm (`avr-objdump -d main.elf`) zeigt, dass `ledBar_set` PORTB in mehreren Schritten ändert:

```asm
in   r24, 0x05     ; PORTB lesen
andi r24, 0xFC     ; PB0/PB1 loeschen
out  0x05, r24     ; zurueckschreiben
in   r24, 0x05
...
out  0x05, r25
```
Kommt der Timer-Interrupt genau zwischen `in` und `out`, dann kippt die ISR PB4 und setzt Segmente, und das folgende `out` schreibt den **alten** Wert zurück. Bis zum nächsten Interrupt (ca. 4 ms) zeigt die Anzeige dann eine Mischung aus alter und neuer Ziffer. Das ist eine **Race Condition** wie in [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=6|08, Folie 6]] und [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=9|Folie 9]]: Ein Schreibvorgang, der aus mehreren Schritten besteht, wird von einem anderen Ablauf unterbrochen.

Man sieht es kaum, weil es selten passiert und nur kurz dauert. Die Lösung aus [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=14|08, Folie 14]] („alle Interrupts sperren“) passt genau auf einen Mikrocontroller:

```c
#include <util/atomic.h>
ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
    PORTB = (PORTB & ~0b11) | ((leds >> 8) & 0b11);
}
```

## Abweichungen von der Aufgabe
- **Level wird zu früh zurückgesetzt.** `task3_game()` setzt `level = 0` und zeigt 0 an, *bevor* auf den Start-Tastendruck gewartet wird. Die Aufgabe will, dass das erreichte Level stehen bleibt, bis das Spiel neu gestartet wird ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=12|Aufgaben S. 12]]). Nach der Game-Over-Animation springt die Anzeige so schon auf 00. Lösung: die zwei Zeilen hinter die `while`-Schleife mit `button_waitForPressRelease` schieben.
- **Mehrere Drücke am Rand zählen.** Wer bei D1 drückt, nachdem das Licht schon umgedreht hat, bekommt wieder ein Level, und die Richtung bleibt gleich. Die Aufgabe erlaubt das ausdrücklich ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=11|Aufgaben S. 11, Hinweis 2]]).
