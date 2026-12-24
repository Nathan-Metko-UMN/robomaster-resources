# SCUT South China Tiger 2025 Sentry: Mechanical Design Report

<!-- source: https://bbs.robomaster.com/article/803637 -->
<!-- section: mechanical/sentry -->
<!-- about: Design report for a compact 2025 swerve sentry that fits the tunnel, with dual yaw, a single barrel, feed test results and quick-release parts. -->

Mechanical report by the South China University of Technology team on its 2025 RMUC sentry, a compact swerve robot with one barrel and separate big and small yaw axes, sized to pass the tunnel. Its concept follows the 2025 map and sentry rules, so check those against your season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fc82ccaf605741859e09e73a03ecf7ad1755960532676/RM2025-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E6%AC%A1%E9%AA%9E%E5%93%A8%E5%85%B5%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803637) · 25 pages · South China Tiger, South China University of Technology · 2025

## Key points

- Size and capacity: 530 x 530 x 425 mm, 25.2 kg, 235 mm listed as center-to-center wheel track, pitch from -20 to +25 degrees, and a magazine for 700+ projectiles.
- Why small and single-barrel: the 2025 sentry lost its opening invincibility and 60% defense buff, and the map changed. The team judged a second barrel wasteful because the sentry already has high cooling, and too hard to combine with tunnel clearance.
- Swerve modules: tire loads go through bearings into the plates on the aluminum frame, not into the GM6020 steering motor. A flexible spiral mount holds that motor, which relaxes assembly accuracy and absorbs shock; its screws need locking.
- Wheel covers: of three tested, the 95A printed one had clearly less grip. 90A and 80A overmolded wheels performed about the same, but 90A wore better and 80A sometimes lost its rubber.
- Big yaw: an LK 9025v2 motor drives a 630 mm 5M timing belt placed under the frame to save height and free wiring space. An RA7008 crossed roller bearing sits sunk in the frame; pockets cut 0.1 mm shallow give it preload.
- Small yaw is a direct-drive GM6020 mounted upside down so its connectors stay reachable. The layout borrows from USTC's 2024 sentry, but printed side supports were replaced with aluminum after repeated cracking.
- Pitch is a direct-drive 4310 motor, strong enough to move the shooter without balancing. The hard stop is an M5 bolt in a carbon plate slot. The team saw no obvious wear in its short use, but warns that carbon dust could harm wiring over time and suggests an aluminum insert.
- Ammo feed flaw: the all-bearing path has a bend radius of 20 (no unit given), which the team now thinks too small. Single shots failed under speed-loop feeder control and worked with an angle loop. They advise more than 3 projectiles in the bend; bearings also rust and are hard to service.
- Feed testing used over 70,000 projectiles at 20 Hz, in steps of 10 degrees of pitch and 100 projectiles of load. Low fill gave about one jam per test, a full magazine about 2 brief stalls in 5, and there was no permanent jam.
- PTFE tape on the sloped magazine surface cut leftover projectiles from 3-10 to 3-5 per run.
- Quick service: the onboard computer comes out in 3 minutes via four bolts, and the feeder wheel in 10 minutes without removing the gimbal. This answers first-version trouble with broken feeder wheels and debris in the magazine.
- Gimbal covers: mostly 1 mm heat-bent polycarbonate held by hook-and-loop and zip ties, with 3-5 mm TPU prints over odd-shaped wiring. No spares were needed at the national finals, but making spares was the slowest job before travel.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Background and ranked requirements |
| 5-7 | Chassis, gimbal and shooter options compared |
| 7-8 | Basic parameters |
| 8-10 | Swerve steering, suspension, wheels, frame and bumpers |
| 10-11 | Chassis test plan |
| 11-13 | Big yaw bearing and belt drive |
| 14 | Quick-release onboard computer and feeder wheel |
| 14-15 | Small yaw |
| 15-16 | Pitch axis and hard stop |
| 16-19 | Ammo feed path and slide opening design |
| 19-20 | Feed test method and results |
| 20-23 | Protective covers |
| 23-24 | Maintainability and lessons |
| 24-25 | Development timeline and inspection checklist |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
