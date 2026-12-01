---
tags:
  - btd6/tower
  - btd6/tower/magic
category: "Magic"
cost: 205
cost_hard: 220
range: 48
damage: 1
pierce: 4
cooldown: 1.55
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Aerial Attunement
  - Zephyr Sense
  - Wind Weaver
  - Galesage
  - Farwind Seer
path_2:
  - Storm's Pulse
  - Thundering Arc
  - Galvanic Conduit
  - Thunder's Decree
  - Stormwrath Archon
path_3:
  - Shatterpoint
  - Icebore
  - Coldchain
  - Frozen Verdict
  - Winter's Mercy
paragon: ""
---

# Skywarden

[[Bloons TD 6]] › [[Towers]] · **Magic** · game data v57.4

> [!summary] At a glance
> *Attacks from range with a bow made from a storm-struck yew tree. Gains attack speed with repeated hits. Upgrades focus on combination attacks that draw on the infused powers of wind, lightning, and ice.*
> **Cost** **$205** · E $175 · H $220 · I $245 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 48 · **Damage** 1 · **Pierce** 4 · **Cooldown** 1.55s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 48
- **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
- **Attack (Attack_SkywardenAttack)** camo ✗
  - **Weapon (MainWeapon)** cooldown 1.55s
    - **RandomArcEmission** spread 12° · count 1
    - **Projectile** pierce 4
      - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
      - **TravelStraitSlowdown** speed 450 · lasts 0.16s · slowdown Speed 20 · min Speed 50 · max Distance 75
      - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
      - **DamageImmunityBypass** properties None
      - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
  - **Weapon (LongWeapon)** cooldown 1.55s
    - **RandomArcEmission** spread 12° · count 1
    - **Projectile (LongProjectile)** pierce 4
      - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
      - **Travel** speed 450 · lasts 0.16s
      - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
      - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
      - **DamageImmunityBypass** properties None
      - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
- **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Aerial Attunement $140 → Zephyr Sense $175 → Wind Weaver $1,200 → Galesage $3,000 → Farwind Seer $19,000
  total for 500: $23,720
- **Path 2** Storm's Pulse $175 → Thundering Arc $275 → Galvanic Conduit $2,500 → Thunder's Decree $3,500 → Stormwrath Archon $32,000
  total for 050: $38,655
- **Path 3** Shatterpoint $150 → Icebore $250 → Coldchain $1,500 → Frozen Verdict $3,900 → Winter's Mercy $20,000
  total for 005: $26,005
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Aerial Attunement**
**$140** · E $120 · H $150 · I $165
Total $345 · XP to unlock 150
*Greatly increases own range, and the range for nearby Monkeys up to 1 tier higher, stacking up to 3 times.*
%% col-break:68 %%
**Changes** (100)
- **Tower**: range 48 → range 58
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › TravelStraitSlowdown**: lasts 0.16s → lasts 0.1933s · max Distance 75 → max Distance 90
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Travel**: lasts 0.16s → lasts 0.1933s
- new **Range buff**: max Stack Size 3 · additive 3 · max Stacks 3 · exclude Add To Subtower yes
- new **Range buff › FilterHighestTowerTier**: max Tier 2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Zephyr Sense**
**$175** · E $150 · H $190 · I $210
Total $520 · XP to unlock 550
*Can detect Camo Bloons, and can toggle long-range stance to attack slower with pinpoint accuracy over great distance.*
%% col-break:68 %%
**Changes** (200)
- **Attack (Attack_SkywardenAttack)**: camo ✗ → camo ✓
- **Range buff › FilterHighestTowerTier**: max Tier 2 → max Tier 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Wind Weaver**
**$1,200** · E $1,020 · H $1,295 · I $1,440
Total $1,720 · XP to unlock 2,750
*Wind Combo attack first causes Bloons to periodically be blown back, then produces extra arrows from the target, then pulls other Bloons backwards to the target.*
%% col-break:68 %%
**Changes** (300)
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › RandomArcEmission › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash**: windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › Damage**: damage 1 · max damage -1 · can't damage Lead, Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › TravelStraitSlowdown**: speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonStateAndType**: bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Emission**: spread 45° · count 2
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Emission › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindVacuum)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindVacuum) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindVacuum) › Wind**: distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindVacuum) › TravelAlongPath**: disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › EmissionAtClosestPathSegment**: count 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › EmissionAtClosestPathSegment › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › RandomArcEmission › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash**: windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › Damage**: damage 1 · max damage -1 · can't damage Lead, Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › TravelStraitSlowdown**: speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonStateAndType**: bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Emission**: spread 45° · count 2
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Emission › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindVacuum)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindVacuum) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindVacuum) › Wind**: distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindVacuum) › TravelAlongPath**: disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › EmissionAtClosestPathSegment**: count 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › EmissionAtClosestPathSegment › EmissionRotationOffProjectileDirection**: starting Offset -45 · angle In Between 45 · always Centre yes
- **Range buff › FilterHighestTowerTier**: max Tier 3 → max Tier 4

