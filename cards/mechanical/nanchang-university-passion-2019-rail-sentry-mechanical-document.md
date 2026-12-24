# Nanchang University Passion: 2019 rail sentry mechanical document

<!-- source: https://bbs.robomaster.com/article/6376 -->
<!-- section: mechanical/sentry -->
<!-- about: Design notes for a 2019 rail-mounted sentry with a 360-degree gimbal, covering ammo path, feeder jams, quick release and known faults. -->

Mechanical write-up of the Passion team's RoboMaster 2019 sentry, covering chassis, 360-degree gimbal, ammo feed and stress checks. It is old: this sentry hangs from a rail, unlike the ground-driving sentries of later seasons, so the feed and gimbal lessons carry over best.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/21/155852lh38yfn8dwdxx4lb.attach/%E5%8D%97%E6%98%8C%E5%A4%A7%E5%AD%A6Passion%E6%88%98%E9%98%9F%E5%93%A8%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/6376) · 16 pages · Passion, Nanchang University · 2019

## Key points

- Overall: 350 x 380 x 480 mm and 12.2 kg with the referee system. It patrols at 0.5 m/s and speeds up to 0.8 m/s after losing too much health. Mounting on the rail takes 8-12 s, removal 6-10 s. Destroying a spinning infantry takes 20-40 projectiles in fast single shots or 30-50 in slow bursts.
- Chassis: four wheels, with two 3508 motors above the rail driving from the same side. Each of the two wheel sets sits on its own pivot, so the robot follows curves passively. The cost is a taller robot.
- Quick release: a sliding hook design was pushed open by side load, which made the chassis wobble and the latch hard to open. An adjustable toggle latch removed nearly all play, but overtightening it makes the chassis drag.
- Unsolved chassis problem: side ball casters press hard on the rail and got stuck at a misaligned rail joint at the regional. Machining error in the bottom casters' mounting plate let them tilt and scrape the rail, but removing them made the chassis sway when the gimbal pitched.
- Gimbal: a slewing bearing plus a hollow 12-circuit slip ring (20 mm bore, 42 mm outer diameter) carries power, CAN and serial for full 360-degree yaw. Pitch range is listed as 0 to 30 degrees.
- Ammo path: seven bends between feeder wheel and friction wheels. Tests favored an 18 mm bore with a 15 mm bend radius and a row of tiny bearings. Straight runs are carbon tube, 18 mm inside and 20 mm outside.
- Printed bends cracked when clamped on the tube with a 19.8 mm groove. A 20.2 mm groove, added fixing features and a better print orientation solved it. A bend touching a hot 6020 motor later deformed and caused jams.
- Remaining feed faults: the closed path traps debris, tube joints are rough, and the 2006 feeder motor has little force left after seven bends. The limit switch that pre-positions a projectile can shift and cause jams. The team wants a shorter path.
- Feeder: a spiral feeder with a hand-ground 85A polyurethane tab that separates two projectiles. Jams fell from 1 in 300 to 1 in 500 after long tuning. The tab is slow to shape and had worn by the end of the competition.
- Yaw timing belt: the gimbal binds at one spot in every turn, and neither careful reassembly nor remade pulleys fixed it. The team also admits that this area is hard to take apart.
- Stress checks in SolidWorks: the Q235 steel motor coupling peaks at 2.33 MPa and the 6061 aluminum chassis support at 8.189 MPa, both far below yield.
- Cost: about 5,000 yuan for the whole robot, including a Jetson Nano at about 1,000 yuan. Parts were redesigned to be simpler after the first drawings proved expensive to machine.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Scope and sharing terms |
| 4-5 | Module layout and specification table |
| 6-7 | Chassis, quick release, curve following, open problems |
| 8-9 | 360-degree gimbal, slip ring, ammo path |
| 10 | Timing belt and jam problems |
| 11-12 | Feeder wheel and how to grind the separator tab |
| 13-15 | Stress analysis of coupling and chassis support |
| 16 | Cost, history and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
