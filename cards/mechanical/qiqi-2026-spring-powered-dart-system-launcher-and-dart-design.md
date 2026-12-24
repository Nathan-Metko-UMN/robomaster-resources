# Qiqi 2026 spring-powered dart system: launcher and dart design

<!-- source: https://bbs.robomaster.com/article/1939231 -->
<!-- section: mechanical/dart -->
<!-- about: Design overview of Qiqi's RMUC 2026 spring dart launcher, with specs, spring sizing, slide, buffer, reloader and TPU dart. -->

A 10-page mechanical overview of the extension-spring dart launcher and 3D-printed dart that team Qiqi ran in RMUC 2026, released with the team's open-source dart structure. It explains design choices briefly; it has no control code details or test tables.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/961d4cfec541483ab6a80cd3976772d11786783040706/RM2026-%E5%B1%B1%E4%B8%9C%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E9%BD%90%E5%A5%87%E6%88%98%E9%98%9F-%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1939231) · 10 pages · Qiqi, Shandong University of Technology · 2026

## Key points

- Results: 29 dart hits in the season. 5 fixed base target hits came at the regional; the repechage stage gave 23 fixed base hits and 1 random fixed target hit. On the blue side there, 22 of 26 darts hit (the team states 84%).
- Trend: the team counts 556 base hits by all teams in RMUC 2026 against 370 in 2025, about 50% more, and says spring-type launchers have been displacing friction wheel launchers as the mainstream choice.
- Launcher: 22.5 kg, 950 x 560 x 750 mm, yaw -4.8 to 11.8 deg, pitch 29 to 37 deg. Dart: 140 g, 208 x 70 x 70 mm.
- Pitch is adjustable, by a 3508 motor on a trapezoidal lead screw, although fixed pitch is lighter and more accurate. Reasons: different targets need different launch angles, and too steep an angle can stop the dart from clearing the launch bay.
- Range is tuned by spring tension, not pitch. Changing pitch also changes slide friction and airflow over the dart, so its effect on the landing point is not linear.
- Yaw uses a front-and-rear double yaw layout driven by a 3508. It covers both outpost and base from one position, and a photogate at the far left limits travel to prevent damage from operator error.
- Energy comes from two extension springs (3.5 mm wire, 30 mm mean diameter, 300 mm long) with heavy preload. With a movable trigger, they cover both the 25 m base and the 16 m outpost.
- Spring lesson: for the same energy over the same slide stroke, a softer spring with more preload needs less peak force, loads the frame less and is usually lighter.
- Trigger: a servo horn winds Kevlar cord to release, and a rubber band resets it. A photogate behind it gives trigger position, and stereo camera distance feeds the closed-loop tension setting.
- The slide assembly weighs only 120 g: one MGN12H block, two 5 mm aluminum layers, U-groove bearings for the Kevlar cord and a printed dart seat. Low mass puts more energy into the dart and leaves less to absorb.
- Braking has two parts: the preloaded springs pull the slide back once it passes the reversal point, where the dart separates, and the whole shooter has a coaxial buffer. This avoids a rigid impact and extends slider life.
- Reloading uses a three-blade windmill turned by one DM4310. Printed clips hold the dart by its front winglets; once the slide takes the dart, a spring swings the clip out of the launch path.
- The dart body is a one-piece TPU 95A print with a central air channel that vents out the tail to reduce disturbed flow at the nose. The team reports steady flight, consistent landing points and long life, but gives no spread figures.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Season dart statistics, design goals and match results |
| 4 | Launcher and dart specifications |
| 5-6 | Pitch and yaw axis choices |
| 6-7 | Spring sizing, preload reasoning and trigger |
| 7-8 | Lightweight slide and two-part buffer |
| 8 | Three-blade reloading mechanism |
| 9 | TPU dart body with central air channel |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
