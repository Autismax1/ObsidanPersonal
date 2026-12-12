---
modul: "[[Digitale Signalverarbeitung]]"
tags:
  - dsv/setup
---
# DSV Audio-Labor Windows

Windows-Variante von [[DSV Audio-Labor]]. Hauptsetup bleibt CachyOS; Windows ist der Ausweg, wenn MATLAB unter Linux nicht stabil läuft, und wird einmalig gebraucht, um die Hardware-Effekte am Wave XLR auszuschalten.

Mikrofone, Pegel, Roh-Test und Gehörschutz gelten genauso wie in [[DSV Audio-Labor]]. Hier steht nur, was unter Windows anders ist.

## Linux oder Windows?

| | Windows | CachyOS |
| --- | --- | --- |
| MATLAB | Offiziell unterstützt, installiert ohne Tricks | Nicht offiziell unterstützt, evtl. Workarounds |
| Wave-XLR-Einstellungen | Direkt in Wave Link sichtbar und änderbar | Nicht auslesbar |
| Roh-Signal | Hardware-Gerät wählen, nicht die Wave-Link-Kanäle | Hardware-Quelle ist schon Standard |
| Abtastrate | Windows rechnet im geteilten Modus auf die eingestellte Rate um | PipeWire schaltet um (nach Einrichtung) |
| Latenz | Gering nur mit WASAPI exklusiv oder ASIO | Über Quantum einstellbar |
| Alltags-Setup | Neu booten, Kanäle und StreamController fehlen | Alles schon da |

**Fazit:** Unter Linux arbeiten. Windows für die Hardware-Einstellungen und als Ausweg für MATLAB.

## Signalkette

```mermaid
flowchart LR
    M[Maono dynamisch] -- XLR --> W[Elgato Wave XLR]
    W -- USB --> H[Windows-Audio]
    Y[Blue Yeti X] -- USB --> H
    H -- Hardware-Gerät --> L[MATLAB / Audacity / Friture / REW]
    H -. Alltag .-> WL[Wave Link Mixe]
    L --> D[Topping DX3 Pro+]
    D --> K[Kiwi Ears Cadenza 2]
```

## Ist-Stand auf diesem PC (12.12.2026)

| Punkt | Stand | Zu tun |
| --- | --- | --- |
| Wave XLR | Treiber 6.16, Wave Link 3.5 läuft | Clipguard, Low Cut, Voice Focus **sind an** → ausschalten |
| Wave XLR Format | Mic 24 bit / 48 kHz | – |
| DX3 Pro+ | Windows-Treiber, kein ASIO, 32 bit / 48 kHz, Raumklang aus | – |
| Yeti X | Nicht angeschlossen, nur bei Bedarf | Beim Anstecken Abschnitt 2 und 3 durchgehen |
| G HUB | Nicht installiert | – |
| Ducking (Kommunikation) | Windows-Standard (−80 %) | „Nichts unternehmen“ setzen |
| Programme | Keins installiert (MATLAB, Audacity, Friture, Sonic Visualiser, REW) | Installieren |
| Stream Deck | Elgato-Software 8.0 installiert | – |

## 1. Wave XLR: Hardware-Effekte aus (einmalig)
- [ ] Wave Link installieren bzw. aktualisieren
- [ ] Clipguard **aus**, Low Cut **aus**, Voice Focus **aus**, Gain einstellen
- [ ] *Save Settings To Hardware* – gilt danach auch unter Linux
- [ ] Optional: Firmware-Update für das Wave XLR

**Wave Link umgehen:** Wave Link 3 legt viele virtuelle Geräte an („Elgato Virtual Audio“: Stream Mix, Personal Mix, Chat Mix, Wave Mic 2–4, Aux …). Die Mic-Effekte (VSTs) in Wave Link wirken nur auf diese Mixe. Für DSV im Programm immer das **Hardware-Gerät** wählen: „Mic In (2- Elgato Wave:XLR)“, nicht „… (Elgato Virtual Audio)“. Das „2-“ heißt, Windows hat das Gerät ein zweites Mal angelegt (z. B. anderer USB-Port) – der Name kann sich beim Umstecken ändern.

## 2. Yeti X: Blue VO!CE aus
Die Effekte laufen in **Logitech G HUB**. Dort für den Yeti X Blue VO!CE ausschalten, oder G HUB gar nicht erst installieren (aktuell nicht installiert). Der Yeti X wird nur bei Bedarf angesteckt – dann Abschnitt 3 für ihn durchgehen.

