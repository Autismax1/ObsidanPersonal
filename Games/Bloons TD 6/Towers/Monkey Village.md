---
tags:
  - btd6/tower
  - btd6/tower/support
category: "Support"
cost: 1200
cost_hard: 1295
range: 40
camo: false
cant_damage: []
path_1:
  - Bigger Radius
  - Jungle Drums
  - Primary Training
  - Primary Mentoring
  - Primary Expertise
path_2:
  - Grow Blocker
  - Radar Scanner
  - Monkey Intelligence Bureau
  - Call to Arms
  - Homeland Defense
path_3:
  - Monkey Business
  - Monkey Commerce
  - Monkey Town
  - Monkey City
  - Monkeyopolis
paragon: ""
---

# Monkey Village

[[Bloons TD 6]] › [[Towers]] · **Support** · game data v57.4

> [!summary] At a glance
> *Hub of Monkey industry, has a number of different benefits to aid all of your Monkeys. Increases range of all monkeys in its radius by 10%.*
> **Cost** **$1,200** · E $1,020 · H $1,295 · I $1,440 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 40 · **Damage** — · **Pierce** — · **Cooldown** —s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 40
- **Attack (SharedAttack)** camo ✗
- **Range buff** multiplier 0.1
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Bigger Radius $400 → Jungle Drums $1,500 → Primary Training $800 → Primary Mentoring $2,500 → Primary Expertise $25,000
  total for 500: $31,400
- **Path 2** Grow Blocker $250 → Radar Scanner $2,000 → Monkey Intelligence Bureau $7,500 → Call to Arms $20,000 → Homeland Defense $40,000
  total for 050: $70,950
- **Path 3** Monkey Business $500 → Monkey Commerce $500 → Monkey Town $10,000 → Monkey City $3,000 → Monkeyopolis $5,000
  total for 005: $20,200
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Radius**
**$400** · E $340 · H $430 · I $480
Total $1,600 · XP to unlock 160
*Increases influence radius of the Village.*
%% col-break:68 %%
**Changes** (100)
- **Tower**: range 40 → range 48
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Jungle Drums**
**$1,500** · E $1,275 · H $1,620 · I $1,800
Total $3,100 · XP to unlock 1,000
*Increases attack speed of all Monkeys in the radius.*
%% col-break:68 %%
**Changes** (200)
- new **Attack speed buff**: multiplier 0.85
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Primary Training**
**$800** · E $680 · H $865 · I $960
Total $3,900 · XP to unlock 2,000
*All Primary Monkeys in radius get more range, pierce and projectile speed.*
%% col-break:68 %%
**Changes** (300)
- new **Pierce buff**: pierce 1
- new **Pierce buff › FilterInSet**: tower Sets 1
- new **ProjectileSpeedSupport**: multiplier 0.25
- new **ProjectileSpeedSupport › FilterInSet**: tower Sets 1
- new **Range buff (PrimaryTraining)**: multiplier 0.1
- new **Range buff (PrimaryTraining) › FilterInSet**: tower Sets 1

> [!abstract]- Full stats at 300
> - **Tower** range 48
> - **Attack (SharedAttack)** camo ✗
> - **Range buff** multiplier 0.1
> - **Attack speed buff** multiplier 0.85
> - **Pierce buff** pierce 1
>   - **FilterInSet** tower Sets 1
> - **ProjectileSpeedSupport** multiplier 0.25
>   - **FilterInSet** tower Sets 1
> - **Range buff (PrimaryTraining)** multiplier 0.1
>   - **FilterInSet** tower Sets 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Primary Mentoring**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $6,400 · XP to unlock 12,000
*Increased range. All Primary Monkeys in radius get tier 1 upgrades for free, increased range and reduced ability cooldowns.*
%% col-break:68 %%
**Changes** (400)
- **Tower**: range 48 → range 55
- new **FreeUpgradeSupport**: upgrade 1
- new **FreeUpgradeSupport › FilterInSet**: tower Sets 1
- new **AbilityCooldownScaleSupport**: ability Cooldown Speed Scale 1.15 · mutator Priority 1
- new **AbilityCooldownScaleSupport › FilterInSet**: tower Sets 1
- new **Range buff (PrimaryMentoring)**: additive 5
- new **Range buff (PrimaryMentoring) › FilterInSet**: tower Sets 1