> [!abstract]- Full stats at 300
> - **Tower** range 58
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✓
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.1933s · slowdown Speed 20 · min Speed 50 · max Distance 90
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 2
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile (LongProjectile)** pierce 4
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.1933s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 2
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **Range buff** max Stack Size 3 · additive 3 · max Stacks 3 · exclude Add To Subtower yes
>   - **FilterHighestTowerTier** max Tier 4
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Galesage**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $4,720 · XP to unlock 16,000
*Attacks in quick volleys and disables Camo from Bloons within radius.*
%% col-break:68 %%
**Changes** (400)
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**: damage Additive 1 → damage Additive 2
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › BurstWeaponIncreasingArcBehavior**: every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**: damage Additive 1 → damage Additive 2
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › BurstWeaponIncreasingArcBehavior**: every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
- **Range buff › FilterHighestTowerTier**: max Tier 4 → max Tier 5

> [!abstract]- Full stats at 400
> - **Tower** range 58
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✓
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile** pierce 4
>       - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.1933s · slowdown Speed 20 · min Speed 50 · max Distance 90
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 2 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 2
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **BurstWeaponIncreasingArcBehavior** every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile (LongProjectile)** pierce 4
>       - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.1933s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 2 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 2
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **BurstWeaponIncreasingArcBehavior** every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **Range buff** max Stack Size 3 · additive 3 · max Stacks 3 · exclude Add To Subtower yes
>   - **FilterHighestTowerTier** max Tier 5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Farwind Seer**
**$19,000** · E $16,150 · H $20,520 · I $22,800
Total $23,720 · XP to unlock 30,000
*True mastery of the wind knows no bounds. The arrow's sting grows deadlier the further the air currents reach.*
%% col-break:68 %%
**Changes** (500)
- new **TowerRangeDamageBuff**: base Range 65 · bonus Tier Range 5 · bonus Amount 1 · damage Cap 20
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**: damage 2 → damage 5
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › Damage**: damage 2 → damage 5
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Emission**: count 2 → count 4
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: damage 2 → damage 5
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › Damage**: damage 2 → damage 5
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Emission**: count 2 → count 4
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Windlash › Projectile (WindlashArrow) › DamageModifierForBloonState**

