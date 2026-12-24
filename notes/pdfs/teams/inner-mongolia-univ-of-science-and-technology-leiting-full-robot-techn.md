# Inner Mongolia Univ. of Science and Technology (Leiting) full-robot technical report, RM2015

<!-- source: https://bbs.robomaster.com/article/1136 -->
<!-- section: teams/china-north -->
<!-- about: 2015 report on mecanum chassis, two-stage friction wheel turret, pole-climbing sentry, mechanical reload station, power boards and wiring, with failures explained. -->

Award-winning 2015 technical report by the Leiting team covering two infantry, one gunner robot (similar to a hero), a pole-climbing sentry, an automatic reload station, power boards and wiring. It is old: the pole-climbing sentry and team-built reload station were tasks of the 2015 contest.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/21/120540ltzitqw02z2aun9k.attach/%E4%BC%98%E7%A7%80%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E5%A5%96__%E5%86%85%E8%92%99%E5%8F%A4%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6_RM20157600.pdf) · [Forum post](https://bbs.robomaster.com/article/1136) · 43 pages · Leiting (Thunder), Inner Mongolia University of Science and Technology · 2015

## Key points

- Chassis choice: three-omni, differential and four-wheel mecanum layouts were compared on agility, impact resistance, ease of making and stability. Mecanum won although it is harder to make than the differential drive.
- Chassis build: two layers of hard aluminum plate, with 25x25 aluminum beams linking the front and rear wheel plates, and independent shock absorbers. An ordinary hinge replaced the custom suspension pivot to save money, with similar results in their test.
- Assembly problems: the frame sagged and wheel axes tilted, fixed with 3D-printed ABS supports between the plates. Motors also hit the plate as the suspension moved, so they cut clearance into it.
- Infantry gimbal: they removed the yaw stepper from the official design because the shaft and supports flexed and shook, and let the chassis do the turning. The one-sided pitch motor also caused vibration, cured with a thicker side support and a tie bar.
- Gunner robot: six vertical tubes hold 60 projectiles, fed through a hose to two friction wheel stages for more range. The barrel is PVC pipe, and the yaw motor was removed because the loaded turret was hard to drive and brake.
- Sentry: three climbers were built for a 9 cm pole. The first slipped, and the second used magnets that stuck to the steel pole at startup. The third, with a wider claw plus driven friction wheels and idlers, reached the top.
- Reload station: the infrared-triggered version failed at the North China regional because it needed exact distance. The final version is purely mechanical: the robot pushes a flap that opens the magazine door, and two robots can load at once.
- Power: a UC3842 boost stage feeds the gunner's 30 V friction wheels. XL4015 modules step 15 V down to 12 V for the gimbal and main controller and 6 V for the feeder driver. Infantry friction wheel ESCs need 9 V at over 6 A, so they got a synchronous-rectified buck converter.
- Control: one STM32F407ZGT6 runs each robot and talks over CAN to BTN7971B chassis motor drivers with a single PID speed loop. The feeder wheel uses a cheap L298N driver without precise speed control.
- Wiring lesson: rushed, messy wiring with oversized wire at the regional made faults hard to trace, and a voltage regulator burned out. They then planned one shared layout for three robots, separating power lines from signal lines.

## Where to look

| Pages | Topic |
|---|---|
| 1-5 | Chassis options compared and design requirements |
| 5-11 | Mecanum motion, suspension, wheel parts, frame and assembly fixes |
| 11-14 | Infantry friction wheel gimbal and changes to the official design |
| 15-16 | Gunner robot turret with two friction wheel stages |
| 17-20 | Three pole-climbing sentry designs, motor and material choice |
| 21-23 | Automatic reload station, infrared and mechanical versions |
| 23-27 | Boost and buck power circuits |
| 27-30 | Chassis and feeder motor drivers, CAN wiring |
| 30-34 | Infantry and gunner control flow and code excerpts |
| 35-41 | Sentry electronics, three versions, camera correction |
| 42-43 | Wiring rules and module layout |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
