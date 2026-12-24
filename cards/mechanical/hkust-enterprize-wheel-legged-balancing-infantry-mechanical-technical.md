# HKUST ENTERPRIZE wheel-legged balancing infantry: mechanical technical report (RM2024)

<!-- source: https://bbs.robomaster.com/article/20424 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: HKUST's 2024 balancing infantry report: spring gravity compensation, five-bar leg geometry, low-cost frame, gimbal, shooter and a failure log. -->

Mechanical report released with the open-source 2024 balancing infantry of ENTERPRIZE, the HKUST team. It covers a five-bar wheel-legged chassis with spring gravity compensation and a gimbal holding over 400 projectiles. Size and inspection limits are those of 2024, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/413a60f39d80459a94f96c976bd59264.pdf) · [Forum post](https://bbs.robomaster.com/article/20424) · 20 pages · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2024

## Key points

- Main idea: one extension spring per side pushes the leg down and carries part of the robot's weight. For a 25 kg robot, calculated standing torque per joint motor falls from 2-7 N*m to about +/-1 N*m. The team saw roughly double the walking battery life and much cooler motors.
- Spring geometry to copy: hook point 22 mm from the joint center, 68 degrees between the hook line and the thigh, stiffness 4000 N/m. Leg: 150 mm joint motor spacing, 150 mm thigh, 270 mm shank. Firmware computes spring torque from the two joint angles and subtracts it.
- Robot data: 21.8 kg, 445 x 445 x 780 mm extended, 1900 J supercapacitor. Measured speeds: 3.5 m/s on flat ground, 1 m/s on a 35 degree slope, 2.5 m/s on a 17 degree ramp jump. It can right itself after falls, except onto its side.
- Motors: HT-04 joints and M1505B_111 wheel motors on the five-bar chassis; GM6020 for yaw and pitch, M2006 feeder, two M3508 on the friction wheels. A serial leg version is listed with P1010B-111 joints and M1505A_222 wheels.
- Hard stops: a joint stop at about 45 degrees upward plus a stop at the leg root, instead of only limiting the thigh at the motor. This passes the size check but leaves enough travel to scrape up a step, which needs less operator timing than jumping. The upper stop is printed in TPU 95A.
- Joint fix: in 2023 the carbon fiber thigh was bolted straight to the HT-04 output and legs broke off in jumps. Now a CNC part in a large bearing takes the load. The cheap printed spacer and fiberglass bearing clamp is barely strong enough: screws loosen and damage the motor housing threads, so they advise CNC aluminum.
- Low-cost frame: 1 mm wall aluminum square tube filled with very low infill 3D-printed parts, which stop the tube from crushing when screws are tightened. The outer tubes bolt directly to the fiberglass shell. The team says it survives repeated failed ramp jumps and rolls.
- Ammo feed: a 0.8 mm steel sheet reinforces the feeder wheel, and the feed chain works best with a 17 mm corner radius and MR52ZZ bearings on 2 x 10 mm pins. The design goal was a jam-free 20 Hz. PETG, PLA and ABS prints all worked.
- Shooter: concave friction wheels 70 mm apart with 1 mm compression per side. Two rubber-coated bearings with a 16.6 mm gap center the 17 mm projectile. The central CNC part cost 419.36 yuan for two. Support bearings must be high quality (SKF 6204ZZ here) or they overheat; a smaller size would also work.
- Failures logged: guide wheel plates cracked at lightening holes, leg bearings were too small for drops, a loose cable tie end jammed the feeder, and printed pitch stops and magazine lid parts broke. Fixes were solid plates, thicker bearings, tape over the feeder, screw-head stops and aluminum brackets.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Design goals, core specifications and motor list |
| 6 | Problems of the 2023 robot that drove the redesign |
| 7 | Aluminum tube frame with printed filling |
| 8-9 | Five-bar leg dimensions and hard stops |
| 9-10 | Joint motor reinforcement with a large bearing |
| 10-11 | Spring gravity compensation: geometry and torque graph |
| 12-13 | Drop-down wiring cover, light bar mounts, guide wheels |
| 14 | Gimbal layout, ammo feed and feed chain |
| 14-16 | Shooter: friction wheels, central CNC part, bearings |
| 17 | Load simulation of carbon fiber thigh and shank |
| 18 | Version history and failure log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
