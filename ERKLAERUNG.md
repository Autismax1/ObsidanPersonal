# P3 – Übertragungsfunktion und Nullstellen (Kerbfilter)

Diese Datei erklärt Praktikum 3 Schritt für Schritt: was jede Aufgabe will, wie man sie per Hand rechnet, wie man sie in MATLAB löst und wie man das Ergebnis deutet.

- Aufgabenblatt: `P3 UeT_NS.pdf`
- Lösung: `P3.m` (jeder `%%`-Abschnitt läuft auch einzeln)

P3 baut direkt auf P1 und P2 auf. Die Grundlagen stehen in `../P1/ERKLAERUNG.md` (Pole, Nullstellen, `freqz`) und `../P2/ERKLAERUNG.md` (Polwinkel und Polbetrag).

---

## 0. Was man für P3 wissen muss

### Die Übertragungsfunktion per Hand ausrechnen

Man setzt `z = e^(jΩ)` in `H(z)` ein. Der wichtigste Trick dabei: **den mittleren Exponenten ausklammern** und dann

```
e^(jΩ) + e^(−jΩ) = 2cos Ω
```

benutzen. Bei symmetrischen FIR-Filtern mit 3 Koeffizienten `[c  d  c]` klappt das immer:

```
H(Ω) = c + d·e^(−jΩ) + c·e^(−j2Ω) = e^(−jΩ) · (c·e^(jΩ) + d + c·e^(−jΩ)) = e^(−jΩ) · (d + 2c·cos Ω)
```

- `e^(−jΩ)` ist eine **Verzögerung um 1 Abtastwert** (linearer Phasengang).
- `(d + 2c·cos Ω)` ist reell und bestimmt den **Betrag**. Ist es negativ, kommt eine Phase von `π` dazu.

### Frequenzen umrechnen

```
Ω = 2π · f / fa                        (rad pro Abtastwert)
x-Achse in freqz = Ω/π = f / (fa/2)    (1 = fa/2)
```

Beispiel mit `fa = 300 Hz`: `f = 15 Hz` → `Ω = π/10` → im `freqz`-Plot bei `0.1`.

### Normierten Betragsgang zeichnen

`freqz` ohne Rückgabewerte zeichnet direkt. Will man selbst normieren, holt man sich die Werte:

```matlab
[H, w] = freqz(b, a, 1024);
plot(w/pi, 20*log10(abs(H) / max(abs(H))));   % Maximum = 0 dB
ylim([-50 50]);
```

---

## Aufgabe 1 – Rückblick auf P1

```
h1 = [1  2 1]  →  H1(z) = (1 + z⁻¹)²   Nullstellen doppelt bei z = −1  →  Tiefpass
h2 = [1 −2 1]  →  H2(z) = (1 − z⁻¹)²   Nullstellen doppelt bei z = +1  →  Hochpass
```

**Per Hand** mit der Formel aus Abschnitt 0 (`c = 1`, `d = ±2`):

```
H1(Ω) = e^(−jΩ) · (2 + 2cos Ω) =  4cos²(Ω/2) · e^(−jΩ)
H2(Ω) = e^(−jΩ) · (2cos Ω − 2) = −4sin²(Ω/2) · e^(−jΩ)
```

| | Betrag bei `f = 0` | Betrag bei `fa/2` | Phase |
|---|---|---|---|
| H1 | 4 (+12 dB) | 0 | `−Ω` |
| H2 | 0 | 4 (+12 dB) | `−Ω + π` |

Das stimmt mit den `freqz`-Plots überein. Dort ist die Phase auf ±180° gefaltet, deshalb sieht man Sprünge statt einer Geraden.

---

## Aufgabe 2 – Pole dazunehmen

Jetzt bekommen beide Systeme einen Nenner mit einem Pol bei

```
z∞ = 0.8 · e^(j5π/6)
```

### (a) Nennerkoeffizienten bestimmen

**Reellwertig** heißt: Zu jedem komplexen Pol gehört auch sein konjugierter Partner `0.8 · e^(−j5π/6)`. Sonst wären die Koeffizienten komplex.

```
A(z) = (1 − p·z⁻¹)(1 − p*·z⁻¹)
     = 1 − (p + p*)·z⁻¹ + p·p*·z⁻²
     = 1 − 2·|p|·cos(5π/6)·z⁻¹ + |p|²·z⁻²
```

Zahlen einsetzen (`cos(5π/6) = −√3/2 ≈ −0.866`):

