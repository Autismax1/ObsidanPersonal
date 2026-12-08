---
tags:
  - zutat
kcal: 138
protein: 15
kh: 0.7
fett: 8
ballaststoffe: 1
packung: "200 g"
portionen: 2
shop:
grundvorrat: false
marke: "REWE Bio"
ernaehrung: "vegan"
nova: 3
nutriscore: "A"
barcode: "4070308048680"
bild: "https://images.openfoodfacts.org/images/products/407/030/804/8680/front_de.13.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/407/030/804/8680/front_de.13.200.jpg)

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
