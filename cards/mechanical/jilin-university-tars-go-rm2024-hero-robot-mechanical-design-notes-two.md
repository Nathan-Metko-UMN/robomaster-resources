# Jilin University TARS_Go: RM2024 hero robot mechanical design notes (two-stage friction wheels)

<!-- source: https://bbs.robomaster.com/article/20360 -->
<!-- section: mechanical/hero -->
<!-- about: Design notes for a 2024 hero robot with two-stage friction wheels, including barrel centering, preload, feed, frame and spread test results. -->

Mechanical write-up by Jilin University's TARS_Go team for its 2024 hero robot, dated August 2024. It covers the version that played at the regional, where the team reached the top eight. Check size, weight and power against current rules, since it was built for 2024.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/844203f80d4f40b7bf2699cd847475a5.pdf) · [Forum post](https://bbs.robomaster.com/article/20360) · 21 pages · TARS_Go, Jilin University · 2024

## Key points

- Robot: 32 kg, 695 x 530 x 696 mm, center of gravity at 215 mm, 70-round magazine, about 60 rounds per minute. Drive is four M3508; yaw and pitch each use a GM6020; the friction wheels use four M3508 rotors.
- Reported shooting: top muzzle speed steady at 15.7 m/s, plus or minus 0.1 m/s. Hit rate on a small armor plate was 100% at 5 m, 75% at 10 m and 25% at 20 m.
- They chose two-stage friction wheels over air or spring launch because of staff, money and time. Three-wheel layouts were rejected over a suspected uneven first contact with the projectile, which they say they never verified.
- A 120 degree V-groove in the barrel centers the projectile and keeps vertical position error within 0.87 mm across the projectile sizes they listed. The preload wheel is placed so most projectiles leave it before touching the friction wheels.
- Test history: 98.5 mm was the best friction wheel center distance on the older single-stage robot (14 cm spread at 5 m). The final two-stage version with an aluminum barrel reached a speed range within 0.15 m/s and spread within 8 cm at 8 m.
- Admitted mistake: the N20 gearmotor on the preload wheel was hard to control and unreliable. They advise a 2006 motor for active preload, or a mechanical hard stop.
- Test the preload, projectile detection and feeder logic with the referee system connected. Robot death or a zero projectile allowance caused spat rounds, over-firing or stalled motors two years in a row.
- Friction wheel motors sit on a three-layer fiberglass stack to limit flex. The stack is separate from the plate that fixes the shooter to the gimbal, so it can be swapped for tests. Its lower 8 mm plate has a 1.5 mm milled flat and locates on barrel pins and the 3508 motor boss.
- Side ammo feed: the NUC moved down and the pitch axis moved back to cut inertia, which forced a 3D feed path. It is hard to modify later, so they recommend ordinary bent-tube routing instead.
- Other weak spots: the lob-shot scope servo is supported on one side and loosens, so the scope and video link stop being parallel. The six-claw feeder wheel is heavy and still jams occasionally.
- The robot had no strength or fatigue testing and played only 11 games in five regional matches. The author's main advice is to test more, under varied match-like faults, and to find why a part broke before replacing it.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Launch method choice, specifications, parts list and shooting accuracy |
| 6 | Gimbal structure and side ammo feed |
| 7-9 | Barrel V-groove centering and preload wheel position |
| 10-11 | Friction wheel motor mount, tolerances and preload motor problems |
| 12-13 | Gravity compensation, lob-shot scope, yaw axis and slip ring |
| 14 | Aluminum square tube frame |
| 15-16 | Feeder wheel and adaptive suspension |
| 17-18 | Friction wheel spacing and two-stage shooter tests |
| 19-20 | Season review, team management problems and advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
