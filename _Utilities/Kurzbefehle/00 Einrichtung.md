---
tags:
  - utility
---
# 📱 LifeGame auf iPhone & iPad: Einrichtung

Die Logik steckt in `_Utilities/Scriptable/lifegame.js` (kommt per FIT mit). Scriptable führt sie aus, Kurzbefehle liefert nur Kamera, Barcode und Apple Intelligence. Danach: [[01 Kurzbefehle]].

## Geräte
| | iPhone 16 | iPad Pro 4. Gen |
| --- | --- | --- |
| Mahlzeit loggen, Zutat anlegen, Checks, Widget | ✅ | ✅ |
| Barcode scannen | ✅ | ✅ |
| Nährwerttabelle per Foto auslesen | ✅ (Apple Intelligence) | ❌ Werte eintippen |

Scriptable auf **beiden** Geräten installieren (gratis), die Schritte unten pro Gerät einmal machen.

## 1. Lesezeichen auf den Vault
Scriptable → ⚙️ Einstellungen → **Datei-Lesezeichen** → **+** → Ordner `ObsidanPersonal` wählen (Dateien → *Auf meinem iPhone/iPad* → *Obsidian*) → Name genau: **`Vault`**

## 2. Skripte anlegen
In Scriptable **+** tippen, Code einfügen, oben den Namen setzen. Die Namen genau so schreiben, Mitteilungen und Widget rufen sie beim Namen auf.

**LG Mahlzeit**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
await lg.run(() => lg.mahlzeit());
```

**LG Zutat**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
await lg.run(async () => Script.setShortcutOutput(await lg.zutat(args.shortcutParameter)));
```

**LG Check**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
await lg.run(() => lg.check(args.shortcutParameter || args.queryParameters.kind || "kcal"));
```

**LG Würfeln**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
await lg.run(() => lg.wuerfeln());
```

**LG Run beenden**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
await lg.run(() => lg.beenden());
```

**LG Widget**
```js
const lg = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/lifegame.js");
const w = lg.widget();
if (config.runsInWidget) Script.setWidget(w); else await w.presentSmall();
Script.complete();
```

## 3. Testen
1. FIT-Sync, dann **LG Mahlzeit** in Scriptable starten → `📦 Mealprep` → `📖 Rezept` → Overnight Oats → 1.
2. In Obsidian `_Daily/<Jahr>/<heute>.md` öffnen: Zeile unter 🍽️ Essen, `kcal: 638`, `protein: 21`.
3. Testeintrag wieder löschen (oder behalten, wenn du heute schon Oats hattest).

## Was die Skripte machen
- **LG Mahlzeit:** legt die Daily Note an, falls sie fehlt · Quelle wählen · Rezept × Portionen, Zutaten × Gramm oder × Portionen (Portion = `packung` ÷ `portionen`; fehlende direkt anlegen, dabei Packung + Portionen abfragen) oder schätzen · Zeile unter 🍽️ Essen · zählt `kcal`/`protein` hoch · Mitteilung mit Medaille.
- **LG Zutat:** Barcode (Open Food Facts) oder Werte → Zutat im Archiv wählen → Unterschiede zeigen und aktualisieren, oder neu aus `Ernährung – Zutat` anlegen. Merkt sich den Barcode (`barcode`-Property), beim nächsten Scan findet es die Zutat selbst.
- **LG Check:** `prep` / `einkauf` abfragen und abhaken, oder `kcal`: „Noch X kcal bis 🥇“.
- **LG Würfeln:** Bereich wählen · Wochen-Mutator würfeln (einmal pro Woche) · Studium: Fach würfeln (nächste Prüfung zählt mehr) oder wählen · Draft 3 aus d20, 1 Reroll pro Woche und Bereich gratis · legt den Run in `LifeGame/Runs` an (`status: läuft`, Startzeit).
- **LG Run beenden:** Bewertung, Ursache, Dauer (aus der Startzeit vorgeschlagen) · Studium-Minuten landen in `studium_min` · optional Codex-Eintrag verlinken oder neue Vermutung anlegen.
- **LG Widget:** kcal + Medaille, Protein, Essens- und Lern-Streak, Prep-Status, laufender Run. Tippen startet LG Mahlzeit, bei laufendem Run LG Run beenden.

## Jahreswechsel
Daily Notes liegen in `_Daily/<Jahr>/`. Am 1. Januar auf **jedem Gerät** in Obsidian → Einstellungen → Tagesnotizen den Ordner auf das neue Jahr stellen (z. B. `_Daily/2027`). Die Skripte und der Hub finden die Jahresordner selbst.

## Wenn etwas hakt
- **„Kein Datei-Lesezeichen Vault“:** Schritt 1, Name genau `Vault`.
- **importModule findet die Datei nicht:** einmal FIT-Sync. Klappt es weiter nicht, `lifegame.js` als eigenes Skript namens `lifegame` in Scriptable anlegen und in den vier Skripten die erste Zeile durch `const lg = importModule("lifegame");` ersetzen (dann aber Updates von Hand kopieren).
- **FIT:** vor und nach dem Loggen syncen, nicht gleichzeitig am PC dieselbe Daily Note bearbeiten.
