# RMUC 2026 Competition Rules Manual V1.4.1 (RoboMaster Organizing Committee, 17 April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/rmuc -->
<!-- about: Official RMUC 2026 rule book, V1.4.1: robot limits, field, damage and heat rules, tech core assembly, power rune, radar, match procedure and penalties. -->

Official rule book from the RoboMaster Organizing Committee for the 2026 University Championship (RMUC): robot roster, field, match mechanics, procedure, penalties and appeals. V1.4.1 is dated 17 April 2026. Where the official Q&A and the manual differ, the newer one applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/48f214b5e23a48c1a8b3871843a5fa221776412113694/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV1.4.1%EF%BC%8820260417%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 156 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Full roster: 1 hero, 1 engineer, 2 infantry, 1 drone, 1 sentry, 1 dart system, 1 radar station. The first round of a match needs at least 4 robots, not counting radar and dart. A round lasts 7 minutes on a 28 m x 15 m field, and destroying the enemy base wins.
- Muzzle speed limits: 25 m/s for 17 mm; 12 m/s for the 42 mm hero, or 16.5 m/s in deployment mode. That mode needs the ranged-priority hero type and a set zone. It cuts chassis power and video, but gives 25% defense and 150% damage on the base.
- Barrel heat rises 10 per 17 mm shot and 100 per 42 mm shot. Going over the limit locks the shooter and cuts the video until heat reaches 0. Going over by more than 100 (17 mm) or 200 (42 mm) locks the shooter for the rest of the round.
- Chassis power is checked at 10 Hz against a 60 J buffer. If the buffer runs out while still over the limit, the chassis loses power for 5 s. The engineer has a fixed 120 W limit and 250 HP.
- Base has 5000 HP and outpost 1500 HP; the base is invincible while its outpost stands. Base hits: 42 mm does 200, 17 mm does 20 (5 on the upper front plate). Darts do 200 to 1000 depending on target mode, and 750 on the outpost.
- Engineers fit energy units into a tech core at four difficulty levels, unlocked at 0, 1, 2 and 3 minutes. Rewards are steady gold, higher level caps (7, then 10) and team defense of 25% or 50%. Level 4 also adds 2000 base HP and must be done within 45 s on both cores.
- Assembly loads to design for: about 10 N to pull a unit off its magnetic mount and about 10 N to insert it 100 mm. The final rotation needs roughly 0.3 to 0.6 N·m and 5 degree accuracy. An energy unit weighs about 400 g, plus or minus 50 g.
- An automatic sentry gets 400 HP, a heat limit of 260 and 100 W. A semi-automatic one gets 200 HP, 100 heat and 60 W, but operator commands are free instead of 50 gold each. The sentry can also switch between stances, with a 5 s cooldown.
- Radar marks count as accurate under 0.8 m error; sustained marking makes enemies take 15% to 20% more damage. Radar can also decode 2-GFSK radio near 433 MHz that carries enemy positions, HP, ammo, buffs and gold. Appendix 1 gives the packet format.
- Large power rune: speed follows a*sin(wt)+b, with a from 0.780 to 1.045, w from 1.884 to 2.000 and b = 2.090 - a. Each lit target must be hit within 2.5 s. Average ring score sets the buff, up to 300% attack, 50% defense and 5x cooling.
- Grades in the complete-form review change starting gold in regionals: -50 to +50 for project documents and -50 to +150 for the technical plan, on a base of 400.
- Inspection: arriving 60 minutes before the match is advised. Not starting by 55 minutes loses the spare robots, by 50 minutes loses one ground robot, and robots not there by 45 minutes are refused. Each team gets one appeal per event stage, kept if it succeeds.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Change log, V1.0.0 to V1.4.1 |
| 18-21 | Key terms |
| 22-31 | Roster, operators and per-robot limits |
| 32-67 | Field drawings, dimensions, projectiles, operator room |
| 68-75 | Damage, muzzle speed, heat, power and offline penalties |
| 75-81 | Healing, revival, gold and ammo exchange |
| 81-92 | Tech core and energy unit assembly |
| 92-98 | Experience and performance tables |
| 98-104 | Base, outpost and power rune |
| 104-110 | Field buff zones |
| 110-115 | Hero, engineer, drone, sentry and dart mechanics |
| 116-120 | Radar, chassis energy and custom client |
| 120-121 | Match format and win conditions |
| 122-128 | Match-day procedure and timeouts |
| 129-142 | Penalties and rules R1 onward |
| 143 | Abnormal situations and replays |
| 144-146 | Appeals |
| 147-155 | Radar signal appendix, pre-match process, future rule plans |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
