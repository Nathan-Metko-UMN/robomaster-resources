# Dual-Barrel Infantry Technical Report, GMaster (XJTLU and Liverpool), RM2021

<!-- source: https://bbs.robomaster.com/article/8555 -->
<!-- section: mechanical/infantry -->
<!-- about: Full technical report on GMaster's RM2021 dual-barrel infantry: three-friction-wheel shooter, slip ring wiring lessons, gimbal PID, auto-aim and schematics. -->

Technical report by the joint GMaster team of XJTLU and the University of Liverpool on its RM2021 infantry with two 17 mm barrels. Covers mechanics, hardware, embedded control and vision. The design case rests on 2021 rules for extra barrels, levels and muzzle speed, so check it against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/220534jckkezmk1v3c2khj.attach/Liverbot%20GMaster%20-%20RM2021%20-%20%E5%8F%8C%E6%9E%AA%E7%AE%A1%E6%AD%A5%E5%85%B5%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8555) · 43 pages · GMaster (Xi'an Jiaotong-Liverpool University and University of Liverpool) · 2021

## Key points

- Shooter layout: three friction wheels side by side, with the middle wheel reversing to pick the barrel. The team judged two wheels too slow to switch and unable to fire both barrels at once, and four wheels too heavy and complex.
- Switching time: a 3508 motor without gearbox reverses from +3800 to -3800 rpm (15 m/s shots) in under 300 ms, and from +9400 to -9400 rpm (27 m/s) in under 600 ms.
- The barrels sit about 74 mm apart, so each is angled about 1 degree inward to cross at 4.5 m. In tests both hit the same point at around 4 m, so auto-aim can use the gimbal centerline without complex compensation.
- The shooter builds on Beijing Institute of Technology's 2019 open design. With top feed, projectiles slipped past the curved bearings and fired by accident; a small stop tab of TPU or cut plastic bottle behind the bearings fixed it.
- Suspension pairs a 110 mm metal shock (30 mm travel) with two sets of extension springs added for rough RMUC ground. The team admits that poor suspension and weight distribution left the robot unable to do ramp jumps reliably.
- Supercapacitor bank: nine 2.7 V 60 F cells in series (24.3 V), sized for the 2000 J limit, with BW6101 balancing. The control board uses an STM32F103, a BQ24640 charger and two INA226 sensors, but the report says it was never fitted in the end.
- Main wiring lesson: USB camera data through the slip ring picked up motor noise, making auto-aim unstable and responses slow. They advise putting the mini PC on the gimbal, using two controller boards and passing only CAN and power through.
- A 5.5 x 6.5 cm slip ring breakout board made the slip ring replaceable without stripping the wiring. It feeds the yaw motor, C board and shooter from one parallel supply, with a 24 V relay switching the shooter.
- Gimbal control is a dual-loop PID that takes the derivative from gyro rate, with yaw damping scheduled on pitch angle because inertia changes. Tracking lag was still about 50 ms; feedforward is planned next.
- Auto-aim combines classical image processing, a CNN classifier and SolvePnP at 640 x 480, taking 7 to 10 ms per frame. The lab hit rate on spinning targets was about 70% in good light, but dim, uneven arena light in Shenzhen hurt the results.
- Drag-aware trajectory solving was moved to the onboard computer over USB virtual serial, with a round trip under 1 ms. The same link logs 162 bytes of motor, remote and gyro data at 100 Hz as a black box for fault finding.
- If one mecanum wheel motor goes offline, the code also disables the wheel that would add unwanted force, so the robot can still drive, strafe and turn. This does not help if a wheel is jammed.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Why a dual-barrel infantry, and the 2021 rules behind it |
| 6-7 | Views and main specifications |
| 7-8 | Suspension design and spring values |
| 8-10 | Shooter layout comparison, switching times, barrel angle |
| 11-12 | Shooter fix, feeder wheel and magazine |
| 13-14 | Gimbal linkage, pitch motor choice, chassis fit |
| 14-18 | Supercapacitor bank and control board |
| 18-20 | Slip ring breakout board and interference lessons |
| 20-21 | C board expansion board with DAP-link |
| 21-23 | Gimbal PID design and limits |
| 24-27 | Embedded auto-aim, Kalman filters, trajectory model |
| 27-28 | Supercapacitor power control |
| 28-34 | Vision software, USB link, load sharing |
| 34-37 | Black box, wheel-loss control, operator UI, barrel switching |
| 37-38 | Test results |
| 40-43 | Circuit schematics |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