> [!abstract]- Full stats at 400
> - **Tower** range 55
> - **Attack (SharedAttack)** camo ✗
> - **Range buff** multiplier 0.1
> - **Attack speed buff** multiplier 0.85
> - **Pierce buff** pierce 1
>   - **FilterInSet** tower Sets 1
> - **ProjectileSpeedSupport** multiplier 0.25
>   - **FilterInSet** tower Sets 1
> - **Range buff (PrimaryTraining)** multiplier 0.1
>   - **FilterInSet** tower Sets 1
> - **FreeUpgradeSupport** upgrade 1
>   - **FilterInSet** tower Sets 1
> - **AbilityCooldownScaleSupport** ability Cooldown Speed Scale 1.15 · mutator Priority 1
>   - **FilterInSet** tower Sets 1
> - **Range buff (PrimaryMentoring)** additive 5
>   - **FilterInSet** tower Sets 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Primary Expertise**
**$25,000** · E $21,250 · H $27,000 · I $30,000
Total $31,400 · XP to unlock 32,000
*Adds Mega Ballista attack, plus all Primary Monkeys in radius get more popping power, ability cooldowns reduced further and tier 1 and 2 upgrades for free.*
%% col-break:68 %%
**Changes** (500)
- new **Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Attack › Weapon**: cooldown 3s
- new **Attack › Weapon › Projectile**: pierce 100
- new **Attack › Weapon › Projectile › Damage**: damage 10
- new **Attack › Weapon › Projectile › Bounces to new target**: distance 90 · max Bounces ∞ · delay 0.05
- new **Attack › Weapon › Projectile › Travel**: speed 400 · lasts 2.5s
- new **Attack › Weapon › Projectile › Bonus damage (Moabs,Ceramic)**: +270 damage vs Moabs,Ceramic
- new **Attack › Weapon › Projectile › CollideExtraPierceReduction**: bloon Tag Moabs · extra Amount 9
- **Pierce buff**: pierce 1 → pierce 3
- **FreeUpgradeSupport**: upgrade 1 → upgrade 2
- **AbilityCooldownScaleSupport**: ability Cooldown Speed Scale 1.15 → ability Cooldown Speed Scale 1.25

> [!abstract]- Full stats at 500
> - **Tower** range 55
> - **Attack (SharedAttack)** camo ✗
> - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 3s
>     - **Projectile** pierce 100
>       - **Damage** damage 10
>       - **Bounces to new target** distance 90 · max Bounces ∞ · delay 0.05
>       - **Travel** speed 400 · lasts 2.5s
>       - **Bonus damage (Moabs,Ceramic)** +270 damage vs Moabs,Ceramic
>       - **CollideExtraPierceReduction** bloon Tag Moabs · extra Amount 9
> - **Range buff** multiplier 0.1
> - **Attack speed buff** multiplier 0.85
> - **Pierce buff** pierce 3
>   - **FilterInSet** tower Sets 1
> - **ProjectileSpeedSupport** multiplier 0.25
>   - **FilterInSet** tower Sets 1
> - **Range buff (PrimaryTraining)** multiplier 0.1
>   - **FilterInSet** tower Sets 1
> - **FreeUpgradeSupport** upgrade 2
>   - **FilterInSet** tower Sets 1
> - **AbilityCooldownScaleSupport** ability Cooldown Speed Scale 1.25 · mutator Priority 1
>   - **FilterInSet** tower Sets 1
> - **Range buff (PrimaryMentoring)** additive 5
>   - **FilterInSet** tower Sets 1
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Grow Blocker**
**$250** · E $215 · H $270 · I $300
Total $1,450 · XP to unlock 150
*Prevents Regrow Bloons from working while in the radius of the Village.*
%% col-break:68 %%
**Changes** (010)
- new **AddBehaviorToBloonInZone**: zone Radius 40
- new **AddBehaviorToBloonInZone › FilterWithTag**: tag Grow
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Radar Scanner**
**$2,000** · E $1,700 · H $2,160 · I $2,400
Total $3,450 · XP to unlock 2,500
*Allows all Monkeys in the radius to attack Camo Bloons.*
%% col-break:68 %%
**Changes** (020)
- **Attack (SharedAttack)**: camo ✗ → camo ✓
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Monkey Intelligence Bureau**
**$7,500** · E $6,375 · H $8,100 · I $9,000
Total $10,950 · XP to unlock 3,500
*The Bureau grants special Bloon popping knowledge, allowing nearby Monkeys to pop all Bloon types.*
%% col-break:68 %%
**Changes** (030)
- new **SupportRemoveFilterOutTag**: custom Radius -1 · remove Script With Support Mutator Id MibMutator

