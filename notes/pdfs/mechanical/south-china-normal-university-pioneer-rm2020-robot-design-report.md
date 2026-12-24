# South China Normal University PIONEER RM2020 robot design report

<!-- source: https://bbs.robomaster.com/article/7170 -->
<!-- section: mechanical/infantry -->
<!-- about: RM2020 design report from South China Normal University covering infantry gimbal design, machining costs, a hero feeder wheel, power rune aiming and cost control. -->

Design report by the PIONEER team of South China Normal University for the 2020 season, its second year competing. It uses the infantry gimbal and shooter as the main example, plus a hero feeder wheel and power rune aiming. It is old: check its targets against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202003/20/131043p6h424tt1ynyaka4.attach/%E5%8D%8E%E5%8D%97%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6PIONEER%E6%88%98%E9%98%9F%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/7170) · 31 pages · PIONEER, South China Normal University · 2020

## Key points

- Infantry targets: gimbal pitch at least 45 deg up and 35 deg down, 360 deg yaw with room for a slip ring, 200-round magazine, 15 rounds/s feed, 25 m/s top muzzle speed, over 95% hits on a small armor plate at 5 m. The table on page 3 asks for 30 m/s and 98% instead. No match results are given.
- Machining cost example: a 6061 aluminum barrel mount fell from 355 to 290 yuan by drilling and cutting the square hole during the face-finishing passes, which avoids extra clamping. The CNC mill rate quoted was 25 yuan/h, or 18 yuan/h for batches.
- Gimbal support arm FEA: a 4 kg gimbal landing at 7 m/s and stopping in 0.2 s gives 35 m/s2, so half the force, 70 N, was applied. Peak stress was 137 MPa against a 275 MPa yield, with 0.53 mm displacement. Low-stress areas were then cut out to save weight, and a second FEA run still passed.
- Design-for-manufacture changes: sharp inner corners got fillets for the cutter, and a one-piece gimbal support became several bolted parts. Motor and bearing seats were merged, and similar parts were shared between infantry and hero.
- Hero feeder wheel: force analysis and tests favored long fingers. Short ones push the projectile into the tube wall at the bend and jam. Finger tips are rounded inside to hold the projectile and flat outside so they do not catch the next one.
- Early 3D-printed feeder wheels still jammed at times and wore out. Fixes were two stacked MR63ZZ bearings at the tube bend, an aluminum feeder wheel, and a thin-wall bearing that lets the ammo inlet rotate.
- Feeder clearance rule: the rear finger pushes the projectile into the friction wheels, while the finger in front must already be outside the firing path or it will obstruct the shot.
- Power rune aiming moved from a separate chassis camera to the gimbal camera. Four points on the fitted circle (0, 90, 180, 270 deg) feed a P3P solver that corrects the rune position, with a 127 mm circle as the maximum allowed error.
- Admitted limits of the P3P method: it uses only three points per solve, so it is sensitive to noise and bad matches. It also did not make rune shooting faster and added computing load.
- Budget was about 100,000 yuan with no more than 10 core members. Batch machining of shared parts cost 72% of the original price, and one supplier made carbon fiber plate cheaper than welded aluminum.
- Mechanisms: a rescue latch modeled on a truck trailer coupling, still being designed, grabs a vertical rod on the infantry or hero. A hinged sentry chassis with spring pins eases rail mounting, and an inverted battery mount allows swaps without unplugging wiring.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Requirements for each robot type |
| 6-7 | Infantry gimbal and shooter targets, barrel mount drawing |
| 8-9 | Material choice, machining steps and costs |
| 10-11 | FEA of the gimbal support arm |
| 12-13 | Design-for-manufacture cases |
| 14-16 | Hardware and control program block diagrams |
| 16-19 | Vision flowcharts: armor plate and power rune detection |
| 20-23 | Hero five-finger feeder wheel: analysis, tests, fixes |
| 23-26 | Power rune position solving with P3P |
| 27 | Rescue latch concept |
| 28-29 | Cost control and supplier management |
| 30-31 | Appearance, sentry quick-release chassis, inverted battery |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