> [!abstract]- Full stats at 500
> - **Tower** range 58
> - **TowerRangeDamageBuff** base Range 65 · bonus Tier Range 5 · bonus Amount 1 · damage Cap 20
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✓
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile** pierce 4
>       - **Damage** damage 5 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.1933s · slowdown Speed 20 · min Speed 50 · max Distance 90
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 5 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 4
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **BurstWeaponIncreasingArcBehavior** every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 12° · count 1
>       - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **Projectile (LongProjectile)** pierce 4
>       - **Damage** damage 5 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.1933s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties None
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Windlash** windlash Duration 2 · distance Min 10 · distance Max 20 · wind Interval 0.5 · speed Multiplier 1 · overlay Stage Two Windlash2 · overlay Stage Three Windlash3
>         - **Projectile (WindlashArrow)** pierce 4
>           - **Damage** damage 5 · max damage -1 · can't damage Lead, Frozen
>           - **TravelStraitSlowdown** speed 450 · lasts 0.1289s · min Speed 50 · max Distance 60
>           - **DamageImmunityBypass** properties None
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>         - **Emission** spread 45° · count 4
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>         - **Projectile (WindVacuum)** pierce 4
>           - **DamageImmunityBypass** properties None
>           - **Wind** distance Min 20 · distance Max 40 · chance 100 · speed Multiplier 2
>           - **TravelAlongPath** disable Rotate With Path Direction yes · speed 300 · lasts 0.8333s
>         - **EmissionAtClosestPathSegment** count 1
>           - **EmissionRotationOffProjectileDirection** starting Offset -45 · angle In Between 45 · always Centre yes
>     - **BurstWeaponIncreasingArcBehavior** every 0.15 · count 3 · always Empty Clip yes · angle Increases 35, 45, 55
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **Range buff** max Stack Size 3 · additive 3 · max Stacks 3 · exclude Add To Subtower yes
>   - **FilterHighestTowerTier** max Tier 5
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Storm's Pulse**
**$175** · E $150 · H $190 · I $210
Total $380 · XP to unlock 175
*Arrows pulse with Energy, flying faster, and building even more attack speed from successfully hitting Bloons.*
%% col-break:68 %%
**Changes** (010)
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**: can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › TravelStraitSlowdown**: speed 450 → speed 675 · lasts 0.16s → lasts 0.1067s · max Distance 75 → max Distance 67.5
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Travel**: speed 450 → speed 675 · lasts 0.16s → lasts 0.1067s
- **DamageBasedAttackSpeed**: max Stacks 10 → max Stacks 20
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Thundering Arc**
**$275** · E $235 · H $295 · I $330
Total $655 · XP to unlock 650
*Arrows unleash a burst of plasma that grows in size over distance. Can fire over walls and be set to target a location.*
%% col-break:68 %%
**Changes** (020)
- **Attack (Attack_SkywardenAttack)**: attack Through Walls yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon)**: cooldown 1.55s · store Target On Animation Start yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › RandomArcEmission**: spread 12° · count 1
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile**: max pierce 1 · pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction**: fraction 1 · distance Interval 10 · pierce Per Interval 1 · radius Per Interval 1
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Damage**: damage 1 · max damage -1 · can't damage Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › DamageModifierForBloonStateAndType**: bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › CollideReducePierceForBloonState**: bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: can't damage Lead, Purple → can't damage Purple
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › RandomArcEmission**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › TravelStraitSlowdown**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageModifierForBloonStateAndType**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageImmunityBypass**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › CollideReducePierceForBloonState**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Galvanic Conduit**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $3,155 · XP to unlock 3,000
*Lightning Combo attack charges hit Bloons to attract Energy and Plasma Projectiles, then to produce chain lightning when hit by Sharp or Shatter damage, then strikes the target with high damage stun.*
%% col-break:68 %%
**Changes** (030)
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized**: duration 2 · turn Strength 0.3 · max Angle 160 · magnet Bloon Properties Purple, Glass · chain Lightning Damage Types Sharp, Shatter · overlay Stage Two Galvanised2 · overlay Stage Three Galvanised3 · stun Duration 3 · stun Damage 10
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile)**: pierce 4
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › Damage**: damage 3 · max damage -1 · can't damage Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › DamageModifierForBloonStateAndType**: bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › Lightning**: splits 1 · split Range 24 · delay 0.05 · target Last yes
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile)**: bloon Id Moab,Ddt · bloon Ids Moab, Ddt · damage Additive 1
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile) #2**: bloon Id Bfb · bloon Ids Bfb · damage Additive 0.5
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile) #3**: bloon Id Zomg · bloon Ids Zomg
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › Lifetime**: rounds 1 · use Round Time yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Bonus damage (Ceramic,Moabs,Lead)**: +3 damage vs Ceramic,Moabs,Lead
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › RandomArcEmission**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Travel**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Seeking**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageModifierForBloonStateAndType**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageImmunityBypass**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › CollideReducePierceForBloonState**

> [!abstract]- Full stats at 030
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon (ArcWeapon)** cooldown 1.55s · store Target On Animation Start yes
>     - **RandomArcEmission** spread 12° · count 1
>     - **Projectile** max pierce 1 · pierce 4
>       - **DamageImmunityBypass** properties None
>       - **CreateDistanceProjectileOnExhaustFraction** fraction 1 · distance Interval 10 · pierce Per Interval 1 · radius Per Interval 1
>         - **Projectile (Explosion)** pierce 4
>           - **Damage** damage 1 · max damage -1 · can't damage Purple
>           - **Lifetime** lasts 0.05s
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageImmunityBypass** properties None
>           - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>           - **Galvanized** duration 2 · turn Strength 0.3 · max Angle 160 · magnet Bloon Properties Purple, Glass · chain Lightning Damage Types Sharp, Shatter · overlay Stage Two Galvanised2 · overlay Stage Three Galvanised3 · stun Duration 3 · stun Damage 10
>             - **Projectile (GalvanizedProjectile)** pierce 4
>               - **Damage** damage 3 · max damage -1 · can't damage Purple
>               - **DamageImmunityBypass** properties None
>               - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>               - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
>               - **Lightning** splits 1 · split Range 24 · delay 0.05 · target Last yes
>               - **BloonTagDamageOverride (GalvanizedProjectile)** bloon Id Moab,Ddt · bloon Ids Moab, Ddt · damage Additive 1
>               - **BloonTagDamageOverride (GalvanizedProjectile) #2** bloon Id Bfb · bloon Ids Bfb · damage Additive 0.5
>               - **BloonTagDamageOverride (GalvanizedProjectile) #3** bloon Id Zomg · bloon Ids Zomg
>               - **Lifetime** rounds 1 · use Round Time yes · lasts 1s
>           - **Bonus damage (Ceramic,Moabs,Lead)** +3 damage vs Ceramic,Moabs,Lead
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120 · damage Cap 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Thunder's Decree**
**$3,500** · E $2,975 · H $3,780 · I $4,200
Total $6,655 · XP to unlock 12,000
*Combo attacks can stun ZOMGs. Thunder Charge Ability: Electrically charges nearby Monkeys, granting them faster, ricocheting projectiles that can pop Frozen Bloons.*
%% col-break:68 %%
**Changes** (040)
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction**: pierce Per Interval 1 → pierce Per Interval 1.5
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile)**: damage Additive 1 → damage Additive 2
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile) #2**: damage Additive 0.5 → damage Additive 1
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › BloonTagDamageOverride (GalvanizedProjectile) #3**: damage Additive 0.5
- new **Ability (ThunderCharge)**: cooldown 45s
- new **Ability (ThunderCharge) › ActivateProjectileSpeedSupportZone**: range 48 · speed Increase 200 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes
- new **Ability (ThunderCharge) › ActivateRicochetSupportZone**: range 48 · max Num Towers Modified ∞ · lasts 9s · use Tower Range yes · distance 100 · max Bounces 2 · target Type Close · delay 0.05
- new **Ability (ThunderCharge) › ActivateDamageBypassSupportZone**: range 48 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes · properties Frozen

