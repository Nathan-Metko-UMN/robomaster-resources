# Jiangxi University of Science and Technology (Chengfeng) hero robot technical report, RM2022

<!-- source: https://bbs.robomaster.com/article/9154 -->
<!-- section: mechanical/hero -->
<!-- about: 2022 hero robot report covering a first chassis-fed ammo design, feeder jam fixes, a 27 V 5 F supercapacitor, gimbal control and classical vision. -->

Technical report by the Chengfeng team on its 2022 hero, the team's first with ammo fed from the chassis. It covers mechanics, supercapacitor hardware, embedded control and vision, with a frank problem log. It is from 2022, so check rule-based values such as buffer energy against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/13/165159c9jc4hgg6ghl74h0.attach/江西理工大学%2B乘风%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9154) · 73 pages · Chengfeng, Jiangxi University of Science and Technology · 2022

## Key points

- Specs: 29.2 kg with referee system, 680 x 550 x 650 mm, center of gravity 227.88 mm high, 1.7 m/s top speed, 17 degree climb, pitch 20 degrees down and 48 up. Drive is four M3508; yaw and pitch use GM6020.
- Moving the feeder and magazine to the chassis made the gimbal lighter and allowed up to 67 large projectiles. The cost was a long feed path that jams easily, and the design took two iterations.
- The first feeder, with a center exit, ran well alone but stalled once the feed path was full: the motor had to lift all the projectiles while losing part of its force against the stop block. They switched to a side-exit feeder based on Dalian University of Technology's.
- M3 screws joining M3508 shafts to wheels and to the feeder sheared off inside the motor. Fixes: a clamping plate held by an M5 bolt on the wheels, and a coupling that carries the load on the feeder.
- Remaining feeder jams happened at the exit, where projectiles hop slightly. A shaped top plate, exit bearings and a small reverse rotation cleared them; too much reverse can damage printed parts and the motor.
- A half-X TPU print above the barrel presses the waiting projectile down and to the center, and its two small posts stop double shots. The aim is the same starting state at the friction wheels for every shot.
- The linked adaptive suspension was dropped close to competition: unsuitable extension springs left the chassis too low for the 200 mm step. The final robot uses independent suspension with short 85 mm dampers.
- Supercapacitor: ten 2.7 V 50 F cells in series (27 V, 5 F) behind a bidirectional buck-boost converter, run by an STM32H750 with high-resolution PWM. The chassis stays in parallel with the power management module, so its voltage holds.
- Gimbal control is cascaded angle and speed PID using IMU rate as the derivative term, plus a first-order Kalman filter. Pitch feedforward, fitted from the holding voltage at each angle, also cured motor overheating.
- Vision uses classical OpenCV: low exposure, light bar pairing, then gamma correction so the plate number can filter candidates. The linear Kalman predictor fails when a target suddenly reverses.
- Match failures: worn friction wheels cut muzzle speed, and yaw ran away until chassis-follow went from one loop to two. Two were left unsolved: capacitors ran flat by the third game, and the control board took about 30 s to power up after a revive. The author suspects the two-board layout.

## Where to look

| Pages | Topic |
|---|---|
| 4-9 | Review of other schools' designs |
| 11 | Core specifications |
| 13-16 | Chassis frame, wheel modules, suspension |
| 17-19 | Shooter, projectile hard stop, yaw and pitch |
| 20-24 | Magazine, feeder versions, feed path |
| 24-27 | Machining choices, module layout and wiring |
| 28-36 | Supercapacitor hardware and part selection |
| 37 | Problems met in matches and fixes |
| 38-41 | Firmware architecture and task list |
| 42-46 | Gimbal control, mouse and keyboard filtering |
| 47-48 | Variable-speed spinning, supercapacitor modes |
| 50-62 | Vision: detection, anti-spin, trajectory, prediction |
| 63 | Operator UI |
| 64-65 | Version history with dates |
| 66-69 | Problem and solution log |
| 71-72 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
