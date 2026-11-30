---
tags:
  - utility
---
# 📱 Kurzbefehle, Automationen, Widgets

[[00 Einrichtung]] zuerst. Scriptable-Aktion in Kurzbefehle: Suche **Run Script** (bzw. *Skript ausführen*, App Scriptable).

## Kamera-Helfer (werden von LG Zutat aufgerufen)
Scriptable hat keinen Barcode-Scanner. **LG Zutat** startet darum diese zwei Kurzbefehle und bekommt das Ergebnis zurück. Namen genau so schreiben.

**LG Barcode** (iPhone & iPad)
1. **QR-/Barcode scannen** (Suche *Barcode*)
2. **Ausgabe stoppen und ausgeben** (Suche *Ausgabe stoppen*) · Ausgabe: *QR-/Barcode*

**LG Nährwerte** (nur iPhone 16)
1. **Foto aufnehmen**
2. **Text aus Bild extrahieren** (Suche *Text extrahieren*)
3. **Modell verwenden** (Suche *Modell*) · *Private Cloud Compute* · Prompt:
   ```
   Das ist der Text einer Nährwerttabelle. Antworte NUR mit JSON, ohne weiteren Text:
   {"kcal": 0, "protein": 0, "kh": 0, "fett": 0, "ballaststoffe": 0}
   Werte pro 100 g, Dezimalpunkt, fehlende Werte 0, bei kJ und kcal nur kcal.
   Text: [Text aus Bild]
   ```
4. **Ausgabe stoppen und ausgeben** · Ausgabe: *Antwort*

Danach in **LG Zutat** (oder in LG Mahlzeit → Zutaten → ➕ Neue Zutat) `📷 Barcode scannen` oder `🧾 Nährwerttabelle fotografieren` wählen. Die erkannten Werte der Tabelle kommen zum Prüfen in ein Formular.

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
- **Buttons:** Widget *Scriptable* (klein) → Script: `LG Mahlzeit`, `LG Zutat`, `LG Check`, `LG Würfeln` oder `LG Run beenden`. Zeigt einen Button, Tippen startet das Skript in der App.