> [!abstract]- Full stats at 040
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon (ArcWeapon)** cooldown 1.55s · store Target On Animation Start yes
>     - **RandomArcEmission** spread 12° · count 1
>     - **Projectile** max pierce 1 · pierce 4
>       - **DamageImmunityBypass** properties None
>       - **CreateDistanceProjectileOnExhaustFraction** fraction 1 · distance Interval 10 · pierce Per Interval 1.5 · radius Per Interval 1
>         - **Projectile (Explosion)** pierce 4
>           - **Damage** damage 1 · max damage -1 · can't damage Purple
>           - **Lifetime** lasts 0.05s
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageImmunityBypass** properties None
>           - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>           - **Galvanized** duration 2 · turn Strength 0.3 · max Angle 160 · magnet Bloon Properties Purple, Glass · chain Lightning Damage Types Sharp, Shatter · overlay Stage Two Galvanised2 · overlay Stage Three Galvanised3 · stun Duration 3 · stun Damage 10
>             - **Projectile (GalvanizedProjectile)** pierce 4
>               - **Damage** damage 3 · max damage -1 · can't damage Purple
>               - **DamageImmunityBypass** properties None
>               - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>               - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
>               - **Lightning** splits 1 · split Range 24 · delay 0.05 · target Last yes
>               - **BloonTagDamageOverride (GalvanizedProjectile)** bloon Id Moab,Ddt · bloon Ids Moab, Ddt · damage Additive 2
>               - **BloonTagDamageOverride (GalvanizedProjectile) #2** bloon Id Bfb · bloon Ids Bfb · damage Additive 1
>               - **BloonTagDamageOverride (GalvanizedProjectile) #3** bloon Id Zomg · bloon Ids Zomg · damage Additive 0.5
>               - **Lifetime** rounds 1 · use Round Time yes · lasts 1s
>           - **Bonus damage (Ceramic,Moabs,Lead)** +3 damage vs Ceramic,Moabs,Lead
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120 · damage Cap 1
> - **Ability (ThunderCharge)** cooldown 45s
>   - **ActivateProjectileSpeedSupportZone** range 48 · speed Increase 200 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes
>   - **ActivateRicochetSupportZone** range 48 · max Num Towers Modified ∞ · lasts 9s · use Tower Range yes · distance 100 · max Bounces 2 · target Type Close · delay 0.05
>   - **ActivateDamageBypassSupportZone** range 48 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes · properties Frozen
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Stormwrath Archon**
**$32,000** · E $27,200 · H $34,560 · I $38,400
Total $38,655 · XP to unlock 36,000
*Spent arrows serve as volatile conduits, lashing out in crackling fury when nearby Bloons are struck by Energy or Plasma. Thunder Charge weaves a lethal web of lightning between all conduits, obliterating anything caught in the crossfire.*
%% col-break:68 %%
**Changes** (050)
- new **LightningRodManager**: damage Types To Zap Energy, Plasma
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized**: stun Damage 10 → stun Damage 100
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Galvanized › Projectile (GalvanizedProjectile) › Damage**: damage 3 → damage 50
- **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › Bonus damage (Ceramic,Moabs,Lead)**: +3 damage vs Ceramic,Moabs,Lead → +9 damage vs Ceramic,Moabs,Lead
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit**: cooldown 3s · min Emit Distance 10
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod)**: check Collision Interval -1
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › Lifetime**: rounds ∞ · use Round Time yes · lasts 12s
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod**: scale With Tower Radius yes · tower Base Radius 48 · zap Cooldown 0.5
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod › Projectile (Lightning)**: max pierce 5 · pierce 5
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod › Projectile (Lightning) › Damage**: damage 40 · max damage -1 · can't damage Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod › Projectile (Lightning) › DamageImmunityBypass**: properties None
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod › Projectile (Lightning) › Lightning**: split Range 48 · delay 1
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › Projectile (LightningRod) › LightningRod › Projectile (Lightning) › Lifetime**: rounds ∞ · lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (ArcWeapon) › Projectile › CreateDistanceProjectileOnExhaustFraction › Projectile (Explosion) › LightningRodEmit › EmissionAtClosestPathSegment**: count 1
- new **Ability (BigThunderAbility)**: cooldown 30s
- new **Ability (BigThunderAbility) › ActivateProjectileSpeedSupportZone**: range 48 · speed Increase 200 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes
- new **Ability (BigThunderAbility) › ActivateRicochetSupportZone**: range 48 · max Num Towers Modified ∞ · lasts 9s · use Tower Range yes · distance 100 · max Bounces 2 · target Type Close · delay 0.05
- new **Ability (BigThunderAbility) › ActivateDamageBypassSupportZone**: range 48 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes · properties Frozen
- new **Ability (BigThunderAbility) › ActivateLightningRodZap**: cooldown 0.25s · damage 50 · pierce Per Jump 8 · delay Per Jump 0.05 · duration 15
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › Projectile (ThunderLightning)**: pierce 50
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › Projectile (ThunderLightning) › Damage**: damage 40 · max damage -1 · can't damage Purple
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › Projectile (ThunderLightning) › DamageImmunityBypass**: properties None
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › Projectile (ThunderLightning) › Slow**: layers ∞ · lasts 2s · chance 0.35
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › Projectile (ThunderLightning) › Lifetime**: rounds ∞ · lasts 0.05s
- new **Ability (BigThunderAbility) › ActivateLightningRodZap › LineProjectileEmission**: use Target As End Point yes · dont Use Tower Position yes · end Projectile Shares Pierce yes
- removed **Ability (ThunderCharge)**
- removed **Ability (ThunderCharge) › ActivateProjectileSpeedSupportZone**
- removed **Ability (ThunderCharge) › ActivateRicochetSupportZone**
- removed **Ability (ThunderCharge) › ActivateDamageBypassSupportZone**

