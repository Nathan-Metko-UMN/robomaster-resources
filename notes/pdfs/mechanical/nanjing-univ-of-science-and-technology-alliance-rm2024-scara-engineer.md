# Nanjing Univ. of Science and Technology Alliance: RM2024 SCARA Engineer Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/43607 -->
<!-- section: mechanical/engineer -->
<!-- about: 2024 engineer robot report covering a SCARA arm with differential wrist, pneumatic gold-ore pickup, custom encoder and relay boards, firmware, and an honest review of failures. -->

Open-source technical report by the Alliance team of Nanjing University of Science and Technology on its 2024 RMUC engineer: a SCARA-style arm plus a separate pneumatic gold-ore mechanism. Ore sizes, exchange levels and size limits follow 2024 rules, so check them against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/4979846156c8444a9ce78d0b6d0b69b7/%E3%80%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6Alliance%E6%88%98%E9%98%9F-RM2024%E5%B7%A5%E7%A8%8B%E5%BC%80%E6%BA%90%E3%80%91%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/43607) · 51 pages · Alliance, Nanjing University of Science and Technology · 2024

## Key points

- Why SCARA: level 5 exchange needed yaw angles up to ±135°, hard for a hinged arm. The team put a multi-axis wrist on a horizontal arm with a 636 mm lift. Links are 227, 208 and 203.5 mm; the robot weighs about 32.2 kg without the referee system.
- The roll and yaw wrist joint is a bevel-gear differential driven by two M2006 motors mounted further back, each with three 2:1 reductions. PLA bevel gears were fine for testing; nylon is advised for matches. The roll bevel gear is split into four replaceable quarters.
- The lift uses a double-travel stage with the motor on the first stage. The arm weighs about 4.5 kg, but double travel doubles the load on that stage, so two 5 kg constant-force springs offset it. A photoelectric switch at the top recalibrates height in case the drive slips.
- Gold ore is taken by a separate pneumatic multi-stage pusher, which keeps extra motors off the CAN bus. The team built its own 22-channel relay board with an STM32F103C8T6 because commercial units had too few channels and took too much space.
- Suction cups: 63 mm on the arm, 80 mm for gold ore. Adding sponge improved tolerance but cut vacuum from 75 to 35 kPa, so it was dropped. Double-layer cups sagged until a printed support ring sealed with liquid silicone was added.
- Five custom magnetic encoder boards (MT6825 plus STM32F103C8T6) send 18-bit absolute angle over CAN. One weak point: the wrist roll encoder sits behind a 1:2 gear stage, so roll has two possible readings and the operator must correct it by hand.
- Firmware adapts Hunan University's open-source framework to a DM H7 board. Automatic arm moves are recorded by dragging the arm and saved to flash, so a new ore pickup routine takes minutes. Modes are picked by ID number on the remote.
- The team compared custom controllers at five schools. Four scaled teaching arms averaged 5 to 15 s per ore; the one parallel-arm controller averaged 14 s. Nearly all national top-16 teams used teaching arms.
- Faults fixed: lift rails became magnetized and blocked UWB calibration, so the UWB moved to a separate folding mast. Bevel gears came loose on expansion sleeves, so snap rings replaced them. A stretched belt skipped teeth until a tensioner was added.
- Match result: 7.4 s average per exchange (from one late match), but only one gold ore secured in the main matches against a plan of two. A collision with a teammate at the start caused a motor fault. A gantry engineer was kept as a backup robot.
- Admitted mistakes: perfectionism over small control details left operator practice until just before the regional. Old non-DJI motors without documentation failed in matches; one made the gimbal spin out of control and was replaced with an M6020.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Background, goals, comparison of other schools' engineers and custom controllers |
| 9-10 | Core specs: size, weight, motors, cylinders, joint ranges, link lengths |
| 11-12 | Task priorities and overall design choices |
| 13-19 | Arm layout, suction roll, pitch, differential wrist and Yaw2 joint |
| 20-23 | Lift, Yaw1 joint and wire routing |
| 24-27 | Pneumatic gold-ore mechanism and valve control |
| 28-30 | Chassis and folding gimbal |
| 31-34 | Vacuum circuit, ore storage, suction cup tests, folding UWB mast |
| 35-40 | Magnetic encoder and 22-channel relay board circuits |
| 40-43 | Firmware structure, automatic modes, UI refresh and testing |
| 44 | Unity arm model and inverse kinematics |
| 45 | Operator modes and failure safeguards |
| 45-48 | Version timeline and problem log |
| 49-50 | Match performance review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
