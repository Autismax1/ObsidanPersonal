---
tags:
  - utility
---
# 📱 Kurzbefehle, Automationen, Widgets

[[00 Einrichtung]] zuerst. Scriptable-Aktion in Kurzbefehle: Suche **Run Script** (bzw. *Skript ausführen*, App Scriptable).

## Zutat scannen (iPhone & iPad)
1. **QR-/Barcode scannen** (Suche *Barcode*)
2. **Run Script** · Skript `LG Zutat` · Parameter: *QR-/Barcode* · **Run In App: an**

## Nährwerttabelle (nur iPhone 16)
1. **Foto aufnehmen**
2. **Text aus Bild extrahieren** (Suche *Text extrahieren*)
3. **Modell verwenden** (Suche *Modell*) · *Private Cloud Compute* · Prompt:
   ```
   Das ist der Text einer Nährwerttabelle. Antworte NUR mit JSON, ohne weiteren Text:
   {"kcal": 0, "protein": 0, "kh": 0, "fett": 0, "ballaststoffe": 0}
   Werte pro 100 g, Dezimalpunkt, fehlende Werte 0, bei kJ und kcal nur kcal.
   Text: [Text aus Bild]
   ```
4. **Wörterbuch abrufen** (Suche *Wörterbuch abrufen*) · Eingabe: Antwort
5. **Run Script** · `LG Zutat` · Parameter: *Wörterbuch* · **Run In App: an**

## Mahlzeit loggen
Kein Kurzbefehl nötig: direkt **LG Mahlzeit** in Scriptable, oder:
- **Aktionstaste (iPhone 16):** Kurzbefehl mit nur **Run Script** `LG Mahlzeit` (Run In App: an) → Einstellungen → Aktionstaste → Kurzbefehl.

## Automationen (Kurzbefehle → Automation → Neu → Tageszeit)
Jeweils **Run Script** `LG Check` mit Parameter, **Run In App: aus**, **Sofort ausführen** an, **Bei Ausführung benachrichtigen** aus.

| Wann | Parameter | Effekt |
| --- | --- | --- |
| täglich 20:00 | `kcal` | Mitteilung, wenn unter 2500 kcal. Tippen → LG Mahlzeit |
| täglich 21:00 | `prep` | Mitteilung, wenn `prep` noch nicht abgehakt. Tippen → Ja/Nein |
| samstags 18:00 | `einkauf` | wie prep, für den Wocheneinkauf |

## Widgets
- **Status (Homescreen oder Sperrbildschirm):** Widget *Scriptable* (klein) → gedrückt halten → Bearbeiten → Script: `LG Widget`.
- **Buttons:** Widget *Kurzbefehle* → Ordner mit „Zutat scannen“, „Nährwerttabelle“, Aktionstaste-Kurzbefehl.
