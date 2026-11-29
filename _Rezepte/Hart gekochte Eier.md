---
tags:
  - rezept
  - rezept/vegetarisch
status: archiv
mahlzeit: snack
portionen: 6
zeit_min:
geraete:
  - 1× Topf
kcal: 155
protein: 13
kh: 1
fett: 11
ballaststoffe: 0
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
| Menge | Zutat |
| ----- | ----- |
| 12    | [[Eier]]  |
%% col-break:60,sb:1 %%
### Zubereitung
1. Wasser in Topf, dass Eier fast bedeckt sind
2. Wasser zum kochen bringen
3. Eier vorsichtig ins Wasser geben und Hitze reduzieren
4. 10 Min kochen, dann abtrocknen
5. im Karton aufbewahren
%% col-end %%

%% col-start %%
%% col-break:b:green-soft,sb:1,bc:green %%
**📦 Mealprep**

%% col-break:b:yellow-soft,sb:1,bc:yellow %%
**🛒 Einkauf** → [[Shop]]
12 Eier auf regionalem Markt kaufen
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
