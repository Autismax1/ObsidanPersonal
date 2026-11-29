---
tags:
  - zutat
kcal: 117
protein: 8
kh: 2.9
fett: 9
ballaststoffe: 1.5
packung: "80g"
shop:
grundvorrat: false
barcode: "4000405004968"
marke: "Rügenwalder Mühle"
ernaehrung: "vegan"
nova: 4
nutriscore: "D"
bild: "https://images.openfoodfacts.org/images/products/400/040/500/4968/front_de.79.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/400/040/500/4968/front_de.79.200.jpg)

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
