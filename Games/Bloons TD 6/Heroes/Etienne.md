---
tags:
  - btd6/hero
cost: 650
cost_hard: 700
xp_scale: 1
range: 55
camo: false
role: "Drone Operator"
---

# Etienne

[[Bloons TD 6]] › [[Heroes]] · **Drone Operator** · game data v57.4

> [!summary] At a glance
> *This high-tech hero can pursue the Bloons wherever they go with his remote controlled drone.*
> **Cost** **$650** · E $555 · H $700 · I $780 · **XP to level 20** 213,560 (×1 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 55 · **Damage** — · **Pierce** — · **Cooldown** —s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 55
- **DroneSupport** count 1 · spawn Anim State -1 · spawn Marker Starts X 14.14, 5.176, -5.176, -14.14 · spawn Marker Starts Y 14.14, 19.32, 19.32, 14.14 · spawn Index Rotation 45 · update Target Type yes
  - **Tower (Drone)** tower Drone
- **Attack** camo ✗ · attack Through Walls yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Flies a deadly little drone around to shoot at the Bloons. |
| 2 | 180 | Etienne's range increased and Monkeys in radius get 10% more range. |
| 3 | 640 | Drone Swarm: Etienne launches 4 more temporary drones to wreak some Bloon popping havoc. |
| 4 | 1,640 | Drones increase in popping power. |
| 5 | 3,500 | Drone increased attack speed and infrared camera allows shooting of Camo Bloons. |
| 6 | 6,780 | Drone Swarm ability cooldown reduced. |
| 7 | 11,960 | Etienne now controls 2 drones at once. |
| 8 | 20,280 | UAV: all Monkeys gain Camo Bloon detection. |
| 9 | 29,660 | Drones pop an extra Bloon layer. |
| 10 | 43,280 | UCAV: high altitude surveillance drone becomes devastating combat drone for a short time. |
| 11 | 59,660 | Etienne gains a third drone to control. |
| 12 | 74,060 | Drone upgrades! Increased popping power and flight speed. |
| 13 | 90,710 | UCAV ability cooldown reduced. |
| 14 | 105,650 | Drones damage increased greatly. |
| 15 | 122,030 | UCAV damage output and duration greatly increased. |
| 16 | 139,850 | Etienne's range, drone popping power, and Drone Swarm cooldown all improved. Monkeys in radius get 20% more range. |
| 17 | 159,110 | UCAV damage output greatly increased again! |
| 18 | 179,810 | Drone damage increased. |
| 19 | 196,280 | Etienne now controls four drones all the time! |
| 20 | 213,560 | Perma-UCAV: Surveillance drone becomes permanent UCAV. When activated becomes more powerful for a short time and can pop all Bloon types. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Etienne's range increased and Monkeys in radius get 10% more range.*

- **Tower**: range 55 → range 60
- new **Range buff**: multiplier 0.1

### Level 3
*Drone Swarm: Etienne launches 4 more temporary drones to wreak some Bloon popping havoc.*

- new **Ability (Drone Swarm)**: cooldown 70s
- new **Ability (Drone Swarm) › DroneSwarm**: duration 18.5 · drone End Radius 14 · drone End Radius Squared 196
- new **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: count 4 · spawn Delay 1 · spawn Anim State 1 · spawn Marker Starts X 14.14, 5.176, -5.176, -14.14 · spawn Marker Starts Y 14.14, 19.32, 19.32, 14.14 · spawn Marker Ends X 35.36, 12.94, -12.94, -35.36 · spawn Marker Ends Y 35.36, 48.3, 48.3, 35.36 · spawn Index Rotation 30 · ignore Targeting Time 2
- new **Ability (Drone Swarm) › DroneSwarm › DroneSupport › Tower (DroneSwarmDrone)**: tower DroneSwarmDrone

### Level 4
*Drones increase in popping power.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 18.5 → duration 19

### Level 5
*Drone increased attack speed and infrared camera allows shooting of Camo Bloons.*

- **DroneSupport**: create Drone Upgrade Effect yes
- **Attack**: camo ✗ → camo ✓
- **Ability (Drone Swarm) › DroneSwarm**: duration 19 → duration 19.5
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: create Drone Upgrade Effect yes

### Level 6
*Drone Swarm ability cooldown reduced.*

- **DroneSupport**: ~~create Drone Upgrade Effect yes~~
- **Ability (Drone Swarm)**: cooldown 70s → cooldown 55s
- **Ability (Drone Swarm) › DroneSwarm**: duration 19.5 → duration 20
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: ~~create Drone Upgrade Effect yes~~

### Level 7
*Etienne now controls 2 drones at once.*

- **DroneSupport**: count 1 → count 2
- **Ability (Drone Swarm) › DroneSwarm**: duration 20 → duration 20.5

### Level 8
*UAV: all Monkeys gain Camo Bloon detection.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 20.5 → duration 21
- new **Attack (UAVSpawner)**: camo ✓ · attack Through Walls yes
- new **Attack (UAVSpawner) › Weapon**: fire Between Rounds yes · cooldown 1s
- new **Attack (UAVSpawner) › Weapon › Projectile › Travel**: lasts NaNs
- new **Attack (UAVSpawner) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **Attack (UAVSpawner) › Weapon › Projectile › CreateTower › Tower (UAV)**: tower UAV
- new **Attack (UAVSpawner) › Weapon › SubTowerFilter**: base Sub Tower Id UAV, UCAV · base Sub Tower Ids UAV, UCAV · max Number Of Sub Towers 1
- new **Attack (UAVSpawner) › Weapon › WeaponRateMin**: min 1

### Level 9
*Drones pop an extra Bloon layer.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 21 → duration 21.5

### Level 10
*UCAV: high altitude surveillance drone becomes devastating combat drone for a short time.*

- new **TowerExpireOnParentUpgraded**: parent Tower Upgrade Tier 1
- **Ability (Drone Swarm) › DroneSwarm**: duration 21.5 → duration 22
- new **Ability (UCAV)**: cooldown 90s
- new **Ability (UCAV) › UCAV**: duration 18
- new **Ability (UCAV) › UCAV › Tower (UAV)**: tower UAV
- new **Ability (UCAV) › UCAV › Tower (UCAV)**: tower UCAV

### Level 11
*Etienne gains a third drone to control.*

- **DroneSupport**: count 2 → count 3
- **Ability (Drone Swarm) › DroneSwarm**: duration 22 → duration 22.5
- removed **TowerExpireOnParentUpgraded**

### Level 12
*Drone upgrades! Increased popping power and flight speed.*

- **DroneSupport**: create Drone Upgrade Effect yes
- **Ability (Drone Swarm) › DroneSwarm**: duration 22.5 → duration 23
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: create Drone Upgrade Effect yes

### Level 13
*UCAV ability cooldown reduced.*

- **DroneSupport**: ~~create Drone Upgrade Effect yes~~
- **Ability (Drone Swarm) › DroneSwarm**: duration 23 → duration 23.5
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: ~~create Drone Upgrade Effect yes~~
- **Ability (UCAV)**: cooldown 90s → cooldown 75s

### Level 14
*Drones damage increased greatly.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 23.5 → duration 24

### Level 15
*UCAV damage output and duration greatly increased.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 24 → duration 24.5
- **Ability (UCAV) › UCAV**: duration 18 → duration 20

### Level 16
*Etienne's range, drone popping power, and Drone Swarm cooldown all improved. Monkeys in radius get 20% more range.*

- **Tower**: range 60 → range 80
- **DroneSupport**: create Drone Upgrade Effect yes
- **Ability (Drone Swarm)**: cooldown 55s → cooldown 50s
- **Ability (Drone Swarm) › DroneSwarm**: duration 24.5 → duration 25
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: create Drone Upgrade Effect yes
- new **Range buff (RangeSupport2)**: multiplier 0.1

### Level 17
*UCAV damage output greatly increased again!*

- **DroneSupport**: ~~create Drone Upgrade Effect yes~~
- **Ability (Drone Swarm) › DroneSwarm**: duration 25 → duration 25.5
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: ~~create Drone Upgrade Effect yes~~

### Level 18
*Drone damage increased.*

- **Ability (Drone Swarm) › DroneSwarm**: duration 25.5 → duration 26

### Level 19
*Etienne now controls four drones all the time!*

- **DroneSupport**: count 3 → count 4
- **Ability (Drone Swarm) › DroneSwarm**: duration 26 → duration 26.5

### Level 20
*Perma-UCAV: Surveillance drone becomes permanent UCAV. When activated becomes more powerful for a short time and can pop all Bloon types.*

- **DroneSupport**: create Drone Upgrade Effect yes
- new **DestroyChildTowersOnUpgrade**: tower Id UAV
- **Ability (Drone Swarm) › DroneSwarm**: duration 26.5 → duration 27
- **Ability (Drone Swarm) › DroneSwarm › DroneSupport**: create Drone Upgrade Effect yes
- new **Attack (UAVSpawner) › Weapon › Projectile › CreateTower › Tower (UCAVPerma)**: tower UCAVPerma
- new **Ability (UCAV) › UCAV › Tower (UCAVPerma)**: tower UCAVPerma
- removed **Attack (UAVSpawner) › Weapon › Projectile › CreateTower › Tower (UAV)**
- removed **Ability (UCAV) › UCAV › Tower (UAV)**

> [!abstract]- Full stats at level 20
> - **Tower** range 80
> - **DroneSupport** count 4 · spawn Anim State -1 · spawn Marker Starts X 14.14, 5.176, -5.176, -14.14 · spawn Marker Starts Y 14.14, 19.32, 19.32, 14.14 · spawn Index Rotation 45 · update Target Type yes · create Drone Upgrade Effect yes
>   - **Tower (Drone)** tower Drone
> - **DestroyChildTowersOnUpgrade** tower Id UAV
> - **Attack** camo ✓ · attack Through Walls yes
> - **Ability (Drone Swarm)** cooldown 50s
>   - **DroneSwarm** duration 27 · drone End Radius 14 · drone End Radius Squared 196
>     - **DroneSupport** count 4 · spawn Delay 1 · spawn Anim State 1 · spawn Marker Starts X 14.14, 5.176, -5.176, -14.14 · spawn Marker Starts Y 14.14, 19.32, 19.32, 14.14 · spawn Marker Ends X 35.36, 12.94, -12.94, -35.36 · spawn Marker Ends Y 35.36, 48.3, 48.3, 35.36 · spawn Index Rotation 30 · create Drone Upgrade Effect yes · ignore Targeting Time 2
>       - **Tower (DroneSwarmDrone)** tower DroneSwarmDrone
> - **Attack (UAVSpawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** fire Between Rounds yes · cooldown 1s
>       - **Travel** lasts NaNs
>       - **CreateTower** height 250 · position At Target yes
>         - **Tower (UCAVPerma)** tower UCAVPerma
>     - **SubTowerFilter** base Sub Tower Id UAV, UCAV · base Sub Tower Ids UAV, UCAV · max Number Of Sub Towers 1
>     - **WeaponRateMin** min 1
> - **Ability (UCAV)** cooldown 75s
>   - **UCAV** duration 20
>     - **Tower (UCAVPerma)** tower UCAVPerma
>     - **Tower (UCAV)** tower UCAV
> - **Range buff** multiplier 0.1
> - **Range buff (RangeSupport2)** multiplier 0.1
