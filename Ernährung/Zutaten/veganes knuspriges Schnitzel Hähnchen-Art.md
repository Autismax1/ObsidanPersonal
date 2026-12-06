---
tags:
  - zutat
kcal: 239
protein: 11
kh: 17
fett: 13
ballaststoffe: 3.5
packung: "200 g"
portionen: 2
shop:
grundvorrat: false
marke: "Vivera"
ernaehrung: "vegan"
nova: 4
nutriscore: "C"
barcode: "8718300875700"
bild: "https://images.openfoodfacts.org/images/products/871/830/087/5700/front_de.55.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/871/830/087/5700/front_de.55.200.jpg)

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
