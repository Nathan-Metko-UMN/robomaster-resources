# Chongqing Univ. of Technology DREAMER: Hero Lob Shot Season Plan (2022)

<!-- source: https://bbs.robomaster.com/article/8755 -->
<!-- section: mechanical/hero -->
<!-- about: 2022 season plan for a lob shot hero robot, covering the one-piece barrel, shorter ammo feed, lower stacked chassis, stiffer gimbal and budget. -->

Season plan by team DREAMER (Chongqing University of Technology), dated December 2021, for a hero robot in the 2022 lob shot single event. It covers mechanics, electronics, control, staffing and budget. Pages 17-37 are mostly generic theory. It is old, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/20/221349sse2r4e2sjsi8244.attach/%E9%87%8D%E5%BA%86%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20%E5%A3%AB%E7%BB%A7%20DREAMER%20%E8%8B%B1%E9%9B%84%E5%90%8A%E5%B0%84%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8755) · 45 pages · DREAMER, Chongqing University of Technology · 2022

## Key points

- The team admits its previous hero had an unstable trajectory and short range. It blames a long ammo feed path holding many projectiles, and friction between projectile and barrel at the shooter.
- Main shooter fix: the barrel section between friction wheels and speed-measuring module was a 3D-printed part plus aluminum tube, which lost concentricity through print error and deformation. It becomes one machined aluminum tube located by printed parts.
- The feed path was shortened without changing the feed method. Fewer stored projectiles means less weight loading the feeder motor and smoother feeding. No measured spread or range results are given.
- Chassis frame went from a spliced design back to a stacked one, because fitting the slip ring had made the old robot tall, with a high center of gravity and trouble on slopes. Main material is 40x40x2 aluminum square tube.
- The lower chassis has a second use: its protective square-tube frame can be pressed against the guardrail at the lob shot spot to position the robot.
- Mecanum wheels were kept because the team judged swerve technology immature. Each independent suspension module now has two shock absorbers, after single ones were damaged under load.
- Wheels are now supported on both sides. Single-sided mounting made them splay outward and put high load on the motor shaft. Printed parts between the two module plates keep them parallel and evenly loaded.
- Ammo feeds from below through a central aluminum tube that turns with the gimbal. A large bearing on a fiberglass plate holds the top and a small bearing locates the bottom. The tube shares gimbal load, and the team says the design reduces shake.
- Gimbal side plates are carbon fiber with an added reinforcing plate between them to stop outward spreading. The team ran static stress analysis on the side plates, central bearing and wheel module plates.
- PID tuning uses two methods: watching motor response on a serial waveform tool, and identifying the transfer function in MATLAB System Identification, then auto-tuning with PID Tuner.
- Budget lines include M3508 motors (quantity 9, listed at 499), GM6020 motors (3, at 899) and 500x500x3 carbon fiber plates (5, at 1200). It does not say if prices are per unit or total. Planned funding is 5000 from the school and 3000 from sponsorship.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Lob shot requirements and last season's problems |
| 5-7 | Chassis frame, wheel modules and suspension |
| 7-8 | Central ammo feed tube and bearing support |
| 8-9 | Gimbal structure and stress analysis |
| 9-10 | Feed path and one-piece barrel |
| 12-13 | Boards, gyroscope and camera choice |
| 13-15 | Software layers and communication links |
| 15-16 | PID tuning with MATLAB |
| 17-25 | Textbook filtering, Kalman and PID theory |
| 26-37 | Generic software testing and continuous integration text |
| 38 | Schedule |
| 39-42 | Staffing and team building |
| 42-44 | Budget and funding |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
