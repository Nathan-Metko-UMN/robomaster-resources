# RMUC 2026 Competition Rules Manual V2.1.0 (RoboMaster Organizing Committee, July 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/rmuc -->
<!-- about: Official RMUC 2026 rulebook, V2.1.0 of July 2026: robot limits, field dimensions, damage, heat and power rules, tech core, power rune, radar signals, match procedure and penalties. -->

Official 159-page rulebook for the 2026 RoboMaster University Championship, issued by the organizing committee at DJI. V2.1.0 is dated 2026-07-16; V1.0.0 came out 2025-10-21. It covers robots, field, match mechanics, match procedure, penalties and appeals. Build limits are in a separate robot specification manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/67d5112fe6e44707b86937dc0951b9621784184185704/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV2.1.0%EF%BC%8820260716%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 159 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Lineup: 1 hero, 1 engineer, 2 infantry, 1 drone, 1 sentry, 1 dart system, 1 radar station. The first round of a match needs at least 4 robots, not counting radar and dart. Rounds last 7 minutes on a 28 m x 15 m field, and destroying the enemy base wins.
- Muzzle speed limits: 25 m/s for 17 mm; 12 m/s for the 42 mm hero, or 16.5 m/s in deployment mode. That mode needs the ranged hero type and an allowed zone. It cuts chassis power and video but gives 25% defense and a 150% attack buff on the base.
- Base damage per hit: 42 mm does 200 and 17 mm does 20 (5 on the base's upper front plate). Darts do 200, 300, 625 or 1000 on the base depending on target mode, and 750 on the outpost. The base has 5000 HP plus a 150 HP shield; the outpost has 1500 HP.
- Each shot adds 10 barrel heat (17 mm) or 100 (42 mm). Going over the limit locks the shooter and blanks the operator's video until heat is 0. Going over by more than 100 (17 mm) or 200 (42 mm) locks the shooter for the rest of the round.
- Chassis power is checked at 10 Hz against a 60 J buffer. If the buffer runs out while the robot is still over its limit, the chassis loses power for 5 s. Hero, infantry and sentry also start with 20000 units of chassis energy (cap 40000) and enter an energy-saving state at 0.
- Engineers fit energy units into a tech core at four difficulty levels. Level 2 adds a 100 mm slide, and level 3 adds rotations with 5 degree accuracy. Level 4 means assembling on both cores within 45 s; it gives 50% team defense and 2000 base HP.
- An automatic sentry has 400 HP, 260 heat limit, 30/s cooling and 100 W. A semi-automatic one has 200 HP, 100 heat limit, 10/s cooling and 60 W. Sentries switch between attack, defense and move postures, each with a boosted form usable for 15 s in total.
- Radar marks count as accurate under 0.8 m error and half accurate under 1.6 m. Steady marking makes enemy ground robots take 15-20% more damage. Radar can also decode 2-GFSK signals near 433 MHz carrying enemy positions, HP, ammo and buffs; Appendix 1 gives the frame layout.
- Small power rune (first 3 minutes): 25% team defense for 45 s. Large rune (after that): average ring score sets the buff, up to 300% attack, 50% defense and 5x cooling, and the number of lit arms sets a duration of 30-60 s. Each large activation shrinks the area that counts.
- V2.0.0 (2026-06-26) changed hero HP, the large rune, hero deployment, radar counters to drones and the fortress, and added boosted sentry postures. V2.0.1 changed hero heat limits, and V2.1.0 the tech core timing threshold. Do not rely on notes based on V1.x for these.
- Teams may build a custom client: their own display and computer, wired to the match server by RJ45. It receives robot video and match data and can send commands such as buying ammo or calling air support, so a team can play without the official client.
- Inspection is advised 60 minutes before a match. Not starting by 55 minutes costs the spare robots, and by 50 minutes one ground robot. Results must be signed or appealed within 5 minutes of the match; each stage allows one appeal, kept if it succeeds.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | Change log, V1.0.0 to V2.1.0 |
| 19-22 | Key terms and definitions |
| 23-32 | Lineup, operators and limits per robot type |
| 33-67 | Field layout, dimensions, projectiles and operator room |
| 68-75 | Damage, muzzle speed, barrel heat, chassis power and offline penalties |
| 75-80 | Healing, revival, coins and ammo allowance |
| 80-91 | Tech core and energy unit assembly |
| 91-98 | Experience, levels and robot stats tables |
| 98-106 | Base, outpost and power rune |
| 106-112 | Buff zones |
| 112-123 | Special rules for hero, engineer, drone, sentry, dart and radar; chassis energy |
| 123-124 | Custom client and win conditions |
| 125-132 | Match procedure, inspection and timeouts |
| 133-146 | Penalties and rules R1-R68 |
| 147-150 | Abnormal situations and appeals |
| 151-158 | Radar signal details, pre-match process and future rule plans |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
