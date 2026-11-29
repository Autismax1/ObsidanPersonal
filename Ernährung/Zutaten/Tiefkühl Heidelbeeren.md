---
tags:
  - zutat
kcal: 42
protein: 0.6
kh: 7.4
fett: 0.6
ballaststoffe: 4.9
packung:
shop: Discounter
grundvorrat: true
---
%% Nährwerte pro 100 g in den Properties. shop: Discounter · Supermarkt · Wochenmarkt · Lieferdienst %%
**Pro 100 g:** 🔥 `= this.kcal` kcal · 💪 `= this.protein` g Protein · KH `= this.kh` g · Fett `= this.fett` g · Ballaststoffe `= this.ballaststoffe` g

## Notizen
- Richtwerte, mit der eigenen Packung abgleichen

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
