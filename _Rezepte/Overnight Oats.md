---
tags:
  - rezept
  - rezept/vegan
status: aktiv
mahlzeit: frühstück
portionen: 1
zeit_min:
geraete: []
kcal: 638
protein: 20.8
kh: 70.6
fett: 27.3
ballaststoffe: 13.8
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
| Menge    | Zutat                     |
| -------- | ------------------------- |
| 71g      | [[Haferflocken]]          |
| 20g      | [[Chiasamen]]             |
| 5g       | [[Leinsamen]]             |
| ~25g     | [[Erdnussbutter]]         |
| 100g     | [[Sojajoghurt]]           |
| 200ml    | [[Hafermilch 3,5%]]       |
| 2Hände   | [[Tiefkühl Heidelbeeren]] |
| Spritzer | [[Agavendicksaft]]        |
%% col-break:60,sb:1 %%
### Zubereitung
1. Haferflocken, Chiasamen, Leinsamen und Erdnussbutter in Container geben
2. Sojajoghurt & Hafermilch drüber geben
3. ordentlich verrühren
4. Heidelbeeren drüber geben
5. Agavendicksaft drüber verteilen
%% col-end %%

%% col-start %%
%% col-break:b:green-soft,sb:1,bc:green %%
**📦 Mealprep**
Jeden Abend zubereiten
Jeden Morgen genießen
%% col-break:b:yellow-soft,sb:1,bc:yellow %%
**🛒 Einkauf** → [[Shop]]
1 Packung Haferflocken (500g) reicht für genau 1 Woche (7 Tage)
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
