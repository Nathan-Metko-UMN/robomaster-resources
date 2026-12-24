# RMUC 2026 Competition Rules Manual V1.1.0 (December 25, 2025), official RMOC

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/rmuc -->
<!-- about: Official RMUC 2026 rules manual V1.1.0: robot limits, field, damage, economy, energy unit assembly, power rune, dart and radar mechanics, penalties and appeals. -->

Official rules manual for the 2026 University Championship, written by the RoboMaster Organizing Committee. It covers robots, field, match mechanics, procedure, penalties and appeals. V1.1.0 says another version would follow with radar countermeasure and signal-decoding details, so check for a newer one.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bdf1bc7d3c2c4aaea86846fa05603dec1766654221432/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV1.1.0%EF%BC%8820251225%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 149 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Roster: 1 hero, 1 engineer, 2 infantry, 1 drone, 1 sentry, 1 dart system, 1 radar station. The first round of a match needs at least 4 robots, not counting radar and dart. A round lasts 7 minutes; when time runs out or a base falls, the higher remaining base health wins.
- Muzzle speed limits: 25 m/s for 17 mm, 12 m/s for the hero's 42 mm, raised to 16.5 m/s in deployment mode. That mode needs the long-range hero type and a position in the team's own deploy zone; it cuts chassis power and video but gives 25% defense and 150% attack on the base.
- Barrel heat: each 17 mm shot adds 10, each 42 mm shot adds 100. Going over the limit locks the shooter and cuts the operator's video until heat returns to 0. For 17 mm, exceeding the limit by more than 100 locks the shooter for the rest of the round.
- Chassis power is checked at 10 Hz with a 60 J buffer; emptying it while over the limit cuts chassis power for 5 s. Hero, infantry and sentry also start with 20,000 units of chassis energy (1 per J). At 0 the base limit drops to 35 W; at 25,000 or more it rises to 125%, capped at 200 W.
- Base health is 5000 and outpost health 1500; the base is invincible while its outpost stands. Base armor opens at 2000 health. Every 1000 base health lost earns one outpost rebuild (750 health), but not after minute 5.
- Engineer task: fit energy units (about 400 g, held by magnets needing about 10 N extra pull) onto a tech core at four difficulty levels. Level 3 adds a 90 degree lift and rotation to a set angle within 5 degrees. Level 4 needs both teams' cores done, the second within 3 s of the first.
- An automatic sentry gets 400 health, 260 heat limit, 30/s cooling and 100 W. A semi-automatic one gets 200, 100, 10/s and 60 W. Sentries also switch between attack, defense and move postures with a 5 s cooldown; each weakens after 3 minutes of total use.
- Large power rune: chances come at 3:00, 4:15 and 5:30 into the round, with 20 s to activate. While active its speed follows a sine curve, a*sin(wt)+b, with a from 0.780 to 1.045, w from 1.884 to 2.000 and b = 2.090 - a. Average ring score sets the buff, up to 300% attack.
- Darts: 4 per round and two gate openings, available from 0:30 and 4:00, each with a 30 s launch window. A hit does 750 to the outpost, or 200, 300, 625 or 1000 to the base depending on the target mode chosen. The guide light is green, 520 nm.
- Radar station: a position error under 0.8 m counts as accurate, 0.8 to 1.6 m as partly accurate. Steady accurate marking makes enemy robots take extra damage. Radar can also decode enemy data broadcast near 433 MHz and recover a 6-character key from the jamming signal.
- Complete-form review grades change starting gold in every regional round: the technical plan is worth +150 (S) to -50 (D) and the project documents +50 to -50, on top of the normal 400.
- Inspection timing: arrive 60 minutes before the match. Not starting by 55 minutes loses the spare robots, by 50 minutes loses one ground robot, and robots absent at 45 minutes are refused. Each team has one appeal per event stage, raised within 5 minutes of the match ending.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Change log for V1.1.0 |
| 18-21 | Definitions of key terms |
| 22-31 | Robot and operator roster, limits per robot type |
| 32-66 | Field: base, highlands, power rune, outpost, highway, projectiles, operator room |
| 67-75 | Damage, muzzle speed, barrel heat, chassis power, module offline penalties |
| 75-81 | Healing, revival, gold and ammo exchange |
| 81-91 | Tech core and energy unit assembly |
| 91-98 | Experience, levels and performance tables |
| 98-104 | Base, outpost and power rune mechanics |
| 105-110 | Field buff points |
| 110-118 | Special rules: hero, engineer, drone, sentry, dart, radar, chassis energy |
| 118-119 | Custom client, match format and win conditions |
| 120-126 | Match procedure, inspection and timeouts |
| 127-140 | Penalties, rules R1 onward and forbidden zones |
| 141-144 | Abnormal situations and appeals |
| 145-148 | Pre-match process and future rule directions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
