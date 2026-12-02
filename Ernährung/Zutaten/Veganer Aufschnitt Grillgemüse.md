---
tags:
  - zutat
kcal: 182
protein: 3.8
kh: 4.8
fett: 15.7
ballaststoffe: 3.2
packung: "125 g"
portionen: 10
shop:
grundvorrat: false
marke: "My Vay"
ernaehrung: "vegan"
nova: 4
nutriscore: "D"
barcode: "4069365659663"
bild: "https://images.openfoodfacts.org/images/products/406/936/565/9663/front_de.3.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/406/936/565/9663/front_de.3.200.jpg)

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
