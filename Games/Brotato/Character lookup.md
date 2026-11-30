---
tags:
  - brotato/index
character: "[[Games/Brotato/Characters/Baby.md|Baby]]"
---
# Character lookup

[[Brotato]] › [[Characters]] · pick a character, everything below updates

**Character:** `INPUT[suggester(optionQuery("Games/Brotato/Characters"), useLinks(true)):character]`

```dataview
TABLE WITHOUT ID file.link AS Character, dlc AS DLC, wanted_tags AS "Wanted tags", banned_item_groups AS "Banned groups", banned_level_ups AS "Banned level-ups", banned_meca_stats AS "Banned meca stats"
FROM "Games/Brotato/Characters"
WHERE file.path = this.character.file.path
```

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
## Never in the shop
Until endless ([[Shop Item Rolls#Character bans]]).
```dataview
TABLE WITHOUT ID file.link AS Item, tier AS Tier, item_tags AS Tags
FROM "Games/Brotato/Items"
WHERE contains(never_offered_to, this.character)
SORT tier ASC, file.name ASC
```
%% col-break:50,b:green-soft,sb:1,bc:green %%
## Shows up more often
Wanted tags, `5%` of item rolls ([[Shop Item Rolls#Wanted tags]]).
```dataview
TABLE WITHOUT ID file.link AS Item, tier AS Tier, item_tags AS Tags
FROM "Games/Brotato/Items"
WHERE contains(favoured_by, this.character)
SORT tier ASC, file.name ASC
```
%% col-end %%

```dataview
LIST WITHOUT ID "**Starting weapons:** " + choice(starting_weapons, join(starting_weapons, " · "), "none")
FROM "Games/Brotato/Characters"
WHERE file.path = this.character.file.path
```

## Tips
```dataview
TABLE WITHOUT ID file.link AS Tip, topic AS Topic, verified AS Verified
FROM "Games/Brotato/Tips"
WHERE contains(file.outlinks, this.character)
SORT topic ASC
```

## Other notes about this character
```dataview
LIST
FROM "Games/Brotato"
WHERE contains(file.outlinks, this.character)
  AND !contains(file.folder, "Items")
  AND !contains(file.folder, "Weapons")
  AND !contains(file.folder, "Tips")
  AND !contains(file.folder, "Characters")
  AND file.path != this.file.path
SORT file.name ASC
```
