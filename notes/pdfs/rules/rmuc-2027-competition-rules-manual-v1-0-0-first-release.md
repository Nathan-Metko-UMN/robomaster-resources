# RMUC 2027 Competition Rules Manual V1.0.0 (first release)

<!-- source: https://bbs.robomaster.com/wiki/20204847/1969149 -->
<!-- section: rules/rmuc -->
<!-- about: Official RMUC 2027 rulebook V1.0.0: merged hero/engineer robot, automatic drones, adaptive armor, field, damage, economy and penalties. -->

The official 144-page rulebook for the RMUC 2027 University Championship, V1.0.0, first released 15 October 2026. It covers robots, field, match mechanics, match flow, penalties and appeals. Later versions may change values, and a few are still marked as pending.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/451e5737ba5d4463909a3013456a4e551792055647969/RoboMaster%202027%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV1.0.0%EF%BC%8820261015%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/1969149) · 144 pages · RoboMaster Organizing Committee (DJI) · 2027

## Key points

- Hero and engineer are merged into one 'heavy robot' (our name for it). Drones become an aerial system: a hangar plus up to 4 fully automatic drones. Gimbal operator and pilot roles are gone; a commander and a safety officer are added.
- Lineup: 1 heavy robot, 2 infantry, 1 sentry, aerial system, dart system and radar station. At least 3 ground robots must play the first round of a match. The custom controller and custom client are now one 'custom terminal'.
- The heavy robot starts without a working 42 mm shooter. The right to mount the modular shooter at the workbench comes from a level 3 assembly, or from a timer: 300 s, cut by the largest base HP deficit / 50 and the largest control deficit x 2/3.
- Assembly at the tech core has 4 levels, opening 1, 2 and 3 minutes into the match (levels 1-2, then 3, then 4). Level 3 gives a 25% defense buff for the rest of the round. Level 4 gives 50%, but needs both sides' cores done within 45 s.
- New adaptive armor: after 10 hits, a team's radar can choose a reinforced circle on all its own armor plates. Hits inside do x0.5 damage and hits outside x1.5. Better hit rate and tighter spread than the opponent make the circle larger.
- Base has 10,000 HP and the outpost 1,000. A 42 mm hit does 200, 17 mm does 20, and a drone impact on base or outpost armor 200. Darts do 200 to 1,250 on the base and 1,000 on the outpost. Drone impact detection limits are still undecided.
- Muzzle speed limits are 25 m/s for 17 mm and 16.5 m/s for 42 mm. Going over by less than 5 m/s (17 mm), or up to 18 m/s (42 mm), locks the shooter for 15 s. Going 10 m/s over, or above 18 m/s, locks it for the rest of the round.
- Chassis power has a 60 J buffer checked at 10 Hz; running it empty while over the limit cuts chassis power for 5 s. Level 1 infantry gets 60 W (power type) or 45 W (HP type), and both reach 100 W at level 10.
- An automatic sentry has 400 HP, 100 W and a barrel heat limit of 260. A semi-automatic one has only 200 HP, 60 W and 100. Its poses trade heat, defense and speed, with a boosted version of each limited to 15 s per round.
- If neither base falls in 7 minutes, the higher control score wins, then total attack damage. Holding both forward positions earns 1 point/s and both base positions 3 points/s. As a base loses HP, that team's healing, revival and video link get worse.

## Where to look

| Pages | Topic |
|---|---|
| 14 | List of main changes from RMUC 2026 |
| 21-29 | Robot lineup, operators, key limits per robot, custom terminal |
| 30-60 | Field layout and dimensions: base, resource station, highlands, power rune, tunnels |
| 62-64 | Projectile specifications and operator room equipment |
| 65-72 | Damage values, muzzle speed, barrel heat, chassis power and offline penalties |
| 73-74 | Adaptive armor mechanism and formulas |
| 74-78 | Healing, revival, coins and ammo exchange |
| 78-90 | Tech core assembly: poses, difficulty levels, rewards, steps |
| 90-95 | Infantry experience, levels, HP, power and heat tables |
| 95-102 | Base and outpost, control score, power rune |
| 103-108 | Buff points and how buffs combine |
| 109-115 | Special rules for heavy robot, sentry, darts and radar |
| 115-116 | Match format and win conditions |
| 117-123 | Match flow, pre-match inspection, setup period, technical timeouts |
| 124-136 | Penalty system, numbered rules and forbidden zones |
| 137-142 | Abnormal situations, appeals, pre-inspection and practice sessions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
