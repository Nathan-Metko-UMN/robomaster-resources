# Fujian University of Technology "Wanwei Nengdian" design report, RM2019

<!-- source: https://bbs.robomaster.com/article/5562 -->
<!-- section: mechanical/engineer -->
<!-- about: RM2019 design report covering engineer ammo box grabber sizing, YOLOv3 auto-aim, gimbal system identification and a friction wheel gap test. -->

First design report (V1.0, February 2019) from the Fujian University of Technology team for RoboMaster 2019. The deepest part is the engineer's ammo box grabber; vision, gimbal modeling and a shooter test follow. It is old: the ammo box and resource island rules it relies on have since changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/28/123933b00mrmyyypmmemtz.attach/%E7%A6%8F%E5%BB%BA%E5%B7%A5%E7%A8%8B%E5%AD%A6%E9%99%A2%20%E4%B8%87%E7%BB%B4%E8%83%BD%E7%94%B5%20%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5562) · 49 pages · Wanwei Nengdian, Fujian University of Technology · 2019

## Key points

- Engineer grabber: air cylinders extend a sliding carriage and clamp the ammo box, one motor flips the box, and a motor-driven timing belt lifts the assembly. Goal: take a rear-row box within 5 s, which the previous year's robot could not do.
- Clamp sizing: a 1.36 kg box, friction coefficient 0.5 and safety factor 1.5 give about 40 N of pull. At 0.8 MPa that led to a 10 mm bore, 4 mm rod, 40 mm stroke cylinder.
- Flip motor sizing: the load torque is about 4.17 N·m. Through the 27:1 gearbox of an RM3510 this is about 0.15 N·m at the motor, which the team places near peak efficiency.
- Clamp finger FEA with 10 N friction and 20 N clamping load gave 0.081 mm maximum displacement and 6.24 MPa maximum stress. Topology optimization set to remove 20% of the material showed little left to cut safely.
- Shooter test: 17 mm projectiles at a large armor plate 6 m away, 100 shots per setting, friction wheel gaps of 11 to 13 mm in 0.5 mm steps, split versus one-piece barrel. The one-piece barrel with a 12 mm gap had the best hit rate.
- Gimbal tuning: a 1 to 500 Hz sine sweep was logged with J-Scope and fitted in MATLAB to a 4th-order closed-loop model (76.24% fit, about 10 Hz cutoff). PID gains were then tuned in Simulink instead of on the robot.
- Auto-aim: YOLOv3 replaced the previous season's light-bar matching in OpenCV and ran at 17 fps on an ARM board with CUDA. Range comes from apparent plate height; targets are scored by area, armor type and distance from the last target.
- Hero: the 17 mm shooter was split from the 42 mm gimbal because the combined unit was heavy and hard to control. A corrugated tube feeds it from a separate magazine, and a nut fixed at the barrel joint removes the internal step that caused jams.
- Small gimbal pitch: a 2006 motor with a timing belt reduction replaced the 6623 for more torque against the pull of the feed tube. Sloped side supports keep it low so it does not block the 42 mm barrel.
- Engineer sensors: infrared switches were chosen over a camera to find ammo boxes, for cost and simplicity. For island climbing, LXW5-11M limit switches beat infrared because nearby objects can cause false triggers.
- Infantry firmware: STM32F407VE gimbal and chassis boards run FreeRTOS and talk over CAN1. CAN messages go out through one queue, and losing a key module triggers an emergency stop.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Priorities and performance targets for each robot |
| 7-11 | Infantry hardware, firmware structure, offline detection, CAN sending |
| 12-16 | Engineer grabber: requirements, cylinder and motor sizing |
| 16-19 | ADAMS motion simulation of the grabber |
| 19-21 | Timing belt motor mount: material, cost, process |
| 21-26 | Clamp finger FEA and topology optimization |
| 26-30 | YOLOv3 armor detection, ranging, target choice |
| 31-33 | Hero resupply alignment, wiring, PC tuning software |
| 33-38 | Gimbal system identification and PID simulation |
| 39-41 | Friction wheel gap and barrel test |
| 41-43 | Engineer sensor selection |
| 44-46 | Hero feed tube joint and small gimbal pitch axis |
| 46-47 | Exterior design and infantry render |
| 48-49 | Motor mount drawing and machining process card |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