> [!abstract]- Full stats at 030
> - **Tower** range 40
> - **Attack (SharedAttack)** camo ✓
> - **Range buff** multiplier 0.1
> - **SupportRemoveFilterOutTag** custom Radius -1 · remove Script With Support Mutator Id MibMutator
> - **AddBehaviorToBloonInZone** zone Radius 40
>   - **FilterWithTag** tag Grow
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Call to Arms**
**$20,000** · E $17,000 · H $21,600 · I $24,000
Total $30,950 · XP to unlock 20,000
*Call to Arms Ability: Gives all Monkeys +50% attack speed and pops for a short time.*
%% col-break:68 %%
**Changes** (040)
- new **Ability (Call to Arms)**: cooldown 45s
- new **Ability (Call to Arms) › CallToArms**: multiplier 1.5 · lasts 15s

> [!abstract]- Full stats at 040
> - **Tower** range 40
> - **Attack (SharedAttack)** camo ✓
> - **Range buff** multiplier 0.1
> - **SupportRemoveFilterOutTag** custom Radius -1 · remove Script With Support Mutator Id MibMutator
> - **AddBehaviorToBloonInZone** zone Radius 40
>   - **FilterWithTag** tag Grow
> - **Ability (Call to Arms)** cooldown 45s
>   - **CallToArms** multiplier 1.5 · lasts 15s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Homeland Defense**
**$40,000** · E $34,000 · H $43,200 · I $48,000
Total $70,950 · XP to unlock 30,000
*Ability now increases attack speed and pops by 100% for all Monkeys for 20 seconds.*
%% col-break:68 %%
**Changes** (050)
- new **Ability (Homeland Defense)**: cooldown 45s
- new **Ability (Homeland Defense) › CallToArms**: multiplier 2 · lasts 20s
- removed **Ability (Call to Arms)**
- removed **Ability (Call to Arms) › CallToArms**

> [!abstract]- Full stats at 050
> - **Tower** range 40
> - **Attack (SharedAttack)** camo ✓
> - **Range buff** multiplier 0.1
> - **SupportRemoveFilterOutTag** custom Radius -1 · remove Script With Support Mutator Id MibMutator
> - **AddBehaviorToBloonInZone** zone Radius 40
>   - **FilterWithTag** tag Grow
> - **Ability (Homeland Defense)** cooldown 45s
>   - **CallToArms** multiplier 2 · lasts 20s
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Monkey Business**
**$500** · E $425 · H $540 · I $600
Total $1,700 · XP to unlock 250
*Provides 10% discount to all Monkeys and upgrades tier 3 or less purchased in the radius of the Village.*
%% col-break:68 %%
**Changes** (001)
- new **Discount**: max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name DiscountZoneMajor · tier Cap 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Monkey Commerce**
**$500** · E $425 · H $540 · I $600
Total $2,200 · XP to unlock 750
*An additional 5% discount that can stack with up to 2 other Villages with this upgrade.*
%% col-break:68 %%
**Changes** (002)
- new **Discount (DiscountZoneMajor)**: max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name DiscountZoneMajor · tier Cap 3
- new **Discount (DiscountZoneMinor)**: max Stack Size 3 · discount Multiplier 0.05 · stack Limit 3 · stack Name DiscountZoneMinor · tier Cap 3
- removed **Discount**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Monkey Town**
**$10,000** · E $8,500 · H $10,800 · I $12,000
Total $12,200 · XP to unlock 3,000
*All Monkeys within the radius of the Monkey Town get extra cash per Bloon pop.*
%% col-break:68 %%
**Changes** (003)
- new **AddBehaviorToTowerSupport › CashIncrease**: multiplier 1.5
- new **CashIncrease**: multiplier 1.5

