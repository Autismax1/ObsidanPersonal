#!/usr/bin/env python3
"""DSV Roh-Test: Prüft, ob das Mikrofonsignal roh ist (kein Low Cut, kein Gate,
keine Rauschunterdrückung, kein Clipguard). Läuft unter Windows und Linux.

Benötigt: Python 3.9+, numpy, sounddevice  (pip install numpy sounddevice)

Aufrufe:
  python dsv_rohtest.py                 # Standard-Mikrofon, 13 s Test mit Ansagen
  python dsv_rohtest.py --list          # Eingabegeräte anzeigen
  python dsv_rohtest.py --device "Wave:XLR"
  python dsv_rohtest.py --file aufnahme.wav   # vorhandene Aufnahme prüfen

Ablauf der Aufnahme:
  0–4 s   Stille     (nicht sprechen, nichts anfassen)
  4–9 s   Sprechen   (normal, im üblichen Abstand)
  9–13 s  Laut       (laut sprechen oder nah am Mic klatschen, bis es übersteuert)

Exit-Code: 0 = alles roh, 1 = Warnung/unklar, 2 = Effekt erkannt (für Stream Deck / Skripte).

Heuristiken, keine Messtechnik: Ein „⚠“ heißt „genauer ansehen“, nicht „sicher falsch“.
"""

import argparse
import sys
import time

import numpy as np

FS = 48000
PHASEN = [("STILLE – nicht sprechen", 0.0, 4.0),
          ("SPRECHEN – normal", 4.0, 9.0),
          ("LAUT – laut sprechen / klatschen, bis es übersteuert", 9.0, 13.0)]
DAUER = PHASEN[-1][2]

OK, WARN, FEHLER = 0, 1, 2
SYMBOL = {OK: "✅", WARN: "⚠️ ", FEHLER: "❌"}


def db(x):
    return 10 * np.log10(np.maximum(x, 1e-30))


def dbfs(amplitude):
    return 20 * np.log10(np.maximum(amplitude, 1e-12))


def rms(x):
    return float(np.sqrt(np.mean(x.astype(np.float64) ** 2))) if len(x) else 0.0


def psd(x, fs, n=16384):
    """Leistungsdichte nach Welch (Hann-Fenster, 50 % Überlappung), nur numpy."""
    n = min(n, 1 << int(np.log2(max(len(x), 2))))
    w = np.hanning(n)
    schritt = n // 2
    blöcke = [x[i:i + n] for i in range(0, len(x) - n + 1, schritt)]
    if not blöcke:
        blöcke = [np.pad(x, (0, n - len(x)))]
    spek = np.mean([np.abs(np.fft.rfft((b - b.mean()) * w)) ** 2 for b in blöcke], axis=0)
    f = np.fft.rfftfreq(n, 1 / fs)
    return f, spek / (fs * np.sum(w ** 2))


def band_median(f, p, lo, hi):
    m = (f >= lo) & (f <= hi)
    return float(np.median(p[m])) if np.any(m) else float("nan")


# ---------------------------------------------------------------- Aufnahme

def geraet_waehlen(sd, name):
    """Eingabegerät per Teilstring wählen. Unter Windows WASAPI bevorzugen
    (geteilter Modus = der Weg, den normale Programme nutzen, inkl. Windows-Effekte)."""
    if name is None:
        return None
    apis = sd.query_hostapis()
    treffer = [(i, d) for i, d in enumerate(sd.query_devices())
               if d["max_input_channels"] > 0 and name.lower() in d["name"].lower()]
    if not treffer:
        sys.exit(f"Kein Eingabegerät mit „{name}“ gefunden. Mit --list anzeigen.")
    # Virtuelle Wave-Link-Geräte nach hinten, WASAPI nach vorn
    treffer.sort(key=lambda t: ("virtual" in t[1]["name"].lower(),
                                "WASAPI" not in apis[t[1]["hostapi"]]["name"]))
    return treffer[0][0]


def geraete_auflisten(sd):
    apis = sd.query_hostapis()
    standard = sd.default.device[0]
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0:
            mark = "*" if i == standard else " "
            print(f"{mark} [{i:2}] {d['name']}  ({apis[d['hostapi']]['name']}, "
                  f"{int(d['default_samplerate'])} Hz)")
    print("\n* = Standard-Eingabe")


