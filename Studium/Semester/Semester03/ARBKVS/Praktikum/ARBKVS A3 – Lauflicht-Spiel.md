---
modul: "[[Architektur von Rechnersystemen und Betriebssystemkonzepte und verteilte Systeme]]"
aufgabe: 3
status: abgegeben
abgabe: 2026-11-29
---
# A3 – Lauflicht-Spiel

[[Praktikum ARBKVS]] · Aufgabe: [[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=10|Aufgaben S. 10–12]] · Code: `~/Code/fh-aachen/ARBKS/projects/arbk/` (`task3.c`, `sevenSeg.c`)

## Worum geht's?
Aus dem Lauflicht von [[ARBKVS A2 – Lauflicht in C|A2]] wird ein Reaktionsspiel:
- Das Licht dreht nicht mehr von selbst um. **Ich** muss den Taster drücken, wenn es kurz vor dem Rand ist, also bei einer der beiden äußersten LEDs.
- Drücke ich zu früh (Licht noch in der Mitte), habe ich verloren.
- Drücke ich zu spät (Licht schon rausgelaufen), habe ich auch verloren.
- Jedes Mal, wenn ich es schaffe, steigt das Level um 1 und das Licht wird schneller.
- Das aktuelle Level steht auf den zwei 7-Segment-Anzeigen.

Die Aufgabe hat also zwei Teile: das Spiel selbst, und die Anzeige, die nebenher laufen muss.

---

## Teil 1: Das Spiel

### Wo ist das Licht gerade?
Das Gerüst gibt mir zwei Masken:

```c
#define LED_BAR_OUTER  0b1100000011   // D0, D1, D8, D9 -> hier darf ich druecken
#define LED_BAR_INNER  0b0011111100   // D2 bis D7      -> hier ist es zu frueh
```

Da in `ledBar` immer genau ein Bit gesetzt ist, beantwortet ein einziges `&` die Frage „Ist das Licht in der Mitte?“:

```c
if (ledBar & LED_BAR_INNER)   // ungleich 0 -> ja, Mitte
```

### Die Spielschleife
```c
while (1) {
    ledBar_set(ledBar);

    if (button_waitForPressRelease(delay_ms)) {          // gedrueckt?
        if (ledBar & LED_BAR_INNER)
            return GAME_OVER_TOO_EARLY;                   // zu frueh

        level++;                                          // geschafft!
        sevenSeg_displayDecimal(level);
        delay_ms *= DELAY_DECREMENT_FACTOR;               // schneller
        direction = (ledBar & 0b11) ? DIR_LEFT : DIR_RIGHT;
    }

    // einen Schritt weiter, wie in A2

    if (!(ledBar & 0x3FF))
        return GAME_OVER_OUT_OF_BOUNDS;                   // rausgelaufen
}
```

Was hier passiert, Stück für Stück:

**Warten und gleichzeitig zuhören.** In A2 habe ich stur `delay_ms` Millisekunden gewartet. Jetzt nehme ich stattdessen `button_waitForPressRelease(delay_ms)`. Die wartet genauso lange, kommt aber sofort zurück, wenn ich drücke. Das ist immer noch [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=4|Polling]].

**Pause gibt's gratis.** Die Funktion kehrt erst zurück, wenn ich den Taster wieder loslasse. Halte ich ihn gedrückt, bleibt das Spiel stehen. Genau so will es die Aufgabe.

**In welche Richtung geht's weiter?** Ich muss mir nicht merken, woher das Licht kam. Es reicht zu wissen, an welchem Rand es ist: Ist D0 oder D1 an (`ledBar & 0b11`), bin ich rechts, also geht es nach links. Sonst nach rechts. Drücke ich schon bei D1, dreht das Licht direkt dort um und läuft nicht erst noch auf D0 ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=10|Aufgaben S. 10, Punkt 3]]).

**„Zu spät“ erkennt sich von selbst.** Ich prüfe nicht extra, ob das Licht am Rand ist und keiner gedrückt hat. Ich schiebe einfach weiter. Rechts wird aus `1 >> 1` eine 0. Links wird aus `1 << 9` beim nächsten Schieben Bit 10, und das liegt außerhalb der 10 LEDs. In beiden Fällen ist `ledBar & 0x3FF` gleich 0, und das Spiel ist vorbei.

