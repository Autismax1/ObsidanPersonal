---
modul: "[[Digitale Signalverarbeitung]]"
tags:
  - dsv/setup
---
# DSV Audio-Labor

Setup am eigenen PC (CachyOS, Windows im Dual-Boot), um DSV-Stoff und das MATLAB-Praktikum live mit Mikrofon und In-Ears auszuprobieren. Es wird **keine neue Hardware** gebraucht: Das Wave XLR ist das Audio-Interface fürs Mikrofon, der Topping DX3 Pro+ der Kopfhörerverstärker.

Windows-Variante: [[DSV Audio-Labor Windows]]

## Signalkette

```mermaid
flowchart LR
    M[Maono dynamisch] -- XLR --> W[Elgato Wave XLR]
    W -- USB --> P[PipeWire]
    Y[Blue Yeti X] -- USB --> P
    P -- Roh-Quelle --> L[MATLAB / Audacity / Friture / REW]
    P -. Alltag .-> E[EasyEffects-Quelle]
    L --> C[Kanäle System/Gaming/Browser/Music/Chat]
    C --> D[Topping DX3 Pro+]
    D --> K[Kiwi Ears Cadenza 2]
```

Für DSV gilt: Programme greifen **direkt auf das Hardware-Mikrofon** zu, nicht auf die EasyEffects-Quelle.

## Ist-Stand (geprüft 12.12.2026)

| Was | Stand | Für DSV |
| --- | --- | --- |
| Standard-Mikrofon | `Elgato Wave XLR Mono` (Hardware) | ✅ Schon roh, solange ein Programm nicht „Easy Effects Source“ wählt |
| Virtuelle Kanäle | Eigene PipeWire-Loopbacks (`ch_system`, `ch_gaming`, `ch_browser`, `ch_music`, `ch_chat`) + WirePlumber-Routing-Skript | ✅ Betreffen nur die Wiedergabe, das Mikrofon bleibt unberührt |
| Ausgabe | Alle Kanäle → DX3 Pro+ → Cadenza 2 | ✅ |
| Abtastraten | Nur 48 kHz erlaubt | ❌ Schritt 1 unten |
| Puffer (Quantum) | 1024 Samples ≈ 21 ms | ⚠️ Für Live-Schleifen Schritt 2 unten |
| Programme | Audacity, qpwgraph, pavucontrol, EasyEffects vorhanden | ❌ Friture, Sonic Visualiser, REW, MATLAB fehlen |

Konfiguration der Kanäle: `~/.config/pipewire/pipewire.conf.d/50-wavelink-channels.conf`, Routing: `~/.local/share/wireplumber/scripts/linking/find-channel-target.lua`.

## Muss ich die Mic-Effekte entfernen?

Nein, löschen musst du nichts. Für DSV-Aufnahmen muss das Signal aber **roh** sein, sonst misst du die Effekte statt deines eigenen Algorithmus. Die Effekte sitzen an zwei Stellen:

| Ebene | Was | Für DSV | Wie |
| --- | --- | --- | --- |
| Hardware (Wave XLR) | Clipguard, Low Cut (80/120 Hz), Gain Lock | Clipguard und Low Cut **aus** | Nur unter Windows in Wave Link änderbar, dann *Save Settings To Hardware* |
| EasyEffects | Preset `WaveXLR-Voice`: Rauschunterdrückung, Gate, Kompressor, EQ, Limiter | **umgehen** | Im Programm die Hardware-Quelle wählen, nicht „Easy Effects Source“ |

**Hardware-Effekte:** Sie bleiben im Wave XLR gespeichert, egal welches OS läuft. Der Low Cut entfernt alles unter 80 bzw. 120 Hz. Clipguard senkt bei Übersteuerung heimlich den Pegel. Beides verfälscht Spektren und Frequenzgänge. Unter Linux lässt sich ihr Zustand **nicht auslesen**, nur per Roh-Test erkennen.
- Empfehlung: einmal Windows booten, beides ausschalten und auf die Hardware speichern.
- Den Low Cut fürs Streaming/Discord kannst du stattdessen im EasyEffects-Preset als Hochpass nachbauen. Dann bleibt er im Alltag und ist für DSV trotzdem weg.

