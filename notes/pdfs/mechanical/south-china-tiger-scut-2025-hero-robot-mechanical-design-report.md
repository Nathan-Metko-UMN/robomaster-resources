# South China Tiger (SCUT) 2025 hero robot mechanical design report

<!-- source: https://bbs.robomaster.com/article/803686 -->
<!-- section: mechanical/hero -->
<!-- about: SCUT's 2025 hero design report: swerve versus mecanum, center versus tangential feed, and six-friction-wheel shooter test results. -->

Mechanical report by the South China Tiger team of South China University of Technology on its 2025 hero. It covers three versions: a first robot for the University League, a swerve robot with center ammo feed for the regional, and a mecanum robot with a six-friction-wheel shooter for the national finals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/07f510bc303a4da0a58713c1a29575771756092800041/RM2025-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E8%8B%B1%E9%9B%84%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803686) · 41 pages · South China Tiger, South China University of Technology · 2025

## Key points

- The swerve hero was built to save weight and spin faster, but reached 31 kg loaded and missed its speed targets. For nationals the team went back to mecanum wheels and tangential feed; listed weight fell from 30 kg to 26 kg, with 70 rounds in both versions.
- Center feed used a 9-slot, 230 mm feeder wheel driven by module 2 fiberglass gears (37 and 117 teeth, 5 mm driven gear). The gears showed no obvious wear through the regional and nationals.
- In the center feed path, the team kept the spiral and lift sections separate and enlarged the spiral radius to lower the pressure angle. It is about 37.7 degrees in the spiral and peaks at 41.6 degrees in the lift.
- Lubrication advice: bearings where projectiles press hard on the wall, PTFE sheet or tape only in low-load areas because it deforms or tears, and POM where wear resistance matters.
- Changing the feeder motor from 1:27 to 1:51 reduction fixed weak feeding, but a jam could then snap the 3 mm carbon feeder teeth. Going to 5 mm plate and moving the layering bearing ended the breakages.
- A proximity switch detects the feeder tooth, then the wheel turns a fixed extra angle and stops. This prevents accumulated error and makes the projectile's ready position adjustable in software.
- The yaw structure sits inside the ammo bin and leaves pockets 75.5 mm wide, just too narrow for two 42 mm projectiles side by side. Projectiles bridge there and cause empty shots; the team lists this as unsolved.
- Six-wheel shooter tests: flat wheels tolerated misalignment between stages better than grooved ones, but wore visible grooves after about 2,000 shots. 45A and 50A hardness gave similar spread, 55A was worse, and 50A was chosen for life.
- Best spread came with a 37.2 mm circle between the wheels and equal compression in both stages. A slower first stage and faster second stage worked best, and slightly slowing the second-stage lower wheel cut left-right spread.
- Centering uses two spring ball screws plus dowel pin rails: the first holds a single round, the second centers it. The projectile should touch the friction wheels right after leaving the second ball.
- Moving the pitch axis back 100 mm made the feed tube too long and heavy and caused jams, so the final design used 30 mm. Gimbal structural parts, except the base plate, can be swapped within 20 minutes.
- Admitted mistakes: shallow analysis of options, changing direction repeatedly, slow handoffs and schedule slip. A wrong wheel speed ratio found just before nationals put many earlier shooter tests in doubt and forced retesting.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Problems and requirements for each robot version |
| 7-11 | Option comparisons: chassis, feed, gimbal, shooter |
| 11 | Basic parameters of versions two and three |
| 11-14 | Swerve wheel modules and welded frame |
| 14-16 | Mecanum wheel rework and clamp-plate coupling fix |
| 16-22 | Center feed: gears, path, lubrication, sensor, ammo bin |
| 22-24 | Tangential feed, broken teeth and feed comparison |
| 24-26 | Yaw axis, slip ring modification and belt drive |
| 26-31 | Pitch axis, spring gravity compensation, sliding feed joint |
| 32-35 | Finals gimbal: lightening, feed tube, quick removal |
| 35-37 | Three-friction-wheel shooter and centering |
| 37-40 | Six-friction-wheel shooter and test results |
| 40-41 | Future improvements, lessons and season timeline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
