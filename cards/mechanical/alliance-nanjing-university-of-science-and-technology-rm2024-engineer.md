# Alliance (Nanjing University of Science and Technology) RM2024 engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/43610 -->
<!-- section: mechanical/engineer -->
<!-- about: 2024 engineer robot report covering a SCARA-style arm, pneumatic gold-ore mechanism, custom encoder and relay boards, firmware, fault log and lessons learned. -->

Technical report by the Alliance team, Nanjing University of Science and Technology, on its 2024 RMUC engineer: a SCARA-style arm plus a separate pneumatic gold-ore mechanism. Covers mechanics, boards, firmware, problems and a post-season review. Ore and size limits follow 2024 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/2d6fe65d9ae9416ba71bae463106f19a/%E3%80%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6Alliance%E6%88%98%E9%98%9F-RM2024%E5%B7%A5%E7%A8%8B%E5%BC%80%E6%BA%90%E3%80%91%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/43610) · 52 pages · Alliance, Nanjing University of Science and Technology · 2024

## Key points

- The team moved from its old gantry to an arm because high-level ore exchange needs yaw angles up to ±135°. It chose a horizontal SCARA-type arm on a 636 mm lift with a multi-axis wrist, and kept an improved gantry robot as a backup.
- Key figures: about 32.2 kg without the referee system, 598 x 598 x 596 mm at the start, 928 x 1174 x 1092 mm extended, links of 227, 208 and 203.5 mm, up to three ores carried, level-5 exchange.
- The roll and yaw 3 wrist is a bevel-gear differential driven by two rear-mounted M2006 motors, each through three 2:1 stages. Printed PLA bevel gears were fine for practice; nylon is advised for matches. The roll gear is split into four replaceable quarters.
- The lift uses a doubled-stroke two-stage column. Two 5 kg constant-force springs offset the roughly 4.5 kg arm, and an optical switch at the top recalibrates height so automatic modes survive a slipped drive.
- Gold ore is taken by an all-pneumatic mechanism, chosen to save CAN bus capacity on a single controller. Its first stage extends 200 mm for the middle ore; a swing cylinder stops it at 75 mm for side ores, where a rotary cylinder set to 10° angles the head. More cylinders add the remaining reach.
- Suction cups: 63 mm on the arm, 80 mm for gold ore. Adding sponge cut vacuum from 75 to 35 kPa, so it was rejected. Double-layer cups sagged until a printed support ring, sealed with liquid silicone, was added.
- Two custom boards: an 18-bit absolute magnetic encoder with CAN output (MT6825 and STM32F103C8T6), and a compact 22-channel relay board with a CAN control board for the solenoid valves.
- Firmware adapts Hunan University's open framework to a DM H7 board. Operators can drag the arm to record a path, saved to flash as an automatic mode within minutes. The robot has 14 automatic modes, picked by ID with the remote's switches.
- Faults and fixes: the rotating arm's cable chain magnetized the lift rails and blocked UWB calibration, so the UWB mount moved to a separate folding bracket. A noisy serial gyro link was replaced by a CAN module.
- Their survey of five teams' ore exchange lists 5 to 7 s per ore for three teams using a scaled-arm custom controller, against 14 s for one using a parallel-arm controller. One scaled-arm team still needed 15 s.
- Match results: exchange averaged 7.4 s per ore. Taking two gold ores from one position worked in on-site practice, but the robot won only one in official matches. A collision with a teammate during the opening sprint, with the arm in a risky pose, caused motor faults.
- Lessons admitted: over-polishing small control details left little driving practice before the regional, and old non-DJI motors without documentation failed in matches. One made the gimbal spin uncontrollably until replaced by an M6020.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Goals, survey of other teams' engineers and custom controllers |
| 9-10 | Core parameters, motor, cylinder and sensor list, joint ranges |
| 11-12 | Design priorities and reasons for the architecture |
| 13-19 | Arm layout, link lengths, suction roll, pitch, roll and yaw joints |
| 20-23 | Lift, yaw 1 joint and cable routing |
| 24-27 | Pneumatic gold-ore mechanism and valve control |
| 28-30 | Chassis frame, suspension and folding gimbal |
| 31-35 | Encoder, vacuum circuit, ore storage, suction cups, UWB bracket |
| 36-41 | Encoder and 22-channel relay board schematics and PCBs |
| 42-44 | Firmware structure, teach mode, UI updates, testing |
| 45 | Unity arm model and inverse kinematics |
| 46 | Automatic modes and fault fallbacks |
| 46-47 | Version timeline, November 2023 to July 2024 |
| 47-49 | Problem log with causes and fixes |
| 50-51 | Match performance and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