def aufnehmen(device):
    import sounddevice as sd
    info = sd.query_devices(device if device is not None else sd.default.device[0])
    print(f"Gerät: {info['name']}\n")
    print("In-Ears raus oder DX3 leise – der Test spielt nichts ab, aber sicher ist sicher.")
    input("Enter drücken, dann startet die Aufnahme (13 s) …")
    x = sd.rec(int(DAUER * FS), samplerate=FS, channels=1, dtype="float32", device=device)
    start = time.monotonic()
    for text, t0, _ in PHASEN:
        while time.monotonic() - start < t0:
            time.sleep(0.02)
        print(f"  [{t0:4.0f} s] {text}")
    sd.wait()
    print("  fertig.\n")
    x = x[:, 0]
    abschnitte = {name.split()[0]: x[int((a + 0.5) * FS):int((b - 0.2) * FS)]
                  for name, a, b in PHASEN}
    return x, FS, abschnitte["STILLE"], abschnitte["SPRECHEN"], abschnitte["LAUT"]


# ---------------------------------------------------------------- Datei

def wav_lesen(pfad):
    try:
        import soundfile as sf  # liest auch Float-WAV, FLAC …
        x, fs = sf.read(pfad, dtype="float32", always_2d=True)
        return x[:, 0], fs
    except ImportError:
        pass
    import wave
    with wave.open(pfad, "rb") as w:
        fs, bw, ch = w.getframerate(), w.getsampwidth(), w.getnchannels()
        roh = w.readframes(w.getnframes())
    if bw == 3:
        b = np.frombuffer(roh, np.uint8).reshape(-1, 3)
        x = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8)
             | (b[:, 2].astype(np.int32) << 16))
        x = np.where(x >= 1 << 23, x - (1 << 24), x) / float(1 << 23)
    elif bw in (2, 4):
        typ = {2: np.int16, 4: np.int32}[bw]
        x = np.frombuffer(roh, typ) / float(np.iinfo(typ).max + 1)
    else:
        sys.exit("Nur 16/24/32-bit-PCM-WAV (oder soundfile installieren).")
    return x.reshape(-1, ch)[:, 0].astype(np.float32), fs


def aus_datei(pfad):
    """Ohne feste Phasen: leise Blöcke = Stille, laute Blöcke = Sprechen."""
    x, fs = wav_lesen(pfad)
    blk = int(0.25 * fs)
    bl = [x[i:i + blk] for i in range(0, len(x) - blk + 1, blk)]
    if len(bl) < 8:
        sys.exit("Aufnahme zu kurz (mind. 2 s, besser 10 s mit Pausen).")
    pegel = np.array([rms(b) for b in bl])
    leise = np.concatenate([b for b, p in zip(bl, pegel) if p <= np.percentile(pegel, 20)])
    laut = np.concatenate([b for b, p in zip(bl, pegel) if p >= np.percentile(pegel, 60)])
    return x, fs, leise, laut, x


# ---------------------------------------------------------------- Prüfungen

