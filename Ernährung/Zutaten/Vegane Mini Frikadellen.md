---
tags:
  - zutat
kcal: 239
protein: 14
kh: 7
fett: 16
ballaststoffe: 5.3
packung: "200 g"
portionen:
shop:
grundvorrat: false
marke: "REWE Beste Wahl"
ernaehrung: "vegan"
nova: 4
nutriscore: "C"
barcode: "4070308050546"
bild: "https://images.openfoodfacts.org/images/products/407/030/805/0546/front_de.28.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst. marke … bild füllt LG Zutat beim Barcode-Scan (Open Food Facts) %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/407/030/805/0546/front_de.28.200.jpg)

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
