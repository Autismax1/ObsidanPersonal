---
tags:
  - zutat
kcal: 110
protein: 18
kh: 1.9
fett: 2.1
ballaststoffe: 5.9
packung: "180g"
shop:
grundvorrat: false
marke: "Like Gyros"
ernaehrung: "vegan"
nova: 4
nutriscore: "A"
barcode: "4260380665053"
bild: "https://images.openfoodfacts.org/images/products/426/038/066/5053/front_de.46.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/426/038/066/5053/front_de.46.200.jpg)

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
