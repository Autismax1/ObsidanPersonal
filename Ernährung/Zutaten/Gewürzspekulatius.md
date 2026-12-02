---
tags:
  - zutat
kcal: 477
protein: 6
kh: 70
fett: 18.7
ballaststoffe: 0
packung: "600 g"
portionen: 60
shop:
grundvorrat: false
marke: "Borggreve"
ernaehrung: "vegetarisch"
nova: 3
nutriscore: "E"
barcode: "4006529003061"
bild: "https://images.openfoodfacts.org/images/products/400/652/900/3061/front_de.34.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/400/652/900/3061/front_de.34.200.jpg)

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
