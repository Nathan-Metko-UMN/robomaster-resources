# Alliance (Nanjing University of Science and Technology) RM2024 Engineer Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/43607 -->
<!-- section: mechanical/engineer -->
<!-- about: RM2024 engineer robot report: SCARA-style arm, pneumatic gold-ore picker, custom encoder and relay boards, teach-mode firmware, and a log of failures and fixes. -->

Open-source technical report from team Alliance on its RMUC 2024 engineer: a SCARA-style arm with a separate pneumatic gold-ore picker. Covers mechanics, electronics, code, arm solving and a frank review. Written for 2024 ore exchange rules, so check it against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/f3bb6a9a21624b58b65462ab760ebd4e/%E3%80%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6Alliance%E6%88%98%E9%98%9F-RM2024%E5%B7%A5%E7%A8%8B%E5%BC%80%E6%BA%90%E3%80%91%E5%8D%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/43607) · 52 pages · Alliance, Nanjing University of Science and Technology · 2024

## Key points

- Why SCARA: level 5 exchange needs yaw up to ±135°, which the team judged hard for a conventional hinged arm. Horizontal links of 227, 208 and 203.5 mm ride on a 636 mm lift, with a multi-axis wrist in front.
- Robot data: about 32.2 kg without the referee system, 598 x 598 x 596 mm folded, 928 x 1174 x 1092 mm extended. It carries up to three ores and supports level 5 exchange.
- The roll and yaw wrist joint is a parallel drive: two M2006 motors, three 2:1 stages each, bevel gears and timing belts. PLA gears were fine for testing, but nylon is advised for matches.
- Gold ore has its own picker, moved by air cylinders to keep load off the CAN bus; only the 90° cup flip uses an M2006. The first stage extends 200 mm for the center ore, or 75 mm for side ores when a swing cylinder blocks the slide.
- Suction cups: 63 mm on the arm, 80 mm on the gold picker. Sponge added tolerance but cut suction from 75 to 35 kPa. They chose double-layer cups with a printed support ring, sealed with liquid silicone.
- Custom electronics: an 18-bit absolute magnetic encoder (MT6825 plus STM32F103C8T6, CAN output) and a 22-channel relay board for the solenoid valves, split into stacked control and power boards.
- Automatic arm moves are state machines with keyframes in flash. Operators can drag the arm to record a new path, so the team could adapt to the official field's ore positions within minutes.
- Fixes worth copying: UWB would not calibrate because the lift rails became magnetized, so it moved to a separate folding mount. Bevel gears held by expansion sleeves worked loose, so snap rings replaced them.
- In the team's survey of five schools, the four using a scaled teaching-arm controller averaged 5 to 15 s per ore. The one using a parallel-arm controller averaged 14 s. Alliance reports 7.4 s for its own robot.
- Admitted mistakes: over-polishing details delayed driver practice until just before the regional, and the arm underperformed. An old non-DJI motor made the gimbal spin out of control until an M6020 replaced it.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Goals and comparison of other schools' engineers and custom controllers |
| 9-10 | Core parameters, motor and cylinder list, joint ranges, link lengths |
| 11-12 | Design priorities and reasons |
| 13-19 | Arm layout, suction roll, pitch, roll and yaw wrist, Yaw2 joint |
| 20-23 | Lift, Yaw1 joint and cable routing |
| 24-27 | Pneumatic gold-ore picker and valve control |
| 28-30 | Chassis and folding gimbal |
| 31-35 | Encoder, vacuum circuit, ore storage, suction cup tests, UWB mount |
| 36-41 | Encoder and 22-channel relay circuits and PCBs |
| 42-44 | Firmware structure, teach mode, UI updates, testing |
| 45 | Unity arm model and inverse kinematics |
| 46 | Automatic modes and failure safeguards |
| 46-47 | Version timeline, November 2023 to July 2024 |
| 47-49 | Problem and fix log |
| 50-51 | Match results compared with plan, and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
