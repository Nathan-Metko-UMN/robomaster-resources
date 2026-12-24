# Ares (Northeast Forestry University) RoboMaster 2018 Design Report, V2.0

<!-- source: https://bbs.robomaster.com/article/4262 -->
<!-- section: mechanical/infantry -->
<!-- about: 2018 Ares design report covering infantry gimbal and chassis control, armor detection, barrel analysis and cost, a belt-assisted hero chassis, and a low-cost practice field. -->

Second design report (March 2018) by team Ares of Northeast Forestry University. It sets goals for all robots and works through examples, mostly on the infantry, plus a hero chassis idea. It is old: rules, field and motors have changed since, so treat limits as historical.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/14/185954wnacat6fyeayb7ua.attach/%E4%B8%9C%E5%8C%97%E6%9E%97%E4%B8%9A%E5%A4%A7%E5%AD%A6-Ares%E6%88%98%E9%98%9F-RMDK-2018-DDEPU-%E7%AC%AC2%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/4262) · 46 pages · Ares, Northeast Forestry University · 2018

## Key points

- Infantry chassis moved from RM35 motors with external encoders to 3508 motors, whose ESCs report speed directly. The team admits its current control is only simple clamping and plans to cascade current and speed loops.
- Gimbal yaw normally holds its heading from an MPU6050 IMU, so the barrel keeps its direction while the chassis twists. For the large power rune it switches to motor-encoder feedback, because IMU yaw drifts.
- Pitch always uses motor feedback relative to the chassis. The team argues that holding pitch level to the ground on slopes would force the operator to make many corrections.
- Chassis twist is limited to 50 degrees in total (25 each side), with a coordinate rotation from chassis to gimbal axes. The 80 W limit is split between wheels in proportion to each wheel's commanded speed.
- Reported infantry tests at 18 kg and 80 W: 2 m/s top speed on flat ground and a 20 degree slope climbed easily. The stated limits are a 45 degree slope and a 20 mm obstacle.
- The hero idea for the two-step resource island adds double-sided timing belts beside the mecanum wheels, driven by the same motors. The front pulley extends by a through-type lead screw motor to stay within size limits; no climb test is reported.
- Armor detection is classic OpenCV: HSV threshold, contours, Canny, ellipse fits, then light bar pairing by angle and height difference. It fails under strong light, large reflections, or when one light bar looks too small.
- A home-made muzzle speed and fire rate tester uses two infrared sensors that trigger STM32F405 interrupts and a timer, with results sent over serial. The team claims microsecond resolution. Listed 17 mm shooter specs are 25 m/s, 8 Hz maximum fire rate and 200 rounds.
- Barrels were 3D printed in resin at about 36-40 yuan each, against about 80 yuan for CNC milling. Printed ones met the team's test needs, so printing was chosen for all 5 barrels and the spares.
- ANSYS transient analysis suggested that how fast the barrel tip is moving as it vibrates shifts the hit point much more than how far it is displaced. A tapered barrel of similar length and weight vibrated less, but this is simulation only, with no firing data.
- The whole team built a practice half-field in two days for about 2,100 yuan, mainly from lumber and plate stock. It has a start zone, sentry rail, half ramp with a bridge opening, and a full-size resource island.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Goals and key technical points for each robot |
| 10 | Chassis drive: RM35 versus 3508 |
| 11-12 | Gimbal control modes and flowchart |
| 13 | Infantry vision logic |
| 14-17 | Muzzle speed and fire rate tester |
| 18-25 | Armor detection steps, flowchart and failure cases |
| 26-28 | Infantry chassis changes, power split and tests |
| 29-30 | Hero chassis with timing belts for island climbing |
| 32-34 | Gimbal and shooter specs, ESC choice, sample drawing |
| 34-35 | Barrel materials, processes and costs |
| 35-38 | Barrel finite element analysis and tapered version |
| 39-41 | Machining process cards (images) |
| 42-46 | Practice field build and photos |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
