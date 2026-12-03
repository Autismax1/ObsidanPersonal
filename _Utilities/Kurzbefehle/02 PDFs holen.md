---
tags:
  - utility
---
# 📱 PDFs holen: Uni-PDFs aus Proton Drive aufs iPhone & iPad

Gegenstück zu `_Utilities/pull-pdfs.sh` am PC. Die Logik steckt in `_Utilities/Scriptable/pdfs.js` (kommt per FIT mit). Die PDFs selbst synct FIT **nicht** (gitignored), darum pro Gerät einmal einrichten und bei neuen Folien erneut ausführen.

Kopiert aus Proton Drive `Studium/Semester/SemesterXX/<Modul>/{Vorlesung,GoodNotes,Praktikum}` nach `attachments/` neben der Modul-Notiz. Löscht nie etwas im Vault, aktualisiert nur geänderte PDFs.

## 1. Proton Drive in Dateien
1. Proton Drive App installieren und anmelden.
2. Dateien → **Durchsuchen** → **…** → **Bearbeiten** → Proton Drive einschalten.
3. Taucht Proton Drive nicht auf: in der Proton-App die App-Sperre (PIN/Face ID) ausschalten, sie blockiert die Dateien-Integration.

## 2. Lesezeichen in Scriptable
Scriptable → ⚙️ Einstellungen → **Datei-Lesezeichen** → **+**:

| Name (genau so) | Ordner |
| --- | --- |
| `Vault` | Schon vorhanden aus [[00 Einrichtung]] |
| `Proton` | Proton Drive → `Studium` |

## 3. Skript anlegen
In Scriptable **+** tippen, Code einfügen, Name **PDFs holen**:

```js
const p = importModule(FileManager.local().bookmarkedPath("Vault") + "/_Utilities/Scriptable/pdfs.js");
await p.run(() => p.holen());
```

## 4. Benutzen
- **PDFs holen** starten → **Alle** oder ein Semester wählen → warten → Zusammenfassung (neu · aktualisiert · schon aktuell).
- Bequemer: als Kurzbefehl (*Skript ausführen* → PDFs holen) auf den Homescreen oder in die Teilen-Leiste legen.
- Ein einzelnes Semester spart Speicher und Zeit, das erste Mal kann bei vielen Folien dauern.

## Wenn etwas hakt
- **„Kein Datei-Lesezeichen …“:** Schritt 2, Namen genau `Vault` und `Proton`.
- **„Im Lesezeichen Proton fehlt der Ordner Semester“:** Das Lesezeichen zeigt auf den falschen Ordner. Es muss `Studium` sein, nicht `My files` oder ein Semester.
- **Fehler beim Kopieren einzelner PDFs:** Proton Drive hat die Datei nicht geladen. In der Proton-App den Ordner `Studium` (oder das Semester) **offline verfügbar** machen, warten, dann erneut starten.
- **Speicher:** die PDFs liegen danach doppelt auf dem Gerät (Proton-Cache + Vault). Offline-Markierung in Proton danach wieder entfernen.
