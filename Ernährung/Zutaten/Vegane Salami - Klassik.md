---
tags:
  - zutat
kcal: 282
protein: 32
kh: 10
fett: 12
ballaststoffe: 3
packung: "70 g"
portionen: 22
shop:
grundvorrat: false
marke: "Billie Green"
ernaehrung: "vegan"
nova: 4
nutriscore: "E"
barcode: "4099498000018"
bild: "https://images.openfoodfacts.org/images/products/409/949/800/0018/front_de.55.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/409/949/800/0018/front_de.55.200.jpg)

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