> [!abstract]- Full stats at 050
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **LightningRodManager** damage Types To Zap Energy, Plasma
> - **Attack (Attack_SkywardenAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon (ArcWeapon)** cooldown 1.55s · store Target On Animation Start yes
>     - **RandomArcEmission** spread 12° · count 1
>     - **Projectile** max pierce 1 · pierce 4
>       - **DamageImmunityBypass** properties None
>       - **CreateDistanceProjectileOnExhaustFraction** fraction 1 · distance Interval 10 · pierce Per Interval 1.5 · radius Per Interval 1
>         - **Projectile (Explosion)** pierce 4
>           - **Damage** damage 1 · max damage -1 · can't damage Purple
>           - **Lifetime** lasts 0.05s
>           - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>           - **DamageImmunityBypass** properties None
>           - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>           - **Galvanized** duration 2 · turn Strength 0.3 · max Angle 160 · magnet Bloon Properties Purple, Glass · chain Lightning Damage Types Sharp, Shatter · overlay Stage Two Galvanised2 · overlay Stage Three Galvanised3 · stun Duration 3 · stun Damage 100
>             - **Projectile (GalvanizedProjectile)** pierce 4
>               - **Damage** damage 50 · max damage -1 · can't damage Purple
>               - **DamageImmunityBypass** properties None
>               - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · apply Over Max Damage yes
>               - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
>               - **Lightning** splits 1 · split Range 24 · delay 0.05 · target Last yes
>               - **BloonTagDamageOverride (GalvanizedProjectile)** bloon Id Moab,Ddt · bloon Ids Moab, Ddt · damage Additive 2
>               - **BloonTagDamageOverride (GalvanizedProjectile) #2** bloon Id Bfb · bloon Ids Bfb · damage Additive 1
>               - **BloonTagDamageOverride (GalvanizedProjectile) #3** bloon Id Zomg · bloon Ids Zomg · damage Additive 0.5
>               - **Lifetime** rounds 1 · use Round Time yes · lasts 1s
>           - **Bonus damage (Ceramic,Moabs,Lead)** +9 damage vs Ceramic,Moabs,Lead
>           - **LightningRodEmit** cooldown 3s · min Emit Distance 10
>             - **Projectile (LightningRod)** check Collision Interval -1
>               - **Lifetime** rounds ∞ · use Round Time yes · lasts 12s
>               - **LightningRod** scale With Tower Radius yes · tower Base Radius 48 · zap Cooldown 0.5
>                 - **Projectile (Lightning)** max pierce 5 · pierce 5
>                   - **Damage** damage 40 · max damage -1 · can't damage Purple
>                   - **DamageImmunityBypass** properties None
>                   - **Lightning** split Range 48 · delay 1
>                   - **Lifetime** rounds ∞ · lasts 0.05s
>             - **EmissionAtClosestPathSegment** count 1
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120 · damage Cap 1
> - **Ability (BigThunderAbility)** cooldown 30s
>   - **ActivateProjectileSpeedSupportZone** range 48 · speed Increase 200 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes
>   - **ActivateRicochetSupportZone** range 48 · max Num Towers Modified ∞ · lasts 9s · use Tower Range yes · distance 100 · max Bounces 2 · target Type Close · delay 0.05
>   - **ActivateDamageBypassSupportZone** range 48 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 9s · use Tower Range yes · properties Frozen
>   - **ActivateLightningRodZap** cooldown 0.25s · damage 50 · pierce Per Jump 8 · delay Per Jump 0.05 · duration 15
>     - **Projectile (ThunderLightning)** pierce 50
>       - **Damage** damage 40 · max damage -1 · can't damage Purple
>       - **DamageImmunityBypass** properties None
>       - **Slow** layers ∞ · lasts 2s · chance 0.35
>       - **Lifetime** rounds ∞ · lasts 0.05s
>     - **LineProjectileEmission** use Target As End Point yes · dont Use Tower Position yes · end Projectile Shares Pierce yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Shatterpoint**
**$150** · E $130 · H $160 · I $180
Total $355 · XP to unlock 200
*Improved pierce and accuracy. Low tier Frozen Bloons are shattered instantly.*
%% col-break:68 %%
**Changes** (001)
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › RandomArcEmission**: spread 12° → spread 3°
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile**: pierce 4 → pierce 6
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageModifierForBloonStateAndType**: damage Additive 7
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageImmunityBypass**: properties None → properties Frozen
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › RandomArcEmission**: spread 12° → spread 3°
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile)**: pierce 4 → pierce 6
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageModifierForBloonStateAndType**: damage Additive 7
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageImmunityBypass**: properties None → properties Frozen
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Icebore**
**$250** · E $215 · H $270 · I $300
Total $605 · XP to unlock 500
*Arrows of ice more easily pierce through and deal bonus damage to Frozen Bloons.*
%% col-break:68 %%
**Changes** (002)
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
- new **StatePoppedBasedPierce**: bloon States Freeze · buff Duration 1 · pierce Multiplier 1.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Coldchain**
**$1,500** · E $1,275 · H $1,620 · I $1,800
Total $2,105 · XP to unlock 2,750
*Ice Combo attack first slows targets, then causes Bloons to slow other nearby Bloons, then will produce freezing shrapnel from the target.*
%% col-break:68 %%
**Changes** (003)
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled**: chilled Duration 2 · slow Duration 3 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · moab Stage One Slow Mod 1 · moab Stage Two Slow Mod 1 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Travel**: speed 450 · lasts 0.08s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 3 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Freeze**: layers ∞ · percent Chance To Freeze 35 · boss Immunity yes · apply After Damage yes · lasts 1.5s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Freeze › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › AddHeatToBloon**: heat Amount -30
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled**: chilled Duration 2 · slow Duration 1 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · moab Stage One Slow Mod 1 · moab Stage Two Slow Mod 1 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Travel**: speed 450 · lasts 0.08s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 3 · apply Over Max Damage yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Freeze**: layers ∞ · percent Chance To Freeze 35 · boss Immunity yes · apply After Damage yes · lasts 1.5s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Freeze › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › AddHeatToBloon**: heat Amount -30

