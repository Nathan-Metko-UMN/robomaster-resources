# RMUC 2025 Rules Manual V2.1.0 (Chinese, 2 August 2025)

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/rmuc -->
<!-- about: Official Chinese rulebook for RMUC 2025, version 2.1.0, with field layout, robot limits, match mechanics, penalties and appeals. -->

Official rulebook of the RoboMaster 2025 University Championship by the RoboMaster Organizing Committee, in its national-finals version. It covers robots, field, match mechanics, match procedure, penalties and appeals. It applies to 2025 only; check the current manual before designing to any number here.

[Chinese PDF](https://raw.githubusercontent.com/SUT-DTS/DJI-database/main/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/2025/RMUC/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E6%89%8B%E5%86%8CV2.1.0%EF%BC%8820250802%EF%BC%89.pdf) · [Repo](https://github.com/SUT-DTS/DJI-database) · 147 pages · RoboMaster Organizing Committee (DJI) · 2025

## Key points

- Full lineup: 1 hero, 1 engineer, 2 infantry, 1 drone, 1 sentry, a dart system and a radar station. The first round of a match needs at least 4 robots, not counting radar and darts. A round lasts 7 minutes on a 28 m x 15 m field.
- Muzzle speed limits are 25 m/s for 17 mm and 16 m/s for 42 mm. On ground robots, a violation locks the shooter for 15 s or more, depending on the excess. Armor registers 17 mm hits above 12 m/s and 42 mm hits above 10 m/s, measured along the plate normal.
- Barrel heat rises 10 per 17 mm shot and 100 per 42 mm shot. Going over the limit locks the shooter until heat is back to 0. Exceeding it by more than 100 (17 mm) or 200 (42 mm) locks it for the rest of the round.
- Chassis power is checked at 10 Hz with a 60 J buffer; emptying it cuts chassis power for 5 s. A successful ramp jump raises the buffer to 250 J. Hero and infantry limits run from 45 W to 120 W by level and chassis type; the sentry has 100 W.
- Hero, infantry and sentry each start with 23,000 units of chassis energy, used at 1 per joule. At zero, the power limit drops to one third; at 90% or more, the base limit is 125%. Wireless charging into the supercapacitor in the supply zone refills it.
- The base has 5000 HP and the outpost 1500 HP. The base is invincible until its outpost falls, and its armor opens at 2000 HP. A 42 mm hit does 200 raw damage to base or outpost and 100 to robots; a 17 mm hit on a robot does 10.
- Small power rune: available 0:05 and 1:30 into the round, spins at a fixed 1/3 pi rad/s. Large rune: one chance each at 3:00, 4:15 and 5:30 elapsed, with sinusoidal speed. Each lit target must be hit within 2.5 s. The large rune multiplies damage by 1.5 to 5, depending on total ring score.
- Ore exchange has four difficulty levels, paying 75 to 300 coins for silver ore and 225 to 500 for gold before multipliers. Level 4 needs two ores in different poses within 20 s. Automatic exchange adds 50% to income and semi-automatic control adds 100%.
- Hero deployment mode works only in the team's own half: the chassis loses power, but the hero gains 25% defense and its 42 mm shots do 1.5 times damage to the base. The number of boosted base hits is capped at 2 plus one for every 20 s of match time.
- Each round allows 4 darts and 2 launcher gate openings, available from 0:30 and 4:00 elapsed, with a 20 s firing window. Base hits do 625 raw damage on a fixed or random fixed target and 1200 on a randomly moving one. One moving-target hit also opens the base armor.
- The drone starts with 1500 rounds and 30 s of air support, plus 20 s each minute, with at most 45 s per call. Extra time costs 1 coin per second. It must stay on a safety line and at least 1.5 m above the ground.
- V2.1.0 changes only the small rune: its outpost and base defense buff rises from 50% to 75%, and one team activating it no longer blocks the other. The change log on pages 3-8 also covers the larger V2.0.0 update of 20 June 2025.

## Where to look

| Pages | Topic |
|---|---|
| 3-9 | Change log by version |
| 22-25 | Definitions of key terms |
| 26-34 | Lineup, operators and per-robot summary tables |
| 35-54 | Field overview, base, dart station, radar base, supply zone, wireless charging |
| 55-69 | Exchange station, fortress, highlands, resource islands, power rune, outpost |
| 70-74 | Highway, ramp jump, flight zone, ore and projectile specs |
| 75-82 | Damage, muzzle speed, heat, power and offline penalties |
| 82-87 | Healing, revival, coins and projectile allowance |
| 87-93 | Ore exchange poses, payouts and procedure |
| 93-101 | Experience, level tables and control modes |
| 101-108 | Base, outpost and power rune mechanics |
| 108-114 | Buff zones and how buffs combine |
| 114-120 | Hero, drone, dart, radar and chassis energy rules |
| 120-127 | Win conditions, inspection, setup and timeouts |
| 128-141 | Penalty types and rules R1-R62 |
| 142-145 | Abnormal situations and appeals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