### Nach dem Spiel
Das Gerüst übernimmt den Rest: Es lässt je nach Grund die äußeren oder inneren LEDs dreimal blinken und zeigt dann mit `showScore(level)` das Level als Balken an. Bei Level 1 leuchtet eine LED, danach kommt alle zwei Level eine dazu.

> [!info]- Wie `bar()` den Balken baut (aufklappen)
> ```c
> uint16_t bar(uint8_t n) { return ((int16_t)0x8000 >> (15 - n)) ^ 0xFFFF; }
> ```
> `0x8000` als `int16_t` ist eine negative Zahl. Schiebt man eine negative Zahl nach rechts, füllt der Compiler links mit **Einsen** auf. Das ist arithmetisches Schieben (`ASR` auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/01_MaschinenspracheUndAssembler.pdf#page=40|Folie 40]]).
> Beispiel n = 3: `0x8000 >> 12` ergibt `0xFFF8` (13 Einsen, 3 Nullen). `^ 0xFFFF` dreht alles um: `0x0007`, also 3 LEDs an.

---

## Teil 2: Das Level anzeigen

### Das Problem
Auf dem Board gibt es zwei 7-Segment-Anzeigen, aber deren Segmente hängen an **denselben** Pins. Schreibe ich eine 3 auf die Pins, zeigen beide eine 3.

Der Trick ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=11|Aufgaben S. 11]]): Mit Pin PB4 entscheide ich, welche der beiden Anzeigen gerade Strom bekommt. Ich zeige also abwechselnd die Zehner auf der einen und die Einer auf der anderen. Wenn ich schnell genug hin und her schalte (mindestens 50-mal pro Sekunde), sieht das Auge beide Ziffern gleichzeitig.

### Wer schaltet um?
Das Spiel kann es nicht. Es hängt die meiste Zeit in `button_waitForPressRelease` fest. Ich brauche also etwas, das **unabhängig vom Spiel** regelmäßig drankommt.

Das ist ein **Interrupt**: Die Hardware unterbricht das laufende Programm, führt eine kurze Funktion aus (die *ISR*, Interrupt Service Routine) und lässt das Programm dann genau dort weiterlaufen, wo es war ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=6|02, Folie 6]], Ablauf auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=9|Folie 9]]). Das Spiel merkt davon nichts.

> [!example]- 02, Folie 9: Ablauf eines Interrupts
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=9]]

Den Takt dafür gibt ein **Timer**. Das ist ein Zähler in der Hardware, der von selbst hochzählt. Timer 0 zählt von 0 bis 255 und fängt dann wieder bei 0 an. Bei jedem Überlauf kann er einen Interrupt auslösen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=14|02, Folie 14]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=15|Folie 15]]).

### Den Timer einrichten
```c
TCCR0A = 0;               // normaler Modus: 0 bis 255, dann Ueberlauf
sbi(TCCR0B, CS02);        // nur bei jedem 256. Takt einen Schritt zaehlen (Prescaler 256)
sbi(TIMSK0, TOIE0);       // bei Ueberlauf bitte einen Interrupt
sei();                    // Interrupts ueberhaupt erlauben
```
Das sind genau die Schritte von [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=7|02, Folie 7]]: ISR schreiben, Interrupt einschalten, Interrupts global freigeben. Den Eintrag in die Vektortabelle erledigt in C das `ISR(...)`-Makro.

**Ist das schnell genug?** Der Timer zählt mit 16 MHz / 256, und alle 256 Schritte gibt es einen Überlauf (Rechenweg wie auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=17|02, Folie 17]] und [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=18|Folie 18]]):

$$\frac{16\,\text{MHz}}{256 \cdot 256} \approx 244 \text{ Interrupts pro Sekunde}$$

Jede Anzeige ist bei jedem zweiten dran, also etwa 122-mal pro Sekunde. Das ist deutlich mehr als die nötigen 50. ✅

> [!example]- 02, Folie 18: Prescaler
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=18]]

### Die ISR
```c
ISR(TIMER0_OVF_vect) {
    ibi(PORTB, PB4);                              // zur anderen Anzeige wechseln
    uint8_t value = sevenSegValue;
    uint8_t digit = gbi(PORTB, PB4) ? value / 10  // diese Anzeige: Zehner
                                    : value % 10; // die andere: Einer
    uint8_t mask = digits[digit];                 // welche Segmente leuchten?
    if (sevenSegDot && gbi(PORTB, PB4))
        cbi(mask, 7);                             // Dezimalpunkt (erst fuer A4)
    sevenSeg_set(mask);                           // auf die Pins schreiben
}
```

