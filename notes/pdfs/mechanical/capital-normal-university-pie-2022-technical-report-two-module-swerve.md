# Capital Normal University PIE 2022 technical report: two-module swerve infantry, sliding barrels

<!-- source: https://bbs.robomaster.com/article/9063 -->
<!-- section: mechanical/infantry -->
<!-- about: PIE's 2022 infantry report: two-module swerve with self-adapting suspension, sliding two-barrel shooter, 8-cell supercapacitor board, vision methods and a candid fault log. -->

Full technical report by team PIE (Capital Normal University) on its RMUC 2022 infantry: diagonal two-module swerve chassis, self-adapting suspension and two barrels that swap on a slide. Covers mechanics, supercapacitor board, firmware, vision and a fault log. Later seasons changed the rules, so check limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202208/31/161305d0ee7kyyy4k4z220.attach/%E9%A6%96%E9%83%BD%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6%20PIE%E6%88%98%E9%98%9F%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9063) · 79 pages · PIE, Capital Normal University · 2022

## Key points

- Built for hit-and-run play: ramp jump in, fire for a long time, leave fast. The spec table gives 18 kg with referee system, 598.5 x 598.5 x 469.4 mm, center of mass at 135.8 mm, pitch 20° down and 50° up. The summary section says 13 kg, so the weight figures conflict.
- Why two driven wheels: chassis power stays under about 300 W, and the team reads the 3508 motor curve as roughly 25% efficient at 75 W but 50% at 150 W. Fewer, harder-loaded motors waste less. The cost is more grip and torque needed per wheel.
- Tire choice: smooth molded rubber gripped the official floor mat better than sandblasted polyurethane in their tests, but it collects dust and needs frequent cleaning.
- Suspension: a rhombus eight-bar linkage on linear slides moves neighboring corners in opposite directions so all wheels stay on the ground. It is centrally symmetric, low, and avoids costly precision-machined shocks. The team filed a patent application.
- Steering uses a 3508 motor with a 1:6 timing belt stage instead of a direct-drive 6020, which they judged inefficient. A bent 6063 aluminum sheet part, under 20 (currency not stated) each, stiffens the module against braking loads.
- One shooter serves two barrels, each with its own speed-measuring module, to spread barrel heat. An MG996R servo shifts them on slides with a rack; microswitches with 0.3 mm travel set the end positions. Drawbacks: higher yaw inertia and a shifting center of mass that makes tuning hard.
- Supercapacitor board: eight 2.7 V 60 F cells in series (21.6 V, 7.5 F, 1556 J), BQ24640 charger, LM74700 ideal diodes, 25 V boost, up to 320 W output, about 3 W power error. Peak board temperature is listed as 140 °C. It returns to charging below 8 V.
- Capacitor lessons: 9 cells never fully charged, so they went to 8. Back-to-back MOSFET switches caused brief stutters at changeover; PMOS high-side switches with reverse-current blocking fixed it. Pull-down resistors stop the boost stage running when the main controller loses power.
- Vision: classic OpenCV armor plate detection, a Kalman filter with the "current" statistical model for maneuvering targets, drag-based drop compensation, and an FFT to spot spinning robots. Power rune detection ran near 100 fps at 800x640, with under 1% lost frames at about 7 m without red light.
- Vision fixes: a four-point neural network was added because jittery corners spoiled distance estimates (other sections describe only classic detection). Calibrating from a computer screen beat an uneven, reflective printed sheet. A rotation-rate check stopped side-to-side motion being read as spinning.
- Control fixes: loose output limits on the steering PID pushed the chassis far over the power limit; tighter limits kept nearly the same response. Photogates home the steering at power-up. Large steering turns were only partly solved.
- Faults and limits: on the early omni wheel version, ramp jumps bent the main screws (shoulder bolts fixed it) and ruined thrust bearings (needle type barely helped). Flips led to added guide wheels. It is hard to tow for rescue. Next version: gears instead of belts, 120 mm wheels instead of 150 mm, about 11 kg.

## Where to look

| Pages | Topic |
|---|---|
| 5-12 | Review of four other teams' infantry robots |
| 13-18 | Role definition and core specs |
| 19-22 | Why two-module swerve, top feed and one shooter with two barrels |
| 23-28 | Design requirements, suspension linkage, ramp jump wheels, guards |
| 29-30 | Steering drive and wheel module stiffening |
| 31-36 | Gimbal and sliding two-barrel mechanism |
| 36-38 | Wheel module and yaw coupling stress simulation |
| 39 | Mechanical summary and next-version plans |
| 40-45 | Wiring layout and supercapacitor board |
| 46-51 | Firmware layers, control loops, tuning tool |
| 52-55 | Software and robot test procedures |
| 56-62 | Vision overview, Kalman models, FFT, drop compensation |
| 63-66 | Vision performance, armor plate and power rune detection |
| 67-72 | Version history: mechanical, control, vision, circuit boards |
| 73-76 | Fault log with causes and fixes |
| 78 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
