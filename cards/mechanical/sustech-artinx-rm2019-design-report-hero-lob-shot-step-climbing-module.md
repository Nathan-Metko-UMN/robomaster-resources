# SUSTech Artinx RM2019 Design Report (hero lob shot, step-climbing module, armor detection)

<!-- source: https://bbs.robomaster.com/article/5602 -->
<!-- section: mechanical/hero -->
<!-- about: Artinx (SUSTech) 2019 design report covering hero lob shot math, a step-climbing wheel module with costs, armor detection and sentry sensors. -->

Early design report (V1.0, February 2019) by team Artinx of Southern University of Science and Technology for RoboMaster 2019. Chapters take different robots as examples, and the step-climbing section names both the engineer and the hero. It was written before the hero was built, for 2019 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/05/204050r1rkkg01emzbhj21.attach/%E5%8D%97%E6%96%B9%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6-Artinx%E6%88%98%E9%98%9F%20%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5602) · 38 pages · Artinx, Southern University of Science and Technology (SUSTech) · 2019

## Key points

- Hero lob shot: with drag ignored, 16.5 m/s and a 45 degree barrel give about 27.2 m range and 6.8 m height, against a largest field height difference of 1.513 m. The team plots range against angle for 10 to 16.5 m/s and calls the lob feasible.
- Hero gimbal: with the older direct-motor pitch, the impact area was larger than the 482 mm base top plate. They blame barrel shake from too little motor torque, uneven muzzle speed and poor control of shot count.
- Planned hero fixes: a mortar-style screw drive for pitch, 3510 friction wheel motors with PID in place of 4114 motors that had no speed feedback, and a microswitch in the ammo feed to count and pre-load projectiles.
- Lob aiming plan: the operator lines up the direction by eye, then the program takes the UWB position from the referee system, works out distance and height, and sets the barrel angle. The test plan is 5 groups of 50 shots, but no results exist because the hero was not finished.
- Step-climbing module: four identical units, each with a mecanum wheel, 3510 motor, air cylinder, 4 shafts and 8 linear bearings. About 85% of each unit sits inside the frame when not climbing, which lowers the center of mass.
- The wheel bracket is 2.5 mm 6061-T6 sheet metal with no spring or damper. Static simulation with a quarter of the robot's weight gave 0.66 mm maximum displacement and a stress peak at the right-angle corner, to be fixed with a fillet.
- Cost per part: the sheet metal bracket was quoted at 560 yuan in small numbers against about 431 yuan calculated for 1,000 pieces. The milled block was 265 against about 215 yuan. Waterjet cutting is nearly all of the bracket cost.
- Armor detection: classic image processing that subtracts the opposite color channel, so each light bar shows as a glow ring around a saturated core. A strict match on aspect ratio, angle and parallelism is backed up by a loose match on parallelism only.
- The vision code does not solve full 3D position. It uses normalized image coordinates plus a few aiming offsets for different distances, to save computing time. No frame rate or accuracy figures are given.
- Sentry sensors: two 1080p 30 fps cameras (100 degree for search, 30 degree for aiming), a limit switch that keeps the feed tube loaded, ultrasonic sensors for distance to the rail posts, and a photoelectric switch to correct position at mid-rail.
- Infantry battery: loaded from below at the front of the chassis to balance the mini PC and supercapacitor, and held by a clip plus hook-and-loop strap for quick changes. They assume about 20 minutes of run time and 2 hours of charging.

## Where to look

| Pages | Topic |
|---|---|
| 5 | 2019 rule changes |
| 6-8 | Requirements for each robot |
| 9-13 | Hero hardware list and program diagrams |
| 13-15 | Step-climbing wheel module and drawings |
| 16-17 | Material, machining and cost |
| 17-18 | Static stress simulation |
| 19-23 | Armor detection algorithm |
| 23-24 | Infantry battery placement |
| 25-31 | Hero lob shot calculation and firing positions |
| 32-33 | Lob aiming test plan (no results) |
| 33-35 | Sentry sensor selection |
| 36 | Hero gimbal and shooter changes |
| 37-38 | Wiring boards and protective shells |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
