---
tags:
  - zutat
kcal: 533.3
protein: 6.1
kh: 49
fett: 33
ballaststoffe: 4.5
packung: "150 g"
portionen: 5
shop:
grundvorrat: false
marke: "funny-frisch"
ernaehrung: "vegan"
nova: 4
nutriscore: "D"
barcode: "4003586101310"
bild: "https://images.openfoodfacts.org/images/products/400/358/610/1310/front_de.64.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/400/358/610/1310/front_de.64.200.jpg)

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