> [!abstract]- Full stats at 003
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✗
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile** pierce 6
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.16s · slowdown Speed 20 · min Speed 50 · max Distance 75
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 3 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · moab Stage One Slow Mod 1 · moab Stage Two Slow Mod 1 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.08s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 3 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>       - **AddHeatToBloon** heat Amount -30
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile (LongProjectile)** pierce 6
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.16s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 1 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · moab Stage One Slow Mod 1 · moab Stage Two Slow Mod 1 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.08s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 3 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>       - **AddHeatToBloon** heat Amount -30
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **StatePoppedBasedPierce** bloon States Freeze · buff Duration 1 · pierce Multiplier 1.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Frozen Verdict**
**$3,900** · E $3,315 · H $4,210 · I $4,680
Total $6,005 · XP to unlock 14,000
*Destroying a Frozen Bloon leaves volatile icesplosive remains on the track to slow Bloons and explode in an icy burst when they expire.*
%% col-break:68 %%
**Changes** (004)
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageModifierForBloonState**: damage Additive 1 → damage Additive 4
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled**: affect Moab yes · moab Stage One Slow Mod 1 → moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 1 → moab Stage Two Slow Mod 0.95
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Damage**: damage 3 → damage 6
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: damage Additive 3 → damage Additive 6
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Freeze**: can Freeze Moabs yes
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Freeze › Damage**: damage 3 → damage 6
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState**: bloon States Freeze · must Be Popped yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › EmissionAtClosestPathSegment**: count 1
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › AddHeatToBloon**: heat Amount -30 → heat Amount -100
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: damage 1 → damage 2
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageModifierForBloonState**: damage Additive 1 → damage Additive 4
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled**: affect Moab yes · moab Stage One Slow Mod 1 → moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 1 → moab Stage Two Slow Mod 0.95
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Damage**: damage 3 → damage 6
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: damage Additive 3 → damage Additive 6
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Freeze**: can Freeze Moabs yes
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Freeze › Damage**: damage 3 → damage 6
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState**: bloon States Freeze · must Be Popped yes
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 3 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › EmissionAtClosestPathSegment**: count 1
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › AddHeatToBloon**: heat Amount -30 → heat Amount -100

