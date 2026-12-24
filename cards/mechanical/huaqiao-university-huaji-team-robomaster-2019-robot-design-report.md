# Huaqiao University Huaji Team: RoboMaster 2019 Robot Design Report

<!-- source: https://bbs.robomaster.com/article/5620 -->
<!-- section: mechanical/design-skills -->
<!-- about: 2019 design report with a friction wheel gap test, gimbal system identification, barrel machining costs, plate stress analysis and an engineer gripper. -->

Pre-season design report (February 2019) by Huaqiao University's Huaji team, covering requirements for four robots plus selected mechanical, vision, control and test work. It is old: later seasons changed the rules, field and robot limits it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/08/204657mhl7qxwxhxt97xuz.attach/%E5%8D%8E%E6%9C%BA%E6%88%98%E9%98%9F%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5620) · 49 pages · Huaji, Huaqiao University · 2019

## Key points

- Friction wheel gap test: 17 mm projectiles were fired at ten gaps from 10.5 to 16 mm, with snail motors, 55 Shore wheels and constant wheel speed. The fitted curve peaks at 25.44 m/s with a 12 mm gap, so the team adopted 12 mm. That is still below their 28 m/s target.
- Muzzle speed was measured cheaply: two infrared beam sensor pairs along the barrel and an Arduino timing the projectile between them. The same sensor type was then planned for the magazine wall, to estimate remaining projectiles and flash a red LED in the operator's video view.
- Gimbal system identification: a sine sweep from 1 to 500 Hz, 20 cycles per frequency, was applied to the yaw axis on a 6020 motor. J-Scope logged target and actual angle, and the MATLAB identification toolbox produced a closed-loop model with an 88.19% fit.
- A compensator designed from that model looked good on paper: 84.4 degree phase margin, no overshoot, about 0.01 s rise time and 115 rad/s bandwidth. The team admits that on the real gimbal the C version made it less stable, and left it for later work.
- Engineer ammo box gripper: two separate 32 mm stroke CU32-S spring-return air cylinders instead of one long one, to keep strength and allow position error. A timing belt (24 and 12 tooth XL pulleys) flips the box and keeps the motor near the robot's center, protecting it if the grip jams.
- Barrel: the material had to be non-magnetic and light. 6061 aluminum and carbon fiber both qualified, and aluminum won on mold and machining cost. Two barrels cost 420 yuan, of which 400 was outsourced labor; the team estimates about 3.21 yuan each in mass production with die-cast blanks.
- Hero wheel plate: finite element analysis of a glass fiber epoxy plate used a 35 kg robot, or 87.5 N per wheel, with a 0.1 mm local mesh near the springs where the safety factor was low. Topology optimization then guided the redesign, shown before and after.
- Armor detection is classic OpenCV: threshold the color channels, extract contours, fit ellipses to light bars, pair them by size, angle and armor plate proportions, then pick the largest target. It ran on an Intel NUC with a 1080p, 30 fps USB camera.
- Vision limits the team admits: light bars smear into streaks when the target spins or moves fast, and distant bars get rejected as background light. They blame camera quality and processing speed.
- Engineer towing hook: a motor-driven lead screw winds a steel cable through a moving pulley to pull a pair of lever hooks. The stacked force reduction allows a small motor and avoids the weight and energy use of a pneumatic or hydraulic system.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Requirements and priorities for infantry, hero, engineer and sentry |
| 8-12 | Infantry system diagram, hardware, task flow, chassis and gimbal control |
| 13-15 | Engineer ammo box gripper: cylinder and belt selection |
| 16-19 | Barrel drawing, material choice, machining steps and cost |
| 19-23 | Hero wheel plate finite element analysis and topology optimization |
| 24-28 | Armor plate detection method and its limits |
| 29 | Ergonomics: wiring, key layout, ammo level warning |
| 30-34 | Gimbal system identification with MATLAB |
| 34-37 | Compensator design and disappointing real result |
| 38-40 | Friction wheel gap versus muzzle speed test |
| 41-42 | Gyroscope, camera and infrared sensor selection |
| 43 | Engineer towing hook mechanism |
| 44 | Infantry exterior design |
| 45-49 | Barrel process and machining cards |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
