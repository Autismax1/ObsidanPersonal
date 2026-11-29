---
tags:
  - rezept
  - rezept/vegan
status: archiv
mahlzeit: hauptgericht
portionen: 1
zeit_min:
geraete:
  - 1× Airfryer
kcal: 894
protein: 41.1
kh: 68.2
fett: 31.1
ballaststoffe: 16.5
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
| Menge    | Zutat             |
| -------- | ----------------- |
| 300g     | [[Kartoffel]]     |
| 1 kleine | [[Rote Zwiebel]]  |
| 200g     | [[Naturtofu]]     |
| 150g     | [[Champignon]]    |
| 150g     | [[Kirschtomaten]] |
| 2EL      | [[Olivenöl]]      |
| 2EL      | [[Speisestärke]]  |
| 1 EL     | [[Sojasauce]]     |
%% col-break:60,sb:1 %%
### Zubereitung
1. Kartoffel würfeln
2. Kartoffeln mit 1EL Olivenöl und Gewürzen nach Wahl mischen
3. Kartoffeln in Airfryer packen
4. Tofu würfeln
5. Zwiebel würfeln
6. Tofu mit 1EL Olivenöl und Gewürzen nach Wahl mischen
7. Tofu zu Kartoffeln in Airfryer
8. Airfryer auf 200 grad für 10 min
9. Champignons 4teln und Kirschtomaten 4teln
10. Champignons und Kirschtomaten mit Sojasauce in Schüssel mixen und ggf würzen
11. Nach den 10min Airfryerkorb schütteln und Gemüse dazu geben
12. Nochmal auf 200g für 10min
13. Mit beispielsweise Hummus servieren und genießen
%% col-end %%

%% col-start %%
%% col-break:b:green-soft,sb:1,bc:green %%
**📦 Mealprep**
Zutaten für mehrere Portionen vorschneiden und ggf mixen und in Containern lagern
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