def pruefen(x, fs, stille, sprechen, laut):
    erg = []

    # 1. Bittiefe: kommen nur 16-bit-Stufen an?
    stufen16 = np.all(np.abs(x * 32768 - np.round(x * 32768)) < 1e-3)
    erg.append((WARN if stufen16 else OK, "Bittiefe",
                "nur 16-bit-Stufen – Format auf 24 bit stellen" if stufen16
                else "mehr als 16 bit kommen an"))

    # 2. Noise Gate: exakte Nullen oder Rauschen in der Stille?
    nullen = float(np.mean(stille == 0))
    r_stille = rms(stille)
    if nullen > 0.5 or r_stille < 1e-6:
        erg.append((FEHLER, "Noise Gate",
                    f"Stille ist digital null ({nullen:.0%} Nullwerte) – Gate aktiv"))
    else:
        erg.append((OK, "Noise Gate", f"Rauschen in der Stille ({dbfs(r_stille):.1f} dBFS)"))

    # 3. Rauschunterdrückung (Voice Focus, Sprachklarheit, EasyEffects):
    #    Abstand Sprache ↔ Stille unnatürlich groß?
    r_spr = rms(sprechen)
    abstand = dbfs(r_spr) - dbfs(r_stille)
    if r_stille >= 1e-6 and (dbfs(r_stille) < -95 or abstand > 75):
        erg.append((WARN, "Rauschunterdrückung",
                    f"Stille sehr leise ({dbfs(r_stille):.1f} dBFS, {abstand:.0f} dB unter Sprache) "
                    "– Voice Focus / Sprachklarheit prüfen"))
    else:
        erg.append((OK, "Rauschunterdrückung",
                    f"Abstand Sprache ↔ Stille {abstand:.0f} dB, plausibel"))

    # 4. Low Cut: Im Rauschen der Stille (Vorverstärker ≈ weiß) fällt unterhalb
    #    der Grenzfrequenz alles ab. Median statt Mittelwert ignoriert 50-Hz-Brumm.
    f, p = psd(stille, fs)
    tief = band_median(f, p, 20, 45)
    mitte = band_median(f, p, 200, 1000)
    rel = db(tief) - db(mitte)
    if rel < -8:
        erg.append((FEHLER, "Low Cut",
                    f"20–45 Hz liegen {-rel:.0f} dB unter 200–1000 Hz – Low Cut wahrscheinlich an"))
    elif rel < -3:
        erg.append((WARN, "Low Cut",
                    f"20–45 Hz liegen {-rel:.0f} dB tiefer – unklar, Spektrum in Audacity ansehen"))
    else:
        erg.append((OK, "Low Cut", f"kein Abfall unter 80 Hz ({rel:+.0f} dB)"))

    # 5. Clipguard: Erreicht die laute Phase Vollaussteuerung?
    spitze = float(np.max(np.abs(laut)))
    geklippt = int(np.sum(np.abs(laut) >= 0.999))
    if spitze >= 0.98:
        erg.append((OK, "Clipguard",
                    f"Spitze {dbfs(spitze):.1f} dBFS, {geklippt} Samples am Anschlag – nicht zurückgeregelt"))
    elif spitze >= 0.3:
        erg.append((WARN, "Clipguard",
                    f"Spitze nur {dbfs(spitze):.1f} dBFS, obwohl laut – Clipguard kann zurückregeln. "
                    "Gain höher und wiederholen"))
    else:
        erg.append((WARN, "Clipguard",
                    f"Spitze {dbfs(spitze):.1f} dBFS – zu leise zum Prüfen, Gain höher / näher ran"))

    # 6. Pegel beim Sprechen (Info)
    sp = float(np.max(np.abs(sprechen)))
    erg.append((OK if -20 <= dbfs(sp) <= -6 else WARN, "Sprechpegel",
                f"Spitzen {dbfs(sp):.1f} dBFS (Ziel ca. −12 dBFS)"))
    return erg


def main():
    ap = argparse.ArgumentParser(description="DSV Roh-Test für das Mikrofonsignal")
    ap.add_argument("--list", action="store_true", help="Eingabegeräte anzeigen")
    ap.add_argument("--device", help="Teil des Gerätenamens, z. B. 'Wave:XLR' oder 'Yeti'")
    ap.add_argument("--file", help="WAV-Datei prüfen statt aufzunehmen")
    ap.add_argument("--pause", action="store_true",
                    help="Fenster am Ende offen lassen (für Stream-Deck-Taste)")
    a = ap.parse_args()
    try:
        return lauf(a)
    finally:
        if a.pause:
            input("\nEnter zum Schließen …")


def lauf(a):

    if a.file:
        daten = aus_datei(a.file)
    else:
        import sounddevice as sd
        if a.list:
            geraete_auflisten(sd)
            return 0
        daten = aufnehmen(geraet_waehlen(sd, a.device))

    erg = pruefen(*daten)
    print("Ergebnis:")
    for stufe, name, text in erg:
        print(f"  {SYMBOL[stufe]} {name:<20} {text}")
    schlimmste = max(s for s, _, _ in erg)
    print("\n" + {OK: "Signal ist roh.",
                  WARN: "Nichts eindeutig falsch, aber ⚠-Punkte ansehen.",
                  FEHLER: "Effekt im Signal – siehe ❌."}[schlimmste])
    return schlimmste


if __name__ == "__main__":
    sys.exit(main())
