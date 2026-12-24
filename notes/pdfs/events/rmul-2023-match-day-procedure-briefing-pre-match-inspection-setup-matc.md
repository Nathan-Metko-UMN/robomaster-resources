# RMUL 2023 match-day procedure briefing (pre-match inspection, setup, match, post-match)

<!-- source: https://bbs.robomaster.com/wiki/697214/9296 -->
<!-- section: events/rmul -->
<!-- about: Match-day walkthrough for RMUL 2023: inspection, staffing limits, setup timing, timeouts, sentry and hero requirements, result signing and projectile unloading. -->

Slide deck dated March 2023 from an RMU 2023 course salon, walking teams through a University League (RMUL) match day from the pit area to projectile unloading. It is tied to the 2023 rules, so check times, limits and robot requirements against the current manuals.

[Chinese PowerPoint file](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/RM2023/RMUL2023%E6%B5%81%E7%A8%8B%E5%AE%A3%E5%AF%BCPPT.pptx) · [Forum post](https://bbs.robomaster.com/wiki/697214/9296) · 29 slides · 2023

## Key points

- Timing: report to inspection 60 minutes before the match and be in the waiting area, inspection finished, 10 minutes before. Passing pre-inspection or practice-day inspection does not guarantee passing the official one.
- People: a 3V3 team may bring up to 7 on-field people (6 registered members including the reloader, plus 1 advisor); infantry matches allow 3 (2 plus 1 advisor). A member cannot take an absent advisor's place, and no swaps are allowed after entering the waiting area. No goggles, no entry.
- Inspection prep: update referee system firmware with RMtools beforehand, pad sharp edges with foam or electrical tape, and show two school or team badges facing different directions. The last inspection desk must write the pass status, or the robot counts as not inspected.
- Maximum extended size is judged by how far the mechanism can physically reach. A software limit on extension does not count.
- Referee hardware: ground robots need the supercapacitor management module even without a supercapacitor, and a sentry needs two speed-measuring modules even without a shooter. The sentry light bar must be the highest point, with at least 80% of its lit part visible from above.
- Hero wiring to the power management module: chassis and gimbal on the Chassis port, 42 mm shooter on Ammo-Booster, and a 17 mm shooter, if fitted, on Gimbal.
- If a referee system main module update looks stuck, leave it for 1-2 minutes, then replug and check the version. If it is still old, update through a serial tool connected to the power management module.
- Setup lasts 3 minutes in 3V3 and 2 minutes in infantry matches. Power on at once so referees can connect the robots; field clearing starts with 30 seconds left, and the sentry's remote must be left at the arena entrance.
- Each team has two 2-minute technical timeouts per event. The captain must request one, with length and reason, before the last 15 seconds of setup; only one side can call it per setup period, but both teams may work on their robots.
- In the match, shooters stay unpowered while the projectile allowance is 0, so buy some first (O key for 17 mm, I key for 42 mm, at the supply point). After a revive, the robot must occupy the supply point before its shooter powers up.
- Sentries that leave the start zone early are penalized for a false start. The deck advises triggering motion from the match-start data on the referee serial port and adding loss-of-control protection.
- Afterward, sign the result at the referee desk within 5 minutes; no appeal once confirmed. In the unloading area, heroes must remove all 42 mm projectiles and robots fire off remaining 17 mm ones, or they are held there. In infantry matches, firing off happens on the field before power-off.

## Where to look

| Slides | Topic |
|---|---|
| 3-4 | Overall flow and example venue map |
| 6-7 | Pit area rules |
| 8-11 | Inspection steps and robot checks |
| 12 | Referee system requirements and hero wiring |
| 13-14 | Waiting area: people limits, goggles, repairs |
| 16-17 | Arena entry and projectile loading |
| 18-19 | Setup period and technical timeouts |
| 20-22 | Operator room, client settings, purchase keys |
| 23-24 | 3V3 match: reloading, balancing infantry, sentry |
| 26 | Result signing and appeals |
| 27 | Projectile unloading |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
