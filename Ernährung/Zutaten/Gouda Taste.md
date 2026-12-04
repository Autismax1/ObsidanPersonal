---
tags:
  - zutat
kcal: 286
protein: 0.5
kh: 24
fett: 21
ballaststoffe: 0
packung: "150 g"
portionen: 9
shop:
grundvorrat: false
marke: "bedda"
ernaehrung: "vegan"
nova: 4
nutriscore: "E"
barcode: "4056924000493"
bild: "https://images.openfoodfacts.org/images/products/405/692/400/0493/front_de.45.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/405/692/400/0493/front_de.45.200.jpg)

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
