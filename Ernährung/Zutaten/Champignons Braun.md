---
tags:
  - zutat
kcal: 0
protein: 0
kh: 0
fett: 0
ballaststoffe: 0
packung: "250 g"
portionen: 9
shop:
grundvorrat: false
marke: "REWE Regional"
ernaehrung: "vegan"
nova: 1
nutriscore: "A"
barcode: "4388860275957"
bild: "https://images.openfoodfacts.org/images/products/438/886/027/5957/front_de.6.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/438/886/027/5957/front_de.6.200.jpg)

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