```
a1 = −2 · 0.8 · (−0.866) = +1.3856
a2 = 0.8² = 0.64

a = [1  1.3856  0.64]
```

In MATLAB geht das ohne Handrechnung mit `poly` (macht aus Nullstellen ein Polynom):

```matlab
p = 0.8*exp(1j*5*pi/6);
a = real(poly([p conj(p)]));     % real() entfernt Rundungsreste ~1e-17
```

Dann zeichnen:

```matlab
Ha: b = [1 2 1],  a = [1 1.3856 0.64]
Hb: b = [1 -2 1], a = [1 1.3856 0.64]
```

`P3.m` nutzt dafür die Hilfsfunktion `plotSystem(b, a, name)`. Sie zeichnet PN-Diagramm, normierten Betrag (mit `ylim([-50 50])`) und Phase in ein Bild und gibt `max|H|` aus.

**Was zeigen die Plots?**

Der Polwinkel `5π/6` liegt im `freqz`-Plot bei `5/6 ≈ 0.83`, also bei hohen Frequenzen (≈ 125 Hz bei `fa = 300 Hz`). Ein Pol nahe am Einheitskreis **hebt die Frequenzen in seiner Richtung an**.

| System | Nullstellen | Pole | Ergebnis | `max|H|` |
|---|---|---|---|---|
| Ha | bei `z = −1` (löschen hohe f) | bei 0.83 (heben hohe f an) | Pole **arbeiten gegen** den Tiefpass. Das Maximum liegt nicht mehr bei `f = 0`, sondern bei ≈ 0.78. Bei `fa/2` bleibt trotzdem 0, weil die Nullstellen dort sitzen. | 1.77 |
| Hb | bei `z = +1` (löschen tiefe f) | bei 0.83 (heben hohe f an) | Pole **verstärken** den Hochpass: starke Resonanzspitze bei ≈ 0.85, steilere Flanke. | 21.0 (≈ +26 dB) |

**Aussage:** Pole verschieben die Charakteristik. Passen sie zur Filterart (Hochpass + Pole bei hohen f), wird das Filter schärfer. Passen sie nicht (Tiefpass + Pole bei hohen f), wird die Charakteristik verwässert.

### (b) Die Wirkung umdrehen

Damit die Pole bei tiefen statt bei hohen Frequenzen wirken, spiegelt man sie an der imaginären Achse:

```
5π/6  →  π − 5π/6 = π/6          z∞ = 0.8 · e^(±jπ/6)
```

Das entspricht dem Ersetzen von `z` durch `−z`: Es dreht nur das Vorzeichen von `a1`.

```
a = [1  −1.3856  0.64]
```

Polwinkel jetzt `π/6` → im Plot bei `0.167` (≈ 25 Hz).

**Verifikation mit Aufgabe (a):** Die Ergebnisse tauschen genau die Rollen:

| System | Wirkung jetzt | `max|H|` |
|---|---|---|
| Ha | Tiefpass wird **verstärkt** (Resonanz bei tiefen f) | 21.0 |
| Hb | Hochpass wird **abgeschwächt** | 1.77 |

---

## Aufgabe 3 – Ein Signal und ein Kerbfilter

### Das Signal

```
s(iT) = sin(2π·F1·iT) + sin(2π·F2·iT)
fa = 300 Hz,  F1 = 15 Hz,  F2 = 30 Hz,  t ∈ [0, 0.3)
```

> Auf dem Blatt steht `F2 = 2·F0`. Ein `F0` gibt es nicht; gemeint ist sehr wahrscheinlich `F2 = 2·F1 = 30 Hz`.

```matlab
fa = 300; T = 1/fa;
t = 0:T:0.3-T;            % 0.3 selbst gehört nicht dazu → 90 Abtastwerte
s1 = sin(2*pi*15*t);
s2 = sin(2*pi*30*t);
s = s1 + s2;
```

### (a) Signal und Spektrum

```matlab
plot(t, s, '-x');
freqz(s, 1);              % Signal als "FIR-Filter" → zeigt sein Spektrum
subplot(2,1,1); ylim([-50 50]);
```

Wo liegen die Sinusanteile im `freqz`-Plot?

```
F1: 15 / 150 = 0.1
F2: 30 / 150 = 0.2
```

Die Spitzen sind **breit und haben Nebenkeulen** (Leckeffekt). Grund: Das Signal ist nur 0.3 s lang, das sind bei 15 Hz nur 4,5 Perioden. Ein kurzes Zeitfenster bedeutet eine unscharfe Frequenz.

