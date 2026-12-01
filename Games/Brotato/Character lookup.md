---
tags:
  - brotato/index
character: "[[Games/Brotato/Characters/Beast Master.md|Beast Master]]"
---
# Character lookup

[[Brotato]] › [[Characters]] · pick a character, everything below updates

**Character:** `INPUT[suggester(optionQuery("Games/Brotato/Characters"), useLinks(true)):character]`

```dataview
TABLE WITHOUT ID embed(link("Games/Brotato/Images/Brotato " + file.name + ".png", "120")) AS " ", file.link AS Character, dlc AS DLC, banned_item_groups AS "Banned groups", banned_level_ups AS "Banned level-ups", banned_meca_stats AS "Banned meca stats", join(starting_weapons, " · ") AS "Starting weapons"
FROM "Games/Brotato/Characters"
WHERE file.path = this.character.file.path
```

%% col-start %%
%% col-break:65,b:green-soft,sb:1,bc:green %%
**Shows up more often**
`5%` of item rolls offer only items with one of these wanted tags ([[Shop Item Rolls#Wanted tags]]). Sorted by tier.
```dataview
TABLE WITHOUT ID key AS "Wanted tag", join(rows.file.link, " · ") AS Items
FROM "Games/Brotato/Items"
WHERE contains(favoured_by, this.character)
FLATTEN item_tags AS tag
WHERE contains(this.character.wanted_tags, tag)
SORT tier ASC, file.name ASC
GROUP BY tag
SORT key ASC
```
%% col-break:35,b:red-soft,sb:1,bc:red %%
**Never in the shop**
Until the shop after wave 20 ([[Shop Item Rolls#Character bans]]).
```dataview
TABLE WITHOUT ID "Tier " + key AS Tier, join(rows.file.link, " · ") AS Items
FROM "Games/Brotato/Items"
WHERE contains(never_offered_to, this.character)
SORT file.name ASC
GROUP BY tier
SORT key ASC
```
%% col-end %%

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Tips**
```dataview
LIST
FROM "Games/Brotato/Tips"
WHERE contains(file.outlinks, this.character)
SORT file.name ASC
```
%% col-break:50,b:secondary,sb:1,bc:gray %%
**Other notes about this character**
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
%% col-end %%
