---
modul: "[[Digitale Signalverarbeitung]]"
tags:
  - dsv/setup
---
# DSV Audio-Labor

Setup am eigenen PC (CachyOS, Windows im Dual-Boot), um DSV-Stoff und das MATLAB-Praktikum live mit Mikrofon und Kopfhörer auszuprobieren. Es wird **keine neue Hardware** gebraucht: Das Wave XLR ist bereits das Audio-Interface.

## Signalkette

```mermaid
flowchart LR
    M[Maono dynamisch] -- XLR --> W[Elgato Wave XLR]
    W -- USB --> P[PipeWire]
    Y[Blue Yeti X] -- USB --> P
    P -- Roh-Quelle --> L[MATLAB / Audacity / Friture / REW]
    P -. Alltag .-> E[EasyEffects + Pipeweaver]
    L --> P
    P --> K[Kopfhörer am Wave XLR]
```

Für DSV gilt: Programme greifen **direkt auf das Hardware-Gerät** zu, nicht auf die Effekt- oder Pipeweaver-Kanäle.

## Muss ich die Mic-Effekte entfernen?

Nein, löschen musst du nichts. Für DSV-Aufnahmen muss das Signal aber **roh** sein, sonst misst du die Effekte statt deines eigenen Algorithmus. Die Effekte sitzen an drei Stellen:

| Ebene | Was | Für DSV | Wie |
| --- | --- | --- | --- |
| Hardware (Wave XLR) | Clipguard, Low Cut (80/120 Hz), Gain Lock | Clipguard und Low Cut **aus** | Nur unter Windows in Wave Link änderbar, dann *Save Settings To Hardware* |
| EasyEffects | Rauschunterdrückung, Gate, Kompressor, EQ, Limiter | **umgehen** | Im Programm die Hardware-Quelle wählen, nicht „Easy Effects Source“ |
| Pipeweaver | Virtuelle Kanäle | **umgehen** | Ebenfalls die Hardware-Quelle wählen |

**Hardware-Effekte:** Sie bleiben im Wave XLR gespeichert, egal welches OS läuft. Der Low Cut entfernt alles unter 80 bzw. 120 Hz. Clipguard senkt bei Übersteuerung heimlich den Pegel. Beides verfälscht Spektren und Frequenzgänge.
- Empfehlung: einmal Windows booten, beides ausschalten und auf die Hardware speichern.
- Den Low Cut fürs Streaming/Discord kannst du stattdessen in EasyEffects als Hochpass nachbauen. Dann bleibt er im Alltag und ist für DSV trotzdem weg.

**EasyEffects:** Die Effekt-Kette bleibt für den Alltag bestehen. Optional ein zweites Preset „DSV Roh“ anlegen, in dem alles aus ist, falls ein Programm die Quelle nicht frei wählen lässt.

**Yeti X:** Die Blue-VO!CE-Effekte laufen in Logitech G HUB, das es unter Linux nicht gibt. Unter Linux ist der Yeti X also schon roh.

### Test: Ist das Signal roh?
- [ ] 5 s aufnehmen mit Sprechpausen. In den Pausen muss leises **Rauschen** bleiben. Exakt Stille (flache Null-Linie) heißt: Noise Gate ist aktiv.
- [ ] Spektrum ansehen (Audacity: *Analyse → Frequenzanalyse*). Unter 80–120 Hz darf es nicht abrupt abfallen, sonst ist der Low Cut noch an.
- [ ] Laut sprechen: Pegel geht bis zum Clipping, ohne dass er automatisch zurückgeregelt wird. Dann ist Clipguard aus.

## Einstellungen pro Mikrofon

| | Maono (dynamisch, Wave XLR) | Blue Yeti X (Kondensator, USB) |
| --- | --- | --- |
| Gain | Hoch, am Wave-XLR-Drehrad. Spitzen bei ca. −12 dBFS | Am Yeti-Drehrad. Spitzen bei ca. −12 dBFS |
| Abstand | 5–10 cm, direkt besprechen | 20–50 cm, je nach Versuch |
| Richtcharakteristik | Fest (Niere) | Niere für Stimme, **Kugel** für Raum-Impulsantworten (Taste hinten) |
| Phantomspeisung | Nicht nötig, aus lassen | Entfällt (USB) |
| Abtastrate | 48 kHz | 48 kHz (Maximum des Yeti X) |
| Einsatz | Live-Verarbeitung: Filter, Echo, Kammfilter. Liefert ein „trockenes“ Signal für Faltung | Messen und Analysieren: Spektren, Spektrogramme, Raum-Impulsantwort (Klatschen), hohe und leise Töne |

**Kopfhörer:** am Wave XLR anschließen. Bei Live-Verarbeitung keine Lautsprecher benutzen, sonst gibt es Rückkopplung. Den Monitor-Mix am Wave XLR ganz auf PC-Signal stellen, sonst hörst du das Rohsignal zusätzlich zum bearbeiteten (genaue Bedienung am Gerät prüfen).

