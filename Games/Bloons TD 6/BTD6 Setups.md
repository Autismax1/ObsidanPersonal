---
tags:
  - btd6/index
---
# Setups

[[Bloons TD 6]] › Setups · also: [[CHIMPS]], [[Tower Roles]]

Tower setups, one note each in `Setups/`. New setup: create a note in `Setups/` and insert the **Games – BTD6 Setup** template (command palette → *Templates: Insert template*).

- List the towers as links in `towers` and the hero in `hero`: the setup then shows up in those tower and hero notes under **In setups and tips**.
- `build` lists each piece as `Tower name a-b-c` (or just the hero's name) in the order you finish them. The generator adds a **Check** section from it: Hard prices, when CHIMPS cash covers each step, hero levels, and what the setup can pop, counting help between its towers (e.g. a camo-revealing Archmage). Everything outside that section is yours.
- `map_difficulty` (Beginner, Intermediate, Advanced, Expert) sets the hero XP rate.
- **Maps:** `map_rule` picks the maps the setup fits, from the map notes' properties, e.g. `difficulty_rank <= 2 and water_area >= 2000` or `tracks == 1`. Properties: `difficulty_rank` (1 Beginner … 4 Expert), `water`, `water_area`, `tracks`, `track_length`, `los_blockers`, `los_blocker_area`, `removables`, `mechanics`. The generator writes the matching maps into `maps` (add extra ones with `maps_add: ["[[Map]]"]`), and every map note lists its setups under **Setups for this map**.
- `version`: the game version the setup was written for or last known to work in; balance changes can break it. `source`: own experience, community (with a link in the note), data analysis or own idea.

![[BTD6 Setups.base]]
