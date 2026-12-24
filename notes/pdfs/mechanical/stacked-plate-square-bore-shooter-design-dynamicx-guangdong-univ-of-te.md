# Stacked-Plate Square-Bore Shooter Design, DynamicX (Guangdong Univ. of Technology), RM2021

<!-- source: https://bbs.robomaster.com/article/8562 -->
<!-- section: mechanical/shooter -->
<!-- about: DynamicX's 2021 paper on a cheap stacked-plate, square-bore shooter for 17 mm and 42 mm robots, with projectile centering, plate alignment and 5 m hit tests. -->

A 7-page design paper dated 31 August 2021 by the DynamicX team. It explains a low-cost shooter built from layered plates with a square bore, used on their 2021 infantry, hero and sentry robots. Check projectile and shooter rules for your season before copying it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/224750ftwptgpw7l7xb7i2.attach/%E6%9D%BF%E5%A0%86%E5%8F%A0%E5%8F%91%E5%B0%84%E6%9C%BA%E6%9E%84.pdf) · [Forum post](https://bbs.robomaster.com/article/8562) · 7 pages · DynamicX, Guangdong University of Technology · 2021

## Key points

- Motivation is cost. The official 2020 AI robot shooter has features in several directions and needs costly multi-axis CNC milling. The Shanghai Jiao Tong University 2020 one-piece round-bore part still cost about 200-300 yuan each, even in a group order.
- Core argument: a 17 mm projectile in a 17.8 mm round bore touches the wall at one point, and it also touches a flat wall at one point. A square bore 17.8 mm across should therefore guide the projectile as well as a round one.
- Construction: a top plate and a bottom plate form two walls, and 3D-printed parts with flat vertical faces form the sides. Aluminum standoffs clamp the stack together. The idea came from ammo feed channels already built from flat plates.
- Hero 42 mm single-shot stop: two miniature bearings plus the flat top plate give three contact points, which fixes the projectile position before it meets the friction wheels. Rolling contact also lowers drag on the projectile.
- The hero stop pivots on two miniature flanged bearings, with washers and a printed part removing axial play. No shoulder bolt of the right size was available, so an ordinary bolt is the shaft; the team measured negligible play.
- Failed attempt on the 17 mm stop: a single U-groove bearing centered the projectile poorly, hardly turned and was very hard to assemble. Its thin printed holder was hard to print and broke easily in heavy testing.
- The 17 mm fix was to drop the bearing and print the U-shaped groove directly into the stop. Groove size can then be tuned freely, and the team reports good results in testing.
- The main weakness is the high part count. Normal 3.2-3.4 mm clearance holes for M3 screws would ruin accuracy, so dowel pins and tight-fit shoulder bolts, tapped in with a hammer, locate the plates while standoffs hold them.
- Most parts are 2D-cut plate. Only stepped parts, such as the hero's aluminum top and bottom plates, need milling, and one common 3-axis router can do all of it.
- Test results at 5 m: the hero hit a large armor plate with 20 of 20 shots, and the infantry hit a small armor plate with all 100 shots, ignoring rebound interference. No spread size or muzzle speed is given.
- The team says accuracy is close to a one-piece round-bore shooter and that it ran reliably at the 2021 RMUL Guangdong event and the RMUC southern regional. They recommend it for teams with a small budget and their own machines.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Review of the official and Shanghai Jiao Tong University one-piece shooters, with costs |
| 2-3 | Square feed channel idea and contact-point argument |
| 4-5 | Hero shooter layout and 42 mm single-shot stop |
| 5 | 17 mm single-shot stop, including the failed U-groove bearing |
| 5-6 | Locating plates with dowel pins and shoulder bolts |
| 6 | Machining process, 5 m hit tests and summary |
| 7 | References to the two compared designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
