---
tags:
  - zutat
kcal: 253.7
protein: 7.7
kh: 35
fett: 4.9
ballaststoffe: 6.9
packung: "500g"
shop:
grundvorrat: false
barcode: "4071800001012"
marke: "Harry"
ernaehrung: "vegan"
nova: 4
nutriscore: "A"
bild: "https://images.openfoodfacts.org/images/products/407/180/000/1012/front_de.92.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/407/180/000/1012/front_de.92.200.jpg)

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
