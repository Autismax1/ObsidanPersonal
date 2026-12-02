---
tags:
  - zutat
kcal: 139
protein: 2.3
kh: 28
fett: 1.2
ballaststoffe: 2.3
packung: "200 g"
portionen: 2
shop:
grundvorrat: false
marke: "Flying Goose"
ernaehrung: "vegan"
nova: 4
nutriscore: "E"
barcode: "8853662056005"
bild: "https://images.openfoodfacts.org/images/products/885/366/205/6005/front_de.67.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/885/366/205/6005/front_de.67.200.jpg)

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