**Beide Mics gleichzeitig:** möglich, aber jedes hat eine eigene Clock, die Aufnahmen driften über längere Zeit leicht auseinander. Für zeitkritische Versuche nur ein Mic nutzen.

## Einrichtung unter CachyOS

### 1. PipeWire: Abtastrate nicht heimlich umrechnen
PipeWire rechnet standardmäßig alles auf 48 kHz um. Für Versuche mit 44,1 oder 96 kHz soll es die Rate stattdessen umschalten:

```bash
mkdir -p ~/.config/pipewire/pipewire.conf.d
cat > ~/.config/pipewire/pipewire.conf.d/10-dsv-rates.conf <<'EOF'
context.properties = {
    default.clock.rate          = 48000
    default.clock.allowed-rates = [ 44100 48000 96000 ]
}
EOF
systemctl --user restart pipewire pipewire-pulse wireplumber
```

Aktuelle Rate prüfen: `pw-top` (Spalte RATE).

### 2. Programme installieren
```bash
sudo pacman -S audacity sonic-visualiser qpwgraph
paru -S friture roomeqwizard
```
Paketnamen vor dem Installieren kurz prüfen (`pacman -Ss`, `paru -Ss`).

| Programm | Wofür |
| --- | --- |
| MATLAB | Praktikum, eigene Filter, Live-Verarbeitung |
| Audacity | Aufnehmen, Testtöne erzeugen, Spektrum, Abtastrate und Bittiefe ändern |
| Friture | Spektrum und Spektrogramm in Echtzeit |
| Sonic Visualiser | Aufnahmen genau analysieren |
| REW | Frequenzgang und Impulsantwort per Sinus-Sweep messen |
| qpwgraph | Audio-Verbindungen als Graph sehen und umstecken |

### 3. MATLAB
- [ ] Mit der Uni-Lizenz von MathWorks herunterladen, Linux-Installer
- [ ] Toolboxen: **Signal Processing Toolbox**, **DSP System Toolbox**, **Audio Toolbox**
- [ ] Prüfen, ob die Uni-Lizenz die Audio Toolbox enthält. Ohne sie geht nur Aufnehmen/Abspielen (`audiorecorder`, `sound`), keine Live-Verarbeitung

Geräte anzeigen:
```matlab
getAudioDevices(audioDeviceReader)   % Audio Toolbox
audiodevinfo                         % ohne Toolbox
```
Das Gerät mit „Wave XLR“ bzw. „Yeti X“ im Namen nehmen, nicht „Easy Effects“ oder Pipeweaver-Kanäle.

**Ohne Audio Toolbox – aufnehmen und anhören:**
```matlab
fs = 48000;
r = audiorecorder(fs, 16, 1);
recordblocking(r, 5);          % 5 s aufnehmen
x = getaudiodata(r);
sound(x, fs);
```

**Mit Audio Toolbox – Live-Schleife (Tiefpass 1 kHz):**
```matlab
fs = 48000; N = 512;           % N = Blockgröße -> Latenz N/fs
rx = audioDeviceReader(SampleRate=fs, SamplesPerFrame=N, NumChannels=1);
tx = audioDeviceWriter(SampleRate=fs);
[b, a] = butter(4, 1000/(fs/2));
z = [];
disp("Läuft 20 s – Kopfhörer auf!")
tic
while toc < 20
    x = rx();
    [y, z] = filter(b, a, x, z); % z trägt den Filterzustand von Block zu Block
    tx(y);
end
release(rx); release(tx);
```
Gerät bei Bedarf mit `Device="..."` an `audioDeviceReader` übergeben.

### 4. Windows (nur einmalig)
- [ ] Wave Link: Clipguard aus, Low Cut aus, Gain einstellen
- [ ] *Save Settings To Hardware*
- [ ] Optional: Firmware-Update für das Wave XLR

## Checkliste Erstinbetriebnahme
- [ ] Hardware-Effekte am Wave XLR aus (Windows)
- [ ] PipeWire-Raten konfiguriert
- [ ] Programme installiert
- [ ] MATLAB mit Toolboxen installiert, Lizenz geprüft
- [ ] Roh-Test bestanden (Maono und Yeti X)
- [ ] Live-Schleife läuft, Tiefpass hörbar

## Idee: DSV-Modus per Stream-Deck-Taste
Eine Taste auf dem Stream Deck startet das ganze Labor auf einmal: prüft, ob Low Cut und Clipguard am Wave XLR aus sind, schaltet die Mic-Effekte weg, öffnet und startet die nötigen Programme (MATLAB, Audacity, Friture, …) und bringt alles in den Zustand, in dem man direkt loslegen kann.

## Offene Fragen
- Enthält die Uni-Lizenz die Audio Toolbox?
- Wie genau wird der Monitor-Mix am Wave XLR umgestellt?
