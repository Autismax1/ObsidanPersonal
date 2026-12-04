---
tags:
  - zutat
kcal: 230
protein: 13.4
kh: 16.2
fett: 11.7
ballaststoffe: 3.3
packung: "180 g"
portionen: 9
shop:
grundvorrat: false
marke: "My Vay"
ernaehrung:
nova:
nutriscore:
barcode: "4069365263730"
bild:
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

## Notizen
- 

## Verwendet in
```base
filters:
  and:
    - file.hasTag("rezept")
    - file.hasLink(this.file)
views:
  - type: table
    name: Rezepte
    order:
      - file.name
      - status
      - kcal
      - protein
```
