---
tags:
  - zutat
kcal: 134
protein: 5.7
kh: 3.8
fett: 9.1
ballaststoffe: 7
packung: "80 g"
shop:
grundvorrat: false
barcode: "4000405005316"
marke: "Rügenwalder Mühle"
ernaehrung: "vegan"
nova: 4
nutriscore: "C"
bild: "https://images.openfoodfacts.org/images/products/400/040/500/5316/front_de.139.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/400/040/500/5316/front_de.139.200.jpg)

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