## 3. Windows-Soundeinstellungen
Für jedes benutzte Gerät (Wave XLR, Yeti X, DX3 Pro+): *Einstellungen → System → Sound → Gerät → Eigenschaften*.
- [ ] **Audioverbesserungen aus** (sonst greift Windows selbst ins Signal ein)
- [ ] Mikrofon: **Sprachklarheit (Voice Clarity) aus**, falls die Option angezeigt wird – das ist Windows' eigener Sprachfilter, getrennt von Voice Focus in Wave Link
- [ ] Format: 48 000 Hz – Wave XLR 24 bit (auch 96 000 Hz möglich, kein 44 100 Hz), DX3 Pro+ 32 bit (für die Ausgabe gleichwertig)
- [ ] Raumklang **aus** (DX3 Pro+: zeigt nur Raumklang, keinen Schalter für Audioverbesserungen)
- [ ] „Anwendungen die exklusive Kontrolle erlauben“ **an** (für WASAPI exklusiv)
- [ ] *Systemsteuerung → Sound → Kommunikation*: „Nichts unternehmen“ (sonst senkt Windows bei Discord andere Lautstärken)

**DX3 Pro+:** Windows bringt einen USB-Audio-Treiber mit, das reicht. Der Topping-Treiber ist nur für **ASIO** nötig (geringste Latenz).

## 4. Programme installieren

| Programm | Wofür | Quelle |
| --- | --- | --- |
| MATLAB | Praktikum, eigene Filter, Live-Verarbeitung | MathWorks, Uni-Lizenz |
| Audacity | Aufnehmen, Testtöne, Spektrum | audacityteam.org |
| Friture | Spektrum und Spektrogramm in Echtzeit | friture.org |
| Sonic Visualiser | Aufnahmen genau analysieren | sonicvisualiser.org |
| REW | Frequenzgang und Impulsantwort per Sinus-Sweep | roomeqwizard.com |

Alternativ per `winget search <Name>`.

## 5. MATLAB
- [ ] Toolboxen: **Signal Processing Toolbox**, **DSP System Toolbox**, **Audio Toolbox**
- [ ] Prüfen, ob die Uni-Lizenz die Audio Toolbox enthält

**Treiber:** `audioDeviceReader` kann unter Windows `DirectSound` (Standard, höhere Latenz), `WASAPI` und `ASIO`.
- WASAPI: gute Wahl, wenn exklusive Kontrolle erlaubt ist.
- ASIO: nur, wenn ein ASIO-Treiber installiert ist (z. B. vom DX3). Ein ASIO-Gerät deckt aber nur ein Gerät ab – Mikrofon am Wave XLR und Ausgabe am DX3 gehen damit nicht zusammen.

```matlab
getAudioDevices(audioDeviceReader(Driver="WASAPI"))
```

**Live-Schleife (Tiefpass 1 kHz):**
```matlab
fs = 48000; N = 512;           % N = Blockgröße -> Latenz N/fs
rx = audioDeviceReader(Driver="WASAPI", SampleRate=fs, SamplesPerFrame=N, NumChannels=1, ...
                       Device="Mic In (2- Elgato Wave:XLR)");
tx = audioDeviceWriter(Driver="WASAPI", SampleRate=fs, Device="Lautsprecher (DX3 Pro+)");
[b, a] = butter(4, 1000/(fs/2));
z = [];
verloren = 0;
disp("Läuft 20 s – Lautstärke am DX3 erst niedrig!")
tic
while toc < 20
    [x, overrun] = rx();
    verloren = verloren + overrun;
    [y, z] = filter(b, a, x, z);
    y = max(min(y, 0.5), -0.5);  % Begrenzer: schützt die Ohren bei instabilem Filter
    tx(y);
end
release(rx); release(tx);
fprintf("Verlorene Samples: %d\n", verloren)
```
Gerätenamen exakt so übernehmen, wie `getAudioDevices` sie anzeigt.

## 6. REW
- Ein- und Ausgabe am **selben Gerät**: In-Ears ans Wave XLR, Monitor-Mix ganz auf PC (Drehrad drücken: *Gain → Lautstärke → Mix*).
- Treiber in REW: WASAPI exklusiv oder ASIO, nicht „Java“-Standardgeräte.
- Kein kalibriertes Messmikrofon → Frequenzgänge nur relativ vergleichen.

