---
tags:
  - zutat
kcal: 589
protein: 0.5
kh: 0.5
fett: 65
ballaststoffe: 0
packung: "200g"
shop:
grundvorrat: false
barcode: "4100290068608"
marke: "Arla"
ernaehrung: "vegetarisch"
nova: 3
nutriscore: "E"
bild: "https://images.openfoodfacts.org/images/products/410/029/006/8608/front_de.20.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/410/029/006/8608/front_de.20.200.jpg)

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
