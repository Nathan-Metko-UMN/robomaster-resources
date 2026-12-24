# HIT Weihai HERO: Infantry Racing and Smart Shooting Season Plan, 2022

<!-- source: https://bbs.robomaster.com/article/8741 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan for one infantry robot, with gimbal inertia figures, shooter design, power rune prediction, a spread test method and a budget. -->

A 16-page plan by team HERO (Harbin Institute of Technology, Weihai) for one infantry robot in the 2022 racing and smart shooting event, dated December 2021. It states goals, not finished results. Check its power rune and event rules against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/193722fqyhyr3wphw3kkxk.attach/哈尔滨工业大学（威海）%2BHERO%2B步兵竞速与智能射击%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8741) · 16 pages · HERO, Harbin Institute of Technology, Weihai · 2022

## Key points

- Main targets: all shots within 100 x 100 mm at up to 8 m, a new adaptive suspension for fast slopes, and a gimbal with less inertia and less yaw offset. The team had almost no adaptive suspension experience, so the new chassis only has to match the old one: 14.5 kg and 3.2 m/s.
- Moving the 6020 motor closer to the yaw axis (115 mm to 68 mm) cuts calculated yaw inertia from 28,811 to 24,786 kg*mm2, or 14%. With 1.2 N*m of torque, peak acceleration rises from 41.65 to 48.42 rad/s2, about 16%.
- Be careful with the claimed 0.52 s to 0.48 s gimbal move time: the formula appears to mix 11.4 degrees with rad/s2. The relative gain of about 7% still makes sense, but the absolute times do not.
- Shooter plan: a U-groove bearing locates the projectile and adjustable ball plungers fine-tune its position. The known risk is that firing shock wears the plunger threads, so the team wants to find the best setting and then replace the plungers with two U-groove bearings.
- Friction wheels use 3508 motors with PID. The integral term is paused at the moment of firing to keep wheel speed consistent and help it settle quickly after each shot.
- Gimbal control adds pitch compensation for linkage geometry (from the encoder) and gravity (from the gyro). Auto-aim setpoints are smoothed and rate-limited, with feedforward planned. High current at low motor speed is treated as a jam.
- Power rune vision: most position error lies along the camera's line of sight, not just the Z axis. Projecting detected points onto the known rune plane, then fitting a circle over 200 frames, gave millimeter-level center and radius with a fixed camera.
- Large rune prediction: find the time zero where the speed crosses its average value, and use the sign of acceleration to choose between the two crossings. Then integrate the speed formula over the flight time and add it to the current measured angle.
- Electronics: a 4.5 x 4.5 cm STM32F427 core board with two CAN transceivers and an 80-pin board-to-board connector, plus a base board per robot. The new IMU moves from ICM20602 and IST8310 to ICM42688-P and RM3100. Surges from motor stops and collisions are the main stated risk.
- Spread test method: clamp the gimbal to a weighted fixed stand, fire about 100 single shots per round, mark hits with carbon paper, measure them on graph paper and archive every result for handover.
- Staffing is 7 people: 2 mechanical, 2 embedded control, 2 hardware and 1 vision. Listed costs total 27,000 (currency not stated): 5,000 mechanical, 12,000 control, 7,000 vision and 3,000 travel. Expected funding is 25,000, so the plan is 2,000 short.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Rule analysis, suspension goals, gimbal inertia and shooter design |
| 5-6 | Core board, base board and IMU choices |
| 7-9 | Embedded control: chassis, gimbal, friction wheels, auto-aim, jam handling |
| 10-12 | Armor plate detection and power rune coordinate correction |
| 12-13 | Small and large power rune prediction |
| 13 | Shooter spread test method |
| 13-14 | Schedule, October 2021 to August 2022 |
| 14-15 | Staffing, recruiting and team building |
| 15 | Budget and funding |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
