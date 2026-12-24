# NJUST Alliance: NW planetary wheel gearbox for the 3508 motor, 2023 to 2025 versions

<!-- source: https://bbs.robomaster.com/article/803701 -->
<!-- section: mechanical/chassis -->
<!-- about: How NJUST Alliance designed and improved its own 3508 wheel gearboxes from 2023 to 2025, with ratios, gear selection, failures, weight and cost. -->

Design report from August 2025 by the Alliance team of Nanjing University of Science and Technology on its self-made wheel gearboxes for DJI 3508 motors. It covers four generations, what broke, and how gears were chosen. The release is said to include 3D files for 2023 up to 2025 V1.0, not V2.0.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/3b4eb05476ca47848f364e35b0358aed1756064001279/RM2025-%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-NW%E6%9E%84%E5%9E%8B%E5%87%8F%E9%80%9F%E5%99%A8%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/803701) · 20 pages · Alliance, Nanjing University of Science and Technology · 2025

## Key points

- Why build one: the team considers the stock 3508 ratio of about 19 too high under today's power limits, especially for omni wheels. For 2025 it designed 5 ratios for swerve, wheel-legged and omni robots and reports no gearbox damage at the regional.
- Layout: the sun gear drives a large planet, a small planet pressed to it drives the ring gear, and the ring gear turns the wheel while the carrier stays fixed. Ratio = (large planet x ring) / (sun x small planet).
- Gear selection: a script filters tooth counts by meshing rules and size, then gear software generates about 1000 solutions to compare on safety factor and sliding. Strength checks focus on the small planet and ring gear; a narrow face width is accepted to save weight because RoboMaster needs only a short service life.
- 2023 version (13:1): sun 12, large planet 30, small planet 15, ring 78 teeth, modules 0.6 and 0.4. SKD11 planets were wire-cut and pressed together. It used a 6008 crossed roller bearing and a sleeve over the stock motor gear.
- Failed idea: a spiral flexible coupling meant to absorb misalignment. The carbon fiber one showed fiber breakage and the spring steel one broke in ramp jumps, so the team returned to a rigid ring mount. Lapping the gears with paste freed them but added backlash.
- 2024 version: the motor comes off without opening the gearbox, profile-shifted gears run smoothly from assembly, and four 2 mm pins plus glue hold the ring gear. A KA025XP0 bearing replaced the 6008. It needed no upkeep all season but was bulky and cost about 1000 RMB.
- 2025 V1.0: thinner gears, a smaller KA020XP0 bearing and metal parts instead of stacked carbon plates. It weighs 299 g, 37 g less than the commercial xroll gearbox at about the same size, and costs a little over 300 RMB.
- 2025 V2.0: copper bushings replaced the six F683ZZ planet bearings, whose play let gears slip a tooth during assembly. Bushings are also smaller, so the upper carrier fits inside the ring gear. The team reports about 98% efficiency from its tests.
- V2.0 also swaps the gear on the 3508 shaft instead of sleeving it, which opens up more ratios. Two module 1 sets are listed, about 15.8:1 and 18.3:1. The ring tooth count for the second looks cut off in the text; 64 fits the stated ratio.
- On wheel-legged robots, the powder-metal gears in xroll gearboxes could lose teeth during jumps. The team's own gearbox had one broken tooth, blamed on assembly. About 40 units were built over two years.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Why a custom ratio, NW layout, ratio and center distance formulas |
| 5-6 | Assembly condition and planet clearance check |
| 6-9 | Tooth count search, strength check, tooth profile changes |
| 10-12 | 2023 gearbox: parts, tooth counts, flexible coupling failures |
| 12-15 | 2024 gearbox: easier motor removal, pinned ring gear, new bearings |
| 15-16 | 2025 V1.0: smaller, lighter, cheaper |
| 16-18 | 2025 V2.0: copper bushings, new ratios, mounting by the carrier |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