> [!abstract]- Full stats at 004
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **Attack (Attack_SkywardenAttack)** camo ✗
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile** pierce 6
>       - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.16s · slowdown Speed 20 · min Speed 50 · max Distance 75
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 3 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · affect Moab yes · moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 0.95 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.08s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 6 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · can Freeze Moabs yes · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>       - **EmitOnDamageWithState** bloon States Freeze · must Be Popped yes
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>         - **EmissionAtClosestPathSegment** count 1
>       - **AddHeatToBloon** heat Amount -100
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile (LongProjectile)** pierce 6
>       - **Damage** damage 2 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.16s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 4 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 1 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · affect Moab yes · moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 0.95 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.08s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 6 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · can Freeze Moabs yes · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>       - **EmitOnDamageWithState** bloon States Freeze · must Be Popped yes
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 3 · max damage -1 · can't damage White, Purple
>         - **EmissionAtClosestPathSegment** count 1
>       - **AddHeatToBloon** heat Amount -100
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **StatePoppedBasedPierce** bloon States Freeze · buff Duration 1 · pierce Multiplier 1.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Winter's Mercy**
**$20,000** · E $17,000 · H $21,600 · I $24,000
Total $26,005 · XP to unlock 32,000
*Winter's bite deepens in the presence of more frozen Bloons, drawing a brief surge of damage from shattered foes. Frozen MOABs burst in ruinous iceplosions.*
%% col-break:68 %%
**Changes** (005)
- new **WintersMercyTowerBuff**: bloon In Range Damage Buff 1 · buff Per Bloon Amount 3 · max Damage Bonus 8 · destroy Frozen Buff Duration 6
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Damage**: damage 2 → damage 4
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › DamageModifierForBloonState**: damage Additive 4 → damage Additive 8
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › Travel**: lasts 0.08s → lasts 0.1333s
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: damage Additive 6 → damage Additive 12
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit)**: bloon States Freeze · must Be Popped yes
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (FrozenRemainsEmit) › EmissionAtClosestPathSegment**: count 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit)**: bloon States Freeze · bloon Ids Moabs
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState (MoabFrozenRemainsEmit) › EmissionAtClosestPathSegment**: count 1
- **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › AddHeatToBloon**: heat Amount -100 → heat Amount -500
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Damage**: damage 2 → damage 4
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › DamageModifierForBloonState**: damage Additive 4 → damage Additive 8
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › Travel**: lasts 0.08s → lasts 0.1333s
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › Chilled › Projectile (IceShard) › DamageModifierForBloonState**: damage Additive 6 → damage Additive 12
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (FrozenRemainsEmit) › EmissionAtClosestPathSegment**: count 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit)**: bloon States Freeze · must Be Popped yes · bloon Ids Moabs
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains)**: pierce 6
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Slow**: layers ∞ · lasts 3s · multiplier 0.5 · chance 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion**: fraction 1
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion)**: pierce 3
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › DamageImmunityBypass**: properties Frozen
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze**: layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › Freeze › Damage**: damage 5 · max damage -1 · can't damage White, Purple
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion)**: bloon Id Moab · bloon Ids Moab · damage Additive 50
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #2**: bloon Id Ddt · bloon Ids Ddt · damage Additive 100
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #3**: bloon Id Bfb · bloon Ids Bfb · damage Additive 150
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #4**: bloon Id Zomg · bloon Ids Zomg · damage Additive 400
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › Projectile (FrozenRemains) › FrozenRemainsExplosion › Projectile (Explosion) › BloonTagDamageOverride (Explosion) #5**: bloon Id Bad · bloon Ids Bad · damage Additive 10000
- new **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState (MoabFrozenRemainsEmit) › EmissionAtClosestPathSegment**: count 1
- **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › AddHeatToBloon**: heat Amount -100 → heat Amount -500
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › AgeRandom**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Slow**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (MainWeapon) › Projectile › EmitOnDamageWithState › EmissionAtClosestPathSegment**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › AgeRandom**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Slow**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion)**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › DamageImmunityBypass**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › Projectile (FrozenRemains) › Splits into › Projectile (Explosion) › Freeze › Damage**
- removed **Attack (Attack_SkywardenAttack) › Weapon (LongWeapon) › Projectile (LongProjectile) › EmitOnDamageWithState › EmissionAtClosestPathSegment**

