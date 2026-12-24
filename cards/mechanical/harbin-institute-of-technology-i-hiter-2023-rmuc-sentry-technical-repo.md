# Harbin Institute of Technology I Hiter: 2023 RMUC Sentry Technical Report

<!-- source: https://bbs.robomaster.com/article/9461 -->
<!-- section: mechanical/sentry -->
<!-- about: Full design report for a 2023 autonomous swerve sentry: center ammo feed, Watt linkage suspension, homemade slip ring, LiDAR localization, path planning and decision logic. -->

84-page technical report by Harbin Institute of Technology's I Hiter team on its autonomous swerve sentry for RMUC 2023. Covers mechanics, circuits, software, localization, planning and decision making. Written for 2023 rules, so check sentry rules before copying the strategy.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/18/131227xtfrj8q5qnlbb01t.attach/%E3%80%90%E5%BC%80%E6%BA%90%E3%80%91%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%20I%20Hiter%20%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88%202023.pdf) · [Forum post](https://bbs.robomaster.com/article/9461) · 84 pages · I Hiter, Harbin Institute of Technology · 2023

## Key points

- Robot: 20.7 kg, 667 x 610.7 x 695 mm, center of mass 230 mm high, pitch -29 to +34 deg. It has two gimbal levels: a fast lower one for shooting, and an upper one that keeps the LiDAR and three wide-view cameras at a steady heading.
- Center ammo feed: the magazine sits in the chassis and a feeder wheel pushes 17 mm projectiles inward, then up through the yaw axis. Early jams were fixed with a printed cover against bouncing and a more flexible layer-separating sheet. It then ran 10 minutes without a jam.
- The feed path to the barrel uses two equal-radius arcs and exits at 10 deg upward instead of a tight 90 deg turn, because in a sharp corner the projectiles push against the wall and jam.
- Swerve modules use 140 mm wheels held on both sides by Watt linkages with 60 mm links. Simulation gave 42.7 mm of vertical travel with under 0.01 mm sideways drift, so the wheelbase stays constant while spinning on bumpy road.
- Adams simulation set the ramp jump speed at 3.4 m/s, with about 44 mm of suspension compression. In a hard stop, a single suspension plate bent about 8 mm, so they supported both sides and added stiffening plates.
- The chassis frame uses 30 x 40 x 1 mm aluminum square tube, glued with epoxy and riveted to carbon plates. The team calculates 6.97 times the bending stiffness of 20 x 20 x 1 mm tube and avoids welding heat.
- Homemade slip ring that fits around the yaw motor: brass brushes were too weak to keep contact, and nickel-titanium brushes passed 100 C. Cupronickel worked, with wire for the high-current lines and flat strips for the thin lines to shed heat.
- Localization matches LiDAR scans to a map built beforehand, with IMU data in an iterated Kalman filter. Five simulation runs gave position RMSE of 0.75 to 1.20 cm. Startup fails if the initial yaw guess is too far off, so they try many headings, which is slow.
- Global planning cleans the grid path twice, leaving 1/20 to 1/30 of the original points. Local planning is a dynamic window method taking 2 to 3 ms. The team admits swerve tracked combined linear and spin speed poorly and even considered going back to mecanum wheels.
- Decision making scores a sparse set of field points by hit rate over distance (best at 1 to 3 m), who can hit whom, and closeness to teammates. A simple 2D multiplayer simulator was used to check the logic.
- Two ways to detect a spinning enemy are described: optical flow of the armor plate fed to a CNN, and a sequence network fed the four plate corner points. The team reports good results for both on real robots.
- Acceptance tests include over 90% hits on a small armor plate at 7 m without auto-aim and 100% at 5 m with it. Logged problems include peeling friction wheels that widened spread; they changed supplier and sanded the wheels regularly.

## Where to look

| Pages | Topic |
|---|---|
| 4-10 | Goals and comparison with other teams' designs |
| 11 | Main robot parameters |
| 12-14 | Center ammo feed and jam fixes |
| 14-16 | Chassis frame, bumpers and guide wheels |
| 16-25 | Swerve module, Watt linkage, jump and braking simulation |
| 26-28 | Barrel switching mechanism |
| 29-30 | Shooter and lower feed path |
| 30-33 | Homemade slip ring |
| 33-35 | Upper gimbal for LiDAR and cameras |
| 35-38 | Circuit boards and ultrasonic sensing |
| 38-43 | Software architecture and auto-aim flow |
| 43-56 | LiDAR mapping and localization, with test results |
| 56-68 | Global and local path planning |
| 68-73 | Decision making and simulator |
| 73-76 | Spinning detection with neural networks |
| 76-81 | Team task tracking, acceptance tests and problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
