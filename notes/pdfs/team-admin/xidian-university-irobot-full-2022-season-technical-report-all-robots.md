# Xidian University IRobot: full 2022 season technical report, all robots

<!-- source: https://bbs.robomaster.com/article/9137 -->
<!-- section: team-admin/knowledge -->
<!-- about: Xidian University's 2022 report on seven robot systems, strongest on hero design, supercapacitor control, chassis power control and auto-aim. -->

Technical report by team IRobot of Xidian University for the 2022 season, covering infantry, sentry, hero, engineer, drone, dart system and radar station. It is old: later seasons changed the rules it relies on, such as the rail sentry and the hero's extra 17 mm barrel.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/17/152644ziggjc09jicfp906.attach/西安电子科技大学%2BIRobot%2B2022赛季技术报告开源.pdf) · [Forum post](https://bbs.robomaster.com/article/9137) · 198 pages · IRobot, Xidian University · 2022

## Key points

- Infantry: 19 kg, 580 x 520 mm, four M3508 wheel motors, GM6020 yaw and pitch, M2006 feeder wheel. The gimbal turns 360 degrees in yaw and pitches +30/-18 degrees. Bearings carry the gimbal weight so the direct-drive yaw motor does not take ramp jump loads.
- Infantry shooter: 60 mm friction wheels at 73 mm centers leave a 13 mm gap. Hardness 50 wheels became pitted and muzzle speed drifted; hardness 60 wheels held it to about 0.2 m/s at the 15 and 18 m/s settings.
- Two heroes were built. General has swerve drive, 42 mm and 17 mm barrels, 27.5 kg. Achilles has mecanum wheels with the motors inside the hubs, 22 kg, 620 x 450 x 580 mm. The in-hub design saves space and stops wheel splay but needs precise wire cutting of the official wheels.
- General's first gimbal had two GM6020 pitch motors on the pitch axis. It was badly unbalanced and slammed backward at power-off. Version 2 moved the motors to the yaw stage with a linkage, which freed room for a 250-round 17 mm magazine.
- Hero 42 mm shooter: friction wheels with a 38 mm minimum gap. Double shots were cured with springs and a feeder delay, but the delay slows auto-aim response. The team still wanted tests of wheel speed and temperature against spread.
- The supercapacitor controller uses an STM32F334, a synchronous buck stage for charging and a boost stage for 24 V output, with switches that select the power path. Admitted flaws: redundant boost stage, plain LDO as ADC reference, resistor-divider sensing. An LTC3871 redesign was under way.
- Chassis power control fuses predicted motor power with measured power in a Kalman filter, then scales motor commands down when over the limit. Prediction is still poor during wheel slip and hard braking, and scaling the outputs distorts motion under uneven load.
- All modules talk over CAN. A small USB-to-CAN board (STM32F072, candleLight firmware, down to 19 x 10 mm) links the onboard computer, and a separate STM32F103 board broadcasts referee system data and draws the operator UI.
- While spinning, robots drifted off the commanded direction because of encoder-to-motor delay. The fix adds yaw motor speed times a tuned offset of 1 to 10 ms to the gimbal-chassis angle.
- Hero outpost mode: average about 25 centered armor plate positions (1 to 2 s), then time shots from the 0.8333 s interval between plates. Single-camera distance error is named as the main cause of misses.
- Sentry: four small follower wheels on an uneven rail left the drive wheel slipping, so the team went to two custom rubber-coated followers. The friction wheel gap went from 13 to 12.5 mm for more muzzle speed, and the C board was moved away from friction wheel vibration.
- The radar station has no LiDAR. YOLOv5 finds armor plates, and hand-marked points in six field zones map them to the field by perspective transform. It is cheap and simple, but gives no true depth and takes long to calibrate on site.

## Where to look

| Pages | Topic |
|---|---|
| 5-12 | Infantry mechanical design and quick-release parts |
| 13-32 | Infantry electronics: USB-to-CAN, referee data board, chassis board, supercapacitor controller |
| 33-51 | Firmware: chassis, power control, gimbal, referee UI |
| 52-56 | Power rune detection and prediction |
| 57-68 | Sentry mechanical design, brake and gimbals |
| 69-73 | Sentry software and version history |
| 74-87 | Swerve dual-barrel hero (General) |
| 88-98 | Mecanum hero (Achilles), 42 mm shooter, double-shot fixes |
| 98-136 | Hero electronics and firmware, largely repeated from the infantry part |
| 137-151 | Hero auto-aim, trajectory, Kalman filter, digit classifier |
| 151-157 | IMU attitude estimation (Mahony) |
| 157-160 | Camera exposure tuning and outpost mode |
| 162-174 | Engineer: ore pickup, suction cup sizing, control |
| 175-184 | Drone frame, gimbal and firmware |
| 185-195 | Dart launcher |
| 196-198 | Radar station |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