### (b) FIR-Filter 2. Ordnung, das F1 entfernt

**Idee:** Eine Nullstelle **genau auf dem Einheitskreis** beim Winkel von F1 löscht diese Frequenz komplett. Wegen „reellwertig“ braucht man wieder ein konjugiertes Paar.

```
Ω1 = 2π · 15 / 300 = π/10

H(z) = (1 − e^(jΩ1)·z⁻¹)(1 − e^(−jΩ1)·z⁻¹)
     = 1 − 2cos(Ω1)·z⁻¹ + z⁻²
     = 1 − 1.9021·z⁻¹ + z⁻²
```

Es ist die gleiche Rechnung wie beim Nenner in Aufgabe 2, nur mit Betrag 1 und als **Zähler**. So ein Filter heißt **Kerbfilter** (Notch-Filter).

```matlab
W1 = 2*pi*15/300;
h = [1 -2*cos(W1) 1];     % [1 -1.9021 1]
```

### (c) Impulsantwort und Übertragungsfunktion

Bei einem FIR-Filter **sind die Koeffizienten die Impulsantwort**: `h[0] = 1`, `h[1] = −1.9021`, `h[2] = 1`.

```matlab
stem(0:2, h, 'filled');
zplane(h, 1);
freqz(h, 1);
```

Mit der Formel aus Abschnitt 0 (`c = 1`, `d = −2cos Ω1`):

```
H(Ω) = e^(−jΩ) · (2cos Ω − 2cos Ω1)
```

| Frequenz | Rechnung | `H` (ohne `e^(−jΩ)`) |
|---|---|---|
| 0 Hz | `2 − 1.9021` | 0.098 |
| 15 Hz (F1) | `2cos(π/10) − 2cos(π/10)` | **0** ✔ |
| 30 Hz (F2) | `2cos(π/5) − 2cos(π/10) = 1.618 − 1.902` | **−0.284** |
| 150 Hz (fa/2) | `−2 − 1.9021` | −3.90 |

Das Filter löscht F1, hat aber **nicht überall Verstärkung 1**. Es ist eher ein Hochpass mit einer Kerbe bei 0.1.

### (d) Filtern und mit s2 vergleichen

```matlab
y = filter(h, 1, s);
plot(t, y, '-x', t, s2, '--o');
legend('y', 's_2');
```

F1 ist weg, aber `y` sieht trotzdem nicht aus wie `s2`. Die vier Gründe:

1. **Amplitude:** Bei 30 Hz ist `|H| = 0.284`, also ist `y` nur etwa ein Viertel so groß.
2. **Vorzeichen:** `H(F2)` ist negativ → Phasendrehung um π → `y` steht „auf dem Kopf“.
3. **Verzögerung:** Der Faktor `e^(−jΩ)` verschiebt alles um **1 Abtastwert** (= 3,3 ms).
4. **Einschwingen:** Die ersten 2 Ausgangswerte stimmen nicht, weil das Filter mit leerem Speicher startet (vor `t = 0` nimmt es Nullen an).

**Gegenprobe** (steht auch in `P3.m`): Teilt man `y` durch `H(F2) = −0.284` und schiebt es um 1 Abtastwert zurück, liegt es ab dem 2. Wert exakt auf `s2` (Abweichung ≈ 10⁻¹⁴).

```matlab
W2 = 2*pi*30/300;
H2 = 2*cos(W2) - 2*cos(W1);                 % -0.2841
plot(t(1:end-1), y(2:end)/H2, t(1:end-1), s2(1:end-1));
```

---

## Merksätze aus P3

1. Symmetrisches FIR `[c d c]` → `H(Ω) = e^(−jΩ)·(d + 2c·cos Ω)`: 1 Abtastwert Verzögerung, reeller Betragsteil.
2. Reellwertiges System → komplexe Pole/Nullstellen immer als konjugiertes Paar → `[1  −2r·cos θ  r²]`.
3. Pole spiegeln (`θ → π − θ`, d. h. Vorzeichen von `a1` umdrehen) vertauscht die Wirkung bei tiefen und hohen Frequenzen.
4. Nullstelle auf dem Einheitskreis = Frequenz wird komplett gelöscht (Kerbfilter).
5. Ein einfaches Kerbfilter löscht eine Frequenz, verändert aber auch alle anderen in Betrag, Vorzeichen und Laufzeit.
6. Kurzes Signal → breite Spektrallinien (Leckeffekt).