Ein paar Dinge, die man dazu wissen sollte:

- **So kurz wie möglich.** Während die ISR läuft, steht das Spiel. Darum macht sie nur das Nötigste ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/02_InterruptsEinAusgabe.pdf#page=21|02, Folie 21]]).
- **`volatile`.** Das Spiel schreibt `sevenSegValue`, die ISR liest es. Ohne `volatile` dürfte der Compiler sich den Wert in einem Register merken und spätere Änderungen gar nicht mitbekommen. Das Schlüsselwort sagt ihm: Lies den Wert jedes Mal frisch.
- **0 heißt an.** Die Segmente sind *active low*. In der Tabelle `digits[]` steht deshalb für die Ziffer 0 `0b11000000`: Alle Segmente sind 0 (an), nur g und der Punkt sind 1 (aus). Für den Punkt wird Bit 7 entsprechend auf 0 gesetzt, nicht auf 1.
- **`sevenSeg_set`** nimmt die 8 Bits der Maske und verteilt sie auf die Pins, die auf dem Board quer über PORTB und PORTC verstreut sind.

---

## Kleiner Fehler: zwei Programmteile auf einem Port
Das ist mir erst beim Nachschauen aufgefallen. Es ist kaum zu sehen, aber gut zu verstehen.

`ledBar_set` (aus [[ARBKVS A2 – Lauflicht in C|A2]]) und die ISR schreiben **beide auf PORTB**. Schaut man ins fertige Programm (`avr-objdump -d main.elf`), sieht man, dass `ledBar_set` PORTB nicht in einem Schritt ändert:

```asm
in   r24, 0x05     ; 1. PORTB lesen
andi r24, 0xFC     ; 2. PB0 und PB1 loeschen
out  0x05, r24     ; 3. zurueckschreiben
```

Jetzt stell dir vor, der Timer-Interrupt kommt genau zwischen Schritt 1 und 3:
1. Das Spiel liest PORTB. Die Anzeige steht gerade auf „Zehner“.
2. **Interrupt!** Die ISR schaltet auf „Einer“ um und setzt die Segmente.
3. Das Spiel schreibt seinen alten Wert zurück, und damit wieder „Zehner“, plus ein paar alte Segment-Bits.

Bis zum nächsten Interrupt (ca. 4 ms) zeigt die Anzeige dann eine Mischung aus beiden Ziffern. Man sieht es praktisch nicht, weil es selten passiert und sehr kurz ist.

Das ist eine **Race Condition**: Zwei Abläufe greifen auf dieselbe Sache zu, und das Ergebnis hängt davon ab, wer zuerst dran ist. Die Vorlesung zeigt dasselbe mit Threads und Variablen ([[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=6|08, Folie 6]], [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=9|Folie 9]]). Hier passiert es auf einem Mikrocontroller ganz ohne Threads.

> [!example]- 08, Folie 9: Race Conditions
> ![[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=9]]

**Die Lösung** steht auf [[Studium/Semester/Semester03/ARBKVS/attachments/Vorlesung/08_ProzesseUndThreads_Synchronisation.pdf#page=14|08, Folie 14]]: Für die kurze Zeit Interrupts sperren. In C geht das bequem so:

```c
#include <util/atomic.h>

ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
    PORTB = (PORTB & ~0b11) | ((leds >> 8) & 0b11);
}
```

## Wo meine Lösung von der Aufgabe abweicht
- **Das Level verschwindet zu früh.** `task3_game()` setzt das Level gleich am Anfang auf 0, noch *bevor* auf den Start-Tastendruck gewartet wird. Nach der Game-Over-Animation springt die Anzeige deshalb sofort auf 00. Laut Aufgabe soll das erreichte Level aber stehen bleiben, bis ich ein neues Spiel starte ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=12|Aufgaben S. 12]]). Fix: `level = 0;` und `sevenSeg_displayDecimal(level);` hinter die Warteschleife für den Start schieben.
- **Mehrmals am Rand drücken zählt mehrmals.** Wenn das Licht gerade umgedreht hat und noch bei D1 ist, kann ich nochmal drücken und bekomme wieder ein Level. Das ist erlaubt, die Aufgabe sagt es ausdrücklich ([[Studium/Semester/Semester03/ARBKVS/attachments/Praktikum/Aufgaben.pdf#page=11|Aufgaben S. 11, Hinweis 2]]).
