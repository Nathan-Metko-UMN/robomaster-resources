# RMUC 2026 Competition Rules Manual V1.2.0 (30 December 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/rmuc -->
<!-- about: Official RMUC 2026 rulebook V1.2.0: robot limits, field dimensions, damage, heat, power, economy, buffs, match procedure and penalties. -->

The official rulebook for the RoboMaster 2026 University Championship, written by DJI's RoboMaster Organizing Committee. It covers robots, field, match mechanics, match procedure, penalties and appeals. Rule files change during a season, so check for a later version or Q&A before relying on a number.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/96d4042cd8cc4a5aad10c31c9b028e5b1767087205729/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV1.2.0%EF%BC%8820251230%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 152 pages · 2026

## Key points

- Full lineup: 1 hero, 1 engineer, 2 infantry, 1 drone, 1 sentry, 1 dart system and 1 radar station. The first round of each match needs at least 4 robots, not counting radar and dart. Rounds last 7 minutes on a 28 m x 15 m field.
- Muzzle speed limits are 25 m/s for 17 mm and 12 m/s for 42 mm. A ranged-type hero in deployment mode may fire at 16.5 m/s with 150% attack on the base and 25% defense, but loses chassis power and its video feed.
- Raw damage per hit on a robot is 200 for 42 mm and 20 for 17 mm. The base has 5000 HP and the outpost 1500. Dart hits do 750 to the outpost and 200, 300, 625 or 1000 to the base, depending on the target mode chosen.
- Barrel heat rises 10 per 17 mm shot and 100 per 42 mm shot. Going over the limit locks the shooter and cuts the operator's video until heat returns to 0. A larger overshoot locks the shooter for the rest of the round.
- Chassis power is checked at 10 Hz against a 60 J buffer; emptying it cuts chassis power for 5 s. Hero, infantry and sentry also start with 20,000 chassis energy (1 per joule used). At zero, the chassis power limit falls to 35 W before buffs.
- The engineer fits energy units (about 400 g) onto the tech core at four difficulty levels. Level 2 adds a 100 mm shift. Level 3 also needs a 90 degree tilt and a turn to a set angle in 5 degree steps. Level 4 needs both teams' cores done, the second within 3 s of the first.
- Level 4 assembly pays 50% defense for ground robots, outpost and base until the round ends, 2000 base HP and 50 extra coins every 10 s. Level 3 raises the robot level cap to 10 and adds 25 coins every 10 s.
- Large power rune: speed is a*sin(wt)+b rad/s, with a from 0.780 to 1.045, w from 1.884 to 2.000 and b = 2.090 - a. The small rune turns at a constant pi/3 rad/s. Average ring score sets the buff, up to 300% attack and 5x cooling.
- An automatic sentry has 400 HP, a heat limit of 260, cooling of 30/s and 100 W. A semi-automatic one drops to 200 HP, 100, 10/s and 60 W. Attack, defense and move stances trade cooling, power and armor, and each weakens after 3 minutes of total use.
- Radar marks count as accurate under 0.8 m error and half accurate under 1.6 m. Radar can also aim a laser at the enemy drone and decode radio signals near 433 MHz (4-RRC-FSK) that carry enemy positions, HP, ammo and coins.
- Complete-form review grades change starting coins in every regional round: the technical plan is worth +150 to -50 and the project document +50 to -50, on top of the standard 400 coins.
- Inspection is best started 60 minutes before a match. Not starting by 55 minutes loses the spare robots, by 50 minutes loses one ground robot, and robots not there by 45 minutes are refused.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Change log for V1.1.0 and V1.2.0 |
| 18-21 | Definitions of key terms |
| 22-31 | Lineup, operators and limits for each robot |
| 32-66 | Field layout, dimensions, projectiles and operator room |
| 67-75 | Damage, muzzle speed, heat, power and module-offline penalties |
| 75-81 | Healing, revival, coins and ammo allowance |
| 81-91 | Tech core and energy unit assembly |
| 91-98 | Experience, levels and performance tables |
| 98-110 | Base, outpost, power rune and buff zones |
| 110-113 | Hero deployment, drone air support and sentry stances |
| 113-120 | Dart, radar and chassis energy |
| 120-121 | Custom client, match format and win conditions |
| 122-128 | Match day procedure and technical pauses |
| 129-142 | Penalties and numbered rules |
| 143-146 | Abnormal situations and appeals |
| 147-151 | Pre-inspection, practice sessions and future rule plans |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
