---
tags:
  - zutat
kcal: 519
protein: 6.3
kh: 54
fett: 30
ballaststoffe: 4
packung: "185g"
shop:
grundvorrat: false
barcode: "5053990167845"
marke: "Pringles"
ernaehrung: "vegetarisch"
nova: 4
nutriscore: "D"
bild: "https://images.openfoodfacts.org/images/products/505/399/016/7845/front_de.96.200.jpg"
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

![Produkt|120](https://images.openfoodfacts.org/images/products/505/399/016/7845/front_de.96.200.jpg)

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
