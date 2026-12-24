# Dart System Design and Tuning Technical Report, DUT Ling BUG Team, RM2025

<!-- source: https://bbs.robomaster.com/article/803765 -->
<!-- section: mechanical/dart -->
<!-- about: Design and tuning report for a spring-powered dart launcher, unguided and guided darts, and match calibration, from Dalian University of Technology, 2025. -->

Technical report (August 2025) by the Ling BUG team of Dalian University of Technology on its RMUC 2025 spring-powered dart launcher, unguided and guided darts, and the match calibration routine. It improves on the 2022 NUAA open-source launcher.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8fa50c9dca82436ab97b1aecf776f7771757140375392/%E5%87%8CBUG%E6%88%98%E9%98%9F%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803765) · 33 pages · Ling BUG, Dalian University of Technology · 2025

## Key points

- Launch springs: 4 extension springs, 3.5 mm wire, 30 mm mean diameter, 55 active coils, about 1000 N/m each by calculation. All springs, buffer ones included, are preloaded so they always work in their linear range. Usable stretch is about 80-200 mm.
- Mass balance cuts vibration. The sled moves 4 times as fast as the pulley block, so dart plus sled should weigh about 1/4 of springs plus pulleys. Theirs: dart 138 g, sled 188 g, springs 270 g each, pulley sets 85 g each.
- They replaced the two MGN9 rails, which were hard to align and wore out, with one MGN15 rail and an MGN15C block. Life reached about 1500 launches. They advise MGN12 or larger for a single rail and testing blocks under heavy load, not by hand feel.
- Nose-down at launch comes from the sled tilting as it goes from acceleration to braking. Their fix is a stiff, strongly preloaded buffer (2 springs, 2.5 mm wire, 20 mm diameter, 100 mm long) so the dart separates at first contact. A preset dart angle also helps.
- The unguided dart is a one-piece TPU 95A print with built-in winglets, 138 g +/- 1 g. It showed no visible accuracy loss after 50+ launches on average; the older spliced body shifted by more than 10 cm after about 30.
- The loader uses sloped gravity rails and a scissor lift driven by two servos (100 degrees of travel for about 230 mm). It had no failures in about 600 launches. At 5 s per dart, four darts take about 16 s with the springs pre-charged.
- An OpenMV camera aims at the green guide light at about 60 fps. A second camera, tilted up 5 degrees, tracks the dart in flight and corrects yaw for the next shot. This only helps if darts are consistent, so the gimbal operator can switch it off.
- Real fields differ from drawings: launcher-to-base distance measured 25.00 to 25.12 m, and station roll up to 0.5 degrees. Every 0.05 degrees of roll moves impact 2-3 cm sideways. They fit a level and shim the launcher feet.
- First-round method: aim the four darts from near to far, 5-7 cm apart, to bracket the target. After the first hit, read from the referee system, lock the aim offset but keep each dart's own correction. Low shots are easier to judge than high ones.
- Dart sorting: make at least 10 and group them by impact point with launcher settings fixed. They sorted 20 darts into two groups of 7-8, about 8 cm apart sideways, possibly because two different printers made the bodies.
- Guided darts: a powered one, cut by about 30 grams to 220 grams, and an unpowered one with flexible TPU control surfaces that can pull about 1 G in a turn. On the unpowered dart, controller gain rises as speed drops, and angle of attack comes from accelerometer and vane data.
- Their wind tunnel uses four DJI Snail 2305 motors at about 1600 W to give 15 m/s in a 30 x 30 cm duct, for only 8-10 s per run. Its mount couples yaw and roll, so mainly the pitch data is usable. Simulink served only as a rough guide.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | History of dart systems and the 2025 rule changes |
| 4-7 | Spring choice, preload, energy and mass balance |
| 7-9 | Rail choice, buffer and sled design |
| 9-10 | Nose-down problem at launch and fixes |
| 10-13 | Unguided dart design and consistency |
| 13-16 | Automatic loader and recoil mechanism |
| 16-18 | Aiming cameras and impact correction |
| 18-20 | Field measurement and leveling |
| 20-21 | Dart sorting and calibration before a match |
| 21-22 | First-round aiming and parameter lock |
| 22-25 | Guided darts and angle-of-attack estimation |
| 25-27 | Wind tunnel, simulation and flight results |
| 28-33 | Appendix: dart test log, 28 May to 2 June 2025 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