> [!abstract]- Full stats at 005
> - **Tower** range 48
> - **ToggleFocusStance** range Multiplier 1.35 · rate Multiplier 1.25 · projectilelifespan Multiplier 1.1
> - **WintersMercyTowerBuff** bloon In Range Damage Buff 1 · buff Per Bloon Amount 3 · max Damage Bonus 8 · destroy Frozen Buff Duration 6
> - **Attack (Attack_SkywardenAttack)** camo ✗
>   - **Weapon (MainWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile** pierce 6
>       - **Damage** damage 4 · max damage -1 · can't damage Lead, Frozen
>       - **TravelStraitSlowdown** speed 450 · lasts 0.16s · slowdown Speed 20 · min Speed 50 · max Distance 75
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 8 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 3 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · affect Moab yes · moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 0.95 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.1333s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 12 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · can Freeze Moabs yes · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>       - **EmitOnDamageWithState (FrozenRemainsEmit)** bloon States Freeze · must Be Popped yes
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>           - **FrozenRemainsExplosion** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>         - **EmissionAtClosestPathSegment** count 1
>       - **EmitOnDamageWithState (MoabFrozenRemainsEmit)** bloon States Freeze · bloon Ids Moabs
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>           - **FrozenRemainsExplosion** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>         - **EmissionAtClosestPathSegment** count 1
>       - **AddHeatToBloon** heat Amount -500
>   - **Weapon (LongWeapon)** cooldown 1.55s
>     - **RandomArcEmission** spread 3° · count 1
>     - **Projectile (LongProjectile)** pierce 6
>       - **Damage** damage 4 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 450 · lasts 0.16s
>       - **Seeking** distance 120 · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate 360
>       - **DamageModifierForBloonStateAndType** bloon States Freeze · bloon Types Blue, Green, Yellow, Pink · damage Multiplier 1 · damage Additive 7 · apply Over Max Damage yes
>       - **DamageImmunityBypass** properties Frozen
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 8 · apply Over Max Damage yes
>       - **CollideReducePierceForBloonState** bloon States Freeze · extra Pierce 1 · percent Chance Of Pierce Reduce 50
>       - **Chilled** chilled Duration 2 · slow Duration 1 · pierce Cost -1 · multiplier 0.75 · radius Multiplier 0.8 · slow Radius 8 · affect Moab yes · moab Stage One Slow Mod 0.9 · moab Stage Two Slow Mod 0.95 · shrapnel Range 300 · shrapnel Count 2 · overlay Stage Two Chilled2 · overlay Stage Three Chilled3
>         - **Projectile (IceShard)** pierce 3
>           - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>           - **Travel** speed 450 · lasts 0.1333s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 12 · apply Over Max Damage yes
>           - **Freeze** layers ∞ · percent Chance To Freeze 35 · can Freeze Moabs yes · boss Immunity yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 6 · max damage -1 · can't damage White, Purple
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>           - **FrozenRemainsExplosion** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>         - **EmissionAtClosestPathSegment** count 1
>       - **EmitOnDamageWithState (MoabFrozenRemainsEmit)** bloon States Freeze · must Be Popped yes · bloon Ids Moabs
>         - **Projectile (FrozenRemains)** pierce 6
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 2 · max Lifespan 4
>           - **Slow** layers ∞ · lasts 3s · multiplier 0.5 · chance 100
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>           - **FrozenRemainsExplosion** fraction 1
>             - **Projectile (Explosion)** pierce 3
>               - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **Lifetime** lasts 0.05s
>               - **DamageImmunityBypass** properties Frozen
>               - **Freeze** layers 6 · boss Immunity yes · cascade Mutators yes · apply After Damage yes · lasts 1s
>                 - **Damage** damage 5 · max damage -1 · can't damage White, Purple
>               - **BloonTagDamageOverride (Explosion)** bloon Id Moab · bloon Ids Moab · damage Additive 50
>               - **BloonTagDamageOverride (Explosion) #2** bloon Id Ddt · bloon Ids Ddt · damage Additive 100
>               - **BloonTagDamageOverride (Explosion) #3** bloon Id Bfb · bloon Ids Bfb · damage Additive 150
>               - **BloonTagDamageOverride (Explosion) #4** bloon Id Zomg · bloon Ids Zomg · damage Additive 400
>               - **BloonTagDamageOverride (Explosion) #5** bloon Id Bad · bloon Ids Bad · damage Additive 10000
>         - **EmissionAtClosestPathSegment** count 1
>       - **AddHeatToBloon** heat Amount -500
> - **DamageBasedAttackSpeed** damage Threshold 1 · increase Per Threshold 0.05 · max Stacks 10 · max Time In Frames Without Damage 120 · damage Cap 1
> - **StatePoppedBasedPierce** bloon States Freeze · buff Duration 1 · pierce Multiplier 1.5
%% col-end %%
