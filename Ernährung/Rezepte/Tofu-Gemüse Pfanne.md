---
tags:
  - rezept
  - rezept/vegan
status: archiv
mahlzeit: hauptgericht
portionen: 1
zeit_min:
geraete:
  - 1× Wok
  - 1× Reiskocher
kcal: 932
protein: 31.8
kh: 104.6
fett: 39.8
ballaststoffe: 13.6
bewertung:
---
%% Zahlen nur in den Properties pflegen (pro Portion). Tag: rezept/vegan oder rezept/vegetarisch. status: aktiv · testen · archiv %%
%% col-start %%
%% col-break:b:orange-soft,sb:1,bc:orange %%
🔥 **`= this.kcal` kcal**
%% col-break:b:blue-soft,sb:1,bc:blue %%
💪 **`= this.protein` g Protein**
%% col-break:b:secondary,sb:1,bc:muted %%
⏱️ **`= this.zeit_min` min** · `= this.portionen` Portion(en)
%% col-break:b:secondary,sb:1,bc:muted %%
**`= choice(this.protein / this.kcal * 100 >= 10, "🟡 Legendary", choice(this.protein / this.kcal * 100 >= 5, "🔵 Rare", "⚪ Common"))`** · `= round(this.protein / this.kcal * 100, 1)` g / 100 kcal
%% col-end %%
🍳 **Geräte:** `= choice(this.geraete, join(this.geraete, " · "), "keine")`

%% col-start %%
%% col-break:40,sb:1 %%
### Zutaten
| Menge    | Zutat               |
| -------- | ------------------- |
| 100g     | [[Basmati Reis]]    |
| 200g     | [[Naturtofu]]       |
| 1/2      | [[Paprika]]         |
| 1/4      | [[Zucchini]]        |
| 1/4 Kopf | [[Brokkoli]]        |
| 1/2      | [[Möhre]]           |
| 1        | [[Chilischote]]     |
| 1/2 TL   | [[Agavendicksaft]]  |
| 1/2 TL   | [[rote Currypaste]] |
| 50 ml    | [[Kokosmilch]]      |
| 50 ml    | [[Gemüsebrühe]]     |
| 1 Zehe   | [[Knoblauch]]       |
| 1 EL     | [[Sesamöl]]         |
| 1 EL     | [[Sojasauce]]       |
%% col-break:60,sb:1 %%
### Zubereitung
1. Reis waschen
2. Reis in Reiskocher kochen
3. Tofu trocknen und würfeln
4. Knoblauch klein schneiden
5. Tofu mit Sojasauce, Agevendicksaft, Knoblauch, Salz & Pfeffer marinieren
6. Zucchini der Länge nach Halbieren 
7. Paprika würfeln 
8. Möhre in dünne Scheiben hobeln
9. Brokkoli in Röschen teilen
10. Chilischote fein würfeln
11. Hälfte Sesamöl in Wok erhitzen
12. Tofu von allen Seiten 1-2 min scharf anbraten
13. Tofu aus Wok holen (in Schüssel zwischenparken)
14. Rest Sesamöl in Wok erhitzen
15. Chilischote bei mittlerer Hitze andünsten
16. Paprika und Möhre hinzufügen und 5 Min mitbraten
17. Zucchini & Brokkoli zugeben, Currypaste zugeben und mitrösten
18. Kokosmilch & Brühe angießen. Kurz Aufkochen
19. Bei Mittlerer Hitze köcheln
20. Tofu dazugeben und unterheben
%% col-end %%

%% col-start %%
%% col-break:b:green-soft,sb:1,bc:green %%
**📦 Mealprep**
Idealerweise 4 Portionen vorkochen 
1 direkt essen, die anderen 3 für die nächsten 3 Tage
%% col-break:b:yellow-soft,sb:1,bc:yellow %%
**🛒 Einkauf** → [[Shop]]
%% col-end %%

### 🎲 Varianten
- 

### Runs mit diesem Rezept
```base
filters:
  and:
    - file.hasTag("lifegame/run")
    - file.hasLink(this.file)
formulas:
  bewertung: 'if(note.bewertung == 4, "🌟 Godrun", if(note.bewertung == 3, "👍 Gut", if(note.bewertung == 2, "😐 Ok", if(note.bewertung == 1, "💀 Bad", "—"))))'
properties:
  file.name:
    displayName: Run
  note.datum:
    displayName: Datum
  note.modifier:
    displayName: Modifier
  formula.bewertung:
    displayName: Bewertung
views:
  - type: table
    name: Runs
    order:
      - file.name
      - datum
      - modifier
      - formula.bewertung
```