## Checkliste
- [ ] Clipguard, Low Cut, Voice Focus am Wave XLR aus und gespeichert
- [ ] Blue VO!CE aus (falls G HUB installiert)
- [ ] Audioverbesserungen und Sprachklarheit aus, 48 kHz (Wave XLR 24 bit, DX3 32 bit)
- [ ] Ducking auf „Nichts unternehmen“
- [ ] Programme installiert
- [ ] MATLAB mit Toolboxen, Lizenz geprüft
- [ ] Roh-Test bestanden: `scripts/dsv_rohtest.py` ohne ❌ (oder von Hand, siehe [[DSV Audio-Labor#Test Ist das Signal roh?]])
- [ ] Live-Schleife läuft mit WASAPI, keine verlorenen Samples

## Roh-Test als Skript
`scripts/dsv_rohtest.py` (neben dieser Notiz) nimmt 13 s auf und prüft automatisch, was der Roh-Test aus [[DSV Audio-Labor#Test Ist das Signal roh?]] von Hand prüft. Läuft unter Windows und Linux.

| Phase | Zeit | Was tun |
| --- | --- | --- |
| Stille | 0–4 s | Nicht sprechen |
| Sprechen | 4–9 s | Normal sprechen |
| Laut | 9–13 s | Laut sprechen oder nah am Mic klatschen, bis es übersteuert |

| Prüfung | Woran erkannt |
| --- | --- |
| Noise Gate | Stille ist digital null statt Rauschen |
| Rauschunterdrückung (Voice Focus, Sprachklarheit) | Stille unnatürlich leise im Vergleich zur Sprache |
| Low Cut | Im Rauschen der Stille fällt 20–45 Hz deutlich unter 200–1000 Hz ab |
| Clipguard | Laute Phase erreicht keine Vollaussteuerung |
| Bittiefe | Nur 16-bit-Stufen kommen an |
| Sprechpegel | Spitzen außerhalb von ca. −20 … −6 dBFS |

Es sind Faustregeln: ⚠ heißt genauer ansehen (Spektrum in Audacity), ❌ heißt Effekt erkannt. Exit-Code 0/1/2 = roh / unklar / Effekt.

**Einrichten (Windows):** Python ist noch nicht installiert.
```powershell
winget install Python.Python.3.13
pip install numpy sounddevice
```
Unter CachyOS: `sudo pacman -S python-numpy` und `pip install --user sounddevice` (bzw. `paru -S python-sounddevice`).

**Aufrufe:**
```powershell
python dsv_rohtest.py --list                 # Eingabegeräte
python dsv_rohtest.py --device "Wave:XLR"    # Wave XLR (Windows)
python dsv_rohtest.py --device "Yeti"        # Yeti X
python dsv_rohtest.py --file aufnahme.wav    # vorhandene Aufnahme prüfen
```
Unter Linux ohne `--device`: nimmt das PipeWire-Standardmikrofon, also schon das rohe Wave XLR. Unter Windows wählt das Skript bei mehreren Treffern WASAPI und nie die virtuellen Wave-Link-Geräte. `dsv_rohtest.cmd` startet den Test für das Wave XLR in einem eigenen Fenster (für die Stream-Deck-Taste).

## Stream Deck: Profil „DSV“
Unter Windows läuft StreamController nicht; die Elgato-Stream-Deck-Software mit dem Wave-Link-Plugin übernimmt das. Ein eigenes DSV-Profil lohnt nur, wenn MATLAB unter Windows laufen muss – die Hardware-Schalter am Wave XLR müssen nur einmal gesetzt werden.

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| **Prüfen** | DSV-Check | Roh-Test | Clipguard an/aus | Low Cut an/aus | Voice Focus an/aus |
| **Programme** | MATLAB | Audacity | Friture | Sonic Visualiser | REW |
| **Sicherheit/Navigation** | Mic-Pegelanzeige | DX3 auf sichere Lautstärke | DSV-Notiz öffnen | DSV-Modus beenden | ← Profil „Audio“ |

| Taste | Aktion | Stand |
| --- | --- | --- |
| DSV-Check | *Öffnen* → Check-Skript (Geräte, 48 kHz, Audioverbesserungen, Ducking, Programme) | Skript fehlt noch |
| Roh-Test | *Öffnen* → `scripts/dsv_rohtest.cmd` | ✅ |
| Clipguard, Low Cut | Wave-Link-Plugin; das Plugin kennt beide Einstellungen, genaue Aktion in der Stream-Deck-App suchen | prüfen |
| Voice Focus | Wave-Link-Plugin, Aktion für Effekte an/aus | prüfen |
| Programme | *Öffnen* → jeweilige `.exe` | nach Installation |
| Mic-Pegelanzeige | Wave-Link-Plugin, Pegelanzeige für den Mic-Kanal | ✅ |
| DX3 sichere Lautstärke | Kleines Skript, das die Windows-Lautstärke senkt; ob der Elgato Volume Controller das kann, ist offen | offen |
| DSV-Notiz öffnen | *Website* → `obsidian://open?vault=ObsidanPersonal&file=Studium/Semester/Semester05/DSV/DSV%20Audio-Labor%20Windows` | ✅ |
| DSV-Modus beenden | Multi-Aktion: Programme schließen, Profil wechseln | optional |

Optional: In den Profileinstellungen das Profil an MATLAB koppeln, dann wechselt das Stream Deck automatisch, sobald MATLAB im Vordergrund ist.