> [!abstract]- Full stats at 003
> - **Tower** range 40
> - **Attack (SharedAttack)** camo ✗
> - **Range buff** multiplier 0.1
> - **Discount (DiscountZoneMajor)** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name DiscountZoneMajor · tier Cap 3
> - **Discount (DiscountZoneMinor)** max Stack Size 3 · discount Multiplier 0.05 · stack Limit 3 · stack Name DiscountZoneMinor · tier Cap 3
>   - **CashIncrease** multiplier 1.5
> - **CashIncrease** multiplier 1.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Monkey City**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $15,200 · XP to unlock 15,500
*Increases influence radius, cash generation in radius, and gives you a free Dart Monkey every round.*
%% col-break:68 %%
**Changes** (004)
- **Tower**: range 40 → range 50
- new **MonkeyCity**: rounds Till Multiplier 1 · tower Id DartMonkey
- new **MonkeyCityIncomeSupport**: unique Mutator Id MonkeyCityIncomeSupportMutator · income Modifier 1.2
- new **MonkeyopolisUpgradeCost**: cost Per Farm 5000 · path 2 · tower Filter BananaFarm

> [!abstract]- Full stats at 004
> - **Tower** range 50
> - **Attack (SharedAttack)** camo ✗
> - **Range buff** multiplier 0.1
> - **Discount (DiscountZoneMajor)** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name DiscountZoneMajor · tier Cap 3
> - **Discount (DiscountZoneMinor)** max Stack Size 3 · discount Multiplier 0.05 · stack Limit 3 · stack Name DiscountZoneMinor · tier Cap 3
>   - **CashIncrease** multiplier 1.5
> - **CashIncrease** multiplier 1.5
> - **MonkeyCity** rounds Till Multiplier 1 · tower Id DartMonkey
> - **MonkeyCityIncomeSupport** unique Mutator Id MonkeyCityIncomeSupportMutator · income Modifier 1.2
> - **MonkeyopolisUpgradeCost** cost Per Farm 5000 · path 2 · tower Filter BananaFarm
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Monkeyopolis**
**$5,000** · E $4,250 · H $5,400 · I $6,000
Total $20,200 · XP to unlock 28,000
*Absorbs all nearby Banana Farms and their income, freeing up space for new Monkeys.*
%% col-break:68 %%
**Changes** (005)
- new **Monkeyopolis**: filter Tower BananaFarm · value Required For Crate 2000 · cash From Crate 200 · base Income 1000 · crates Per Round 10
- new **Attack (Farm)**: camo ✓ · attack Through Walls yes
- new **Attack (Farm) › Weapon**: cooldown 0.05s
- new **Attack (Farm) › Weapon › Projectile**: pierce ∞
- new **Attack (Farm) › Weapon › Projectile › Pickup**: collect Radius 50
- new **Attack (Farm) › Weapon › Projectile › Cash**: emitted By Cash Earned Multiplier 1
- new **Attack (Farm) › Weapon › Projectile › Lifetime**: rounds ∞ · lasts 15s
- new **Attack (Farm) › Weapon › WeaponRateMin**: min 0.05
- new **Attack (Farm) › RandomPositionBasic**: min Radius 20 · max Radius 50
- removed **MonkeyopolisUpgradeCost**

> [!abstract]- Full stats at 005
> - **Tower** range 50
> - **Attack (SharedAttack)** camo ✗
> - **Range buff** multiplier 0.1
> - **Discount (DiscountZoneMajor)** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name DiscountZoneMajor · tier Cap 3
> - **Discount (DiscountZoneMinor)** max Stack Size 3 · discount Multiplier 0.05 · stack Limit 3 · stack Name DiscountZoneMinor · tier Cap 3
>   - **CashIncrease** multiplier 1.5
> - **CashIncrease** multiplier 1.5
> - **MonkeyCity** rounds Till Multiplier 1 · tower Id DartMonkey
> - **MonkeyCityIncomeSupport** unique Mutator Id MonkeyCityIncomeSupportMutator · income Modifier 1.2
> - **Monkeyopolis** filter Tower BananaFarm · value Required For Crate 2000 · cash From Crate 200 · base Income 1000 · crates Per Round 10
> - **Attack (Farm)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 0.05s
>     - **Projectile** pierce ∞
>       - **Pickup** collect Radius 50
>       - **Cash** emitted By Cash Earned Multiplier 1
>       - **Lifetime** rounds ∞ · lasts 15s
>     - **WeaponRateMin** min 0.05
>   - **RandomPositionBasic** min Radius 20 · max Radius 50
%% col-end %%