**EasyEffects:** Die Effekt-Kette bleibt für den Alltag bestehen. Optional ein zweites Preset „DSV Roh“ anlegen, in dem alles aus ist, falls ein Programm die Quelle nicht frei wählen lässt.

**Yeti X:** Die Blue-VO!CE-Effekte laufen in Logitech G HUB, das es unter Linux nicht gibt. Unter Linux ist der Yeti X also schon roh.

### Test: Ist das Signal roh?
Automatisch: `python scripts/dsv_rohtest.py` (Details und Einrichtung: [[DSV Audio-Labor Windows#Roh-Test als Skript]]). Von Hand:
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
| Abtastrate | **48 oder 96 kHz** (kein 44,1 kHz) | 48 kHz |
| Bittiefe | 24 bit | 24 bit |
| Einsatz | Live-Verarbeitung: Filter, Echo, Kammfilter. Liefert ein „trockenes“ Signal für Faltung | Messen und Analysieren: Spektren, Spektrogramme, Raum-Impulsantwort (Klatschen), hohe und leise Töne |

Der Yeti X ist normalerweise nicht eingesteckt. Vor dem Versuch anstecken und in `wpctl status` prüfen, ob er als Quelle erscheint.

**Versuche mit 44,1 kHz:** Das Mikrofon kann es nicht, PipeWire rechnet dann auf der Aufnahmeseite um. Für Abtastraten-Versuche lieber mit 48 kHz aufnehmen und in MATLAB/Audacity selbst umrechnen; dann weißt du, was passiert.

## Hören: In-Ears am DX3 Pro+

Die **Kiwi Ears Cadenza 2** hängen am **Topping DX3 Pro+**. Das Wave XLR wird nur als Mikrofon-Interface benutzt, sein Monitor-Mix spielt dadurch keine Rolle.

> [!warning] Gehörschutz
> Die Cadenza 2 sind empfindlich, der DX3 Pro+ ist kräftig und steht softwareseitig auf 100 %. Ein instabiles IIR-Filter oder ein Fehler in der Live-Schleife erzeugt Vollpegel-Rauschen direkt im Ohr.
> - Vor jedem Live-Test die Lautstärke am DX3 **herunterdrehen**, erst danach langsam hoch.
> - In-Ears erst einsetzen, wenn die Schleife läuft und leise ist.
> - In der Live-Schleife einen Begrenzer einbauen (siehe Code unten).

**Rückkopplung:** Mit In-Ears praktisch ausgeschlossen, da sie abdichten. Keine Lautsprecher bei Live-Verarbeitung.

**Zwei Geräte, zwei Clocks:** Mikrofon (Wave XLR) und Ausgabe (DX3) laufen mit getrennten Clocks. PipeWire gleicht das automatisch aus. Für MATLAB und Live-Schleifen ist das egal. Für **REW** nicht: REW braucht Ein- und Ausgabe am selben Gerät für exaktes Timing, siehe REW unten.

**Monitor-Mix am Wave XLR** (nur relevant, wenn die In-Ears doch am Wave XLR hängen): Drehrad drücken schaltet durch *Gain → Kopfhörer-Lautstärke → Monitor-Mix*. Mix ganz auf PC-Signal stellen, sonst hörst du das Rohsignal zusätzlich zum bearbeiteten.

**Beide Mics gleichzeitig:** möglich, aber jedes hat eine eigene Clock, die Aufnahmen driften über längere Zeit leicht auseinander. Für zeitkritische Versuche nur ein Mic nutzen.

## Einrichtung unter CachyOS

### 1. PipeWire: Abtastrate nicht heimlich umrechnen
PipeWire rechnet derzeit alles auf 48 kHz um (`clock.allowed-rates = [ 48000 ]`). Für Versuche mit anderen Raten soll es die Rate stattdessen umschalten. Der DX3 kann 44,1 bis 768 kHz, das Wave XLR nur 48 und 96 kHz:

```bash
cat > ~/.config/pipewire/pipewire.conf.d/10-dsv-rates.conf <<'EOF'
context.properties = {
    default.clock.rate          = 48000
    default.clock.allowed-rates = [ 44100 48000 96000 ]
}
EOF
systemctl --user restart pipewire pipewire-pulse wireplumber
```

Prüfen: `pw-metadata -n settings` (Zeile `clock.allowed-rates`), aktuelle Rate in `pw-top` (Spalte RATE).

### 2. Puffer für Live-Schleifen verkleinern
Standard sind 1024 Samples (≈ 21 ms). Für die Live-Schleife nur während der Sitzung kleiner stellen, ohne Neustart:

```bash
pw-metadata -n settings 0 clock.force-quantum 256   # ≈ 5 ms
pw-metadata -n settings 0 clock.force-quantum 0     # zurück auf automatisch
```

Knackser oder Aussetzer → Wert verdoppeln. Die Gesamtlatenz ist Quantum + MATLAB-Blockgröße `N`.

### 3. Programme installieren
Vorhanden: Audacity, qpwgraph, pavucontrol, EasyEffects. Es fehlen:

```bash
sudo pacman -S sonic-visualiser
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

**Routing:** Dein WirePlumber-Skript ordnet Programme nach Binary zu. MATLAB und Audacity landen im Kanal **System**, REW (Java) im Kanal **Gaming**. Beides geht zum DX3, nur über einen zusätzlichen Loopback.

### 4. MATLAB
- [ ] Mit der Uni-Lizenz von MathWorks herunterladen, Linux-Installer
- [ ] Toolboxen: **Signal Processing Toolbox**, **DSP System Toolbox**, **Audio Toolbox**
- [ ] Prüfen, ob die Uni-Lizenz die Audio Toolbox enthält. Ohne sie geht nur Aufnehmen/Abspielen (`audiorecorder`, `sound`), keine Live-Verarbeitung

**MATLAB auf CachyOS:** Arch-basierte Systeme werden offiziell nicht unterstützt. Typische Probleme: Konflikte mit mitgelieferten Bibliotheken (oft `libstdc++` – die MATLAB-eigene Kopie umbenennen, dann nimmt MATLAB die vom System) und Grafikfehler. Wenn es nicht stabil läuft: MATLAB-Teil unter [[DSV Audio-Labor Windows|Windows]] machen. MATLAB Online ist keine Alternative, es kommt nicht an lokale Audiogeräte.

**Geräteauswahl:** MATLAB greift unter Linux über **ALSA** auf Audio zu (`pipewire-alsa` ist installiert). Wichtig:
- Das Gerät **`pipewire`** bzw. **`default`** wählen. Das ist das Standard-Mikrofon von PipeWire, also bereits das rohe Wave XLR.
- **Nicht** das direkte Hardware-Gerät (`hw:…`, „Elgato Wave XLR“) wählen: PipeWire hält es schon belegt, MATLAB meldet dann „device busy“.
- Für den Yeti X vorher das Standard-Mikrofon umstellen: `wpctl status` → ID ablesen → `wpctl set-default <ID>`.

Geräte anzeigen:
```matlab
getAudioDevices(audioDeviceReader)   % Audio Toolbox
audiodevinfo                         % ohne Toolbox
```

**Ohne Audio Toolbox – aufnehmen und anhören:**
```matlab
fs = 48000;
r = audiorecorder(fs, 24, 1);  % 24 bit: besser für leise Signale und Rauschmessungen
recordblocking(r, 5);          % 5 s aufnehmen
x = getaudiodata(r);
sound(x, fs);
```

**Mit Audio Toolbox – Live-Schleife (Tiefpass 1 kHz):**
```matlab
fs = 48000; N = 512;           % N = Blockgröße -> Latenz N/fs
rx = audioDeviceReader(SampleRate=fs, SamplesPerFrame=N, NumChannels=1, Device="default");
tx = audioDeviceWriter(SampleRate=fs, Device="default");
[b, a] = butter(4, 1000/(fs/2));
z = [];
verloren = 0;
disp("Läuft 20 s – Lautstärke am DX3 erst niedrig!")
tic
while toc < 20
    [x, overrun] = rx();
    verloren = verloren + overrun;
    [y, z] = filter(b, a, x, z); % z trägt den Filterzustand von Block zu Block
    y = max(min(y, 0.5), -0.5);  % Begrenzer: schützt die Ohren bei instabilem Filter
    tx(y);
end
release(rx); release(tx);
fprintf("Verlorene Samples: %d\n", verloren)   % > 0 → N oder Quantum erhöhen
```
Gerätenamen exakt so übernehmen, wie `getAudioDevices` sie anzeigt.

### 5. REW
- Für Sweep-Messungen Ein- und Ausgabe am **selben Gerät**: In-Ears dafür ans **Wave XLR** stecken, Monitor-Mix ganz auf PC.
- Raum-Frequenzgang braucht einen Lautsprecher; mit In-Ears geht nur die Raum-Impulsantwort per Klatschen.
- Keins der Mics ist ein kalibriertes Messmikrofon. Gemessene Frequenzgänge enthalten immer das Mikrofon, also nur **relativ** vergleichen.

### 6. Windows (nur einmalig)
- [ ] Wave Link: Clipguard aus, Low Cut aus, Gain einstellen
- [ ] *Save Settings To Hardware*
- [ ] Optional: Firmware-Update für das Wave XLR

Details: [[DSV Audio-Labor Windows]]

## Checkliste Erstinbetriebnahme
- [ ] Hardware-Effekte am Wave XLR aus (Windows)
- [ ] PipeWire-Raten konfiguriert
- [ ] Fehlende Programme installiert (Friture, Sonic Visualiser, REW)
- [ ] MATLAB mit Toolboxen installiert, Lizenz geprüft, läuft stabil
- [ ] Roh-Test bestanden (Maono und Yeti X)
- [ ] Live-Schleife läuft, Tiefpass hörbar, keine verlorenen Samples

## Idee: DSV-Modus per Stream-Deck-Taste
Das Stream Deck läuft schon mit **StreamController** (Plugins: OSPlugin, BetterVolumeMixer, OBSPlugin, Key Light). Eine Taste mit dem **OSPlugin** kann ein Skript starten, das das Labor in den Arbeitszustand bringt.

Machbar:
- Hardware-Mikrofon als Standard setzen (`wpctl set-default`)
- Kleines Quantum setzen, beim Beenden zurück auf 0
- Programme starten (MATLAB, Audacity, Friture, …)
- Optional DX3-Lautstärke in PipeWire auf einen sicheren Wert senken (`wpctl set-volume <ID> 0.3`)

Nicht machbar: prüfen, ob Low Cut und Clipguard aus sind. Diese Einstellungen sind unter Linux nicht auslesbar. Die Taste kann nur an den Roh-Test erinnern.

Skizze (ungetestet):
```bash
#!/bin/sh
# DSV-Modus an
wpctl set-default "$(pw-dump | jq -r '.[] | select(.info.props["node.name"]? | test("alsa_input.usb-Elgato_Systems_Elgato_Wave_XLR")) | .id')"
pw-metadata -n settings 0 clock.force-quantum 256
audacity & friture &
notify-send "DSV-Modus" "Roh-Test machen, Lautstärke am DX3 niedrig!"
```

## Offene Fragen
- Enthält die Uni-Lizenz die Audio Toolbox?
- Läuft MATLAB stabil auf CachyOS, oder MATLAB-Teil unter Windows?
