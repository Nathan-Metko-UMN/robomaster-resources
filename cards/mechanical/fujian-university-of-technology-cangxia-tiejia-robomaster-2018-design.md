# Fujian University of Technology Cangxia Tiejia: RoboMaster 2018 Design Report

<!-- source: https://bbs.robomaster.com/article/4233 -->
<!-- section: mechanical/hero -->
<!-- about: 2018 design report covering a two-stage pneumatic island-climbing lift for the hero, friction wheel gap tests, in-plane ammo feed and gimbal tuning. -->

Design report (V2.0, March 2018) by the Cangxia Tiejia team, Fujian University of Technology. Most detailed on the hero's island-climbing lift, plus infantry firmware, gimbal tuning and friction wheel tests. It is old: later seasons changed the field, robot and ammo rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/10/151543m7ycza1b7xgbaxgg.attach/%E7%A6%8F%E5%BB%BA%E5%B7%A5%E7%A8%8B%E5%AD%A6%E9%99%A2%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/4233) · 48 pages · Cangxia Tiejia, Fujian University of Technology · 2018

## Key points

- Hero targets: at least 1.3 m/s, 20 degree slopes, under 20 cm projectile drop at 5 m. It should be ready to climb the resource island within 30 s, finish collecting 42 mm projectiles by 1:30 and be back down by 2:00.
- Climb lift requirements: 450 mm of lift, at least 350 N, under 2 s, up to 200 N radial load, for a 35 kg hero. At 0.5 MPa the bore works out to 29.9 mm, so a 32 mm bore with a 12 mm rod was chosen.
- One 500 mm stroke air cylinder would raise the center of gravity too far, so two are stacked. A 320 + 100 mm split was too tall to clear the island; two equal 225 mm strokes put the claw about 390 mm up, before counting the gap under the cylinder.
- To keep side load off the cylinder rods, the lift uses an M10 floating joint tied to an MGW15C linear rail, which carries the radial force.
- An ADAMS simulation of driving in, gripping the island post and retracting 350 mm in 3 s showed the climb works. The report shows no test of a built lift.
- Claw FEA in ANSYS with 350 N and a 23 N*m moment gave 6.53 MPa peak stress and 0.010 mm displacement. Topology optimization set to remove 20% of the material found little left to cut.
- Friction wheel tests compared 50 and 60 Shore A wheels at gaps from 14 to 10 mm with 17 mm projectiles. Fitted peaks were 29.73 m/s at 10.89 mm (50A) and 29.10 m/s at 12.56 mm (60A), so 50A was chosen.
- To stop jams, the feeder wheel sits in the same plane as the barrel, so projectiles skip the curved tube. The feeder is 24 mm thick with a 21 mm deep slot.
- Two microswitches in the barrel handle ammo: the first preloads a projectile and cuts firing delay, the second counts shots. The team dropped fixed-angle feeder control because it cannot detect empty feeder slots.
- Infantry firmware runs FreeRTOS on an STM32F427 with queued CAN sending and offline detection that triggers an emergency stop. The gimbal uses gyro feedback for the speed loop and encoder feedback for the position loop.
- Gimbal tuning: a 1 to 500 Hz sine sweep logged in J-Scope, a transfer function fitted in MATLAB, then PID tuned in Simulink. The team admits a steady-state error remained on the real robot.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Robot priorities and performance targets |
| 9-14 | Infantry firmware structure and control tasks |
| 14-17 | Safety, sentry clamp, operator controls, wiring |
| 18-23 | Gimbal system identification and PID tuning |
| 24-26 | Friction wheel hardness and gap tests |
| 26-28 | In-plane ammo feed and barrel microswitches |
| 28-30 | Exterior shape and color |
| 30-35 | Hero climb lift: requirements, cylinders, rail |
| 35-37 | ADAMS climb simulation |
| 38 | Motor shaft material and cost |
| 38-44 | Claw FEA and topology optimization |
| 45 | Motor shaft drawing |
| 46-48 | Machining process sheets |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
