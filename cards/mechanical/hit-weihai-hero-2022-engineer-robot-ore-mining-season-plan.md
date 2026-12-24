# HIT Weihai HERO 2022 engineer robot (ore mining) season plan

<!-- source: https://bbs.robomaster.com/article/8741 -->
<!-- section: mechanical/engineer -->
<!-- about: 2022 engineer robot plan from HIT Weihai's HERO team: four-bar ore lift, friction wheel ore storage, differential gimbal, power and control layout. -->

A 20-page plan dated December 2021 by team HERO of Harbin Institute of Technology, Weihai, for its 2022 season engineer robot. It records intentions, not test results. It relies on the 2022 ore and resource island rules; later seasons changed them.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/193723vtptcj5x4v4qvtxz.attach/哈尔滨工业大学（威海）%2BHERO%2B工程采矿%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8741) · 20 pages · HERO, Harbin Institute of Technology (Weihai) · 2022

## Key points

- The team admits its previous engineer worked poorly. Top priority is a new ore pickup that tolerates the changed pose of the No. 1 ore, with vision alignment and one-button sequences; next is accurate catching of falling ore at up to 1000 mm.
- Lift: a four-bar linkage plus platform and claw, modeled on the 2021 engineer from HIT's main campus. An air cylinder lengthens the front arm so the linkage stops being a parallelogram and the platform tilts to catch ore.
- Ore storage: four stacked friction wheel units replace a passive bin. The lower two keep driving the first ore down while the upper two run their left and right sides out of sync, which flips the second ore for exchange.
- Chassis: a #-shaped frame of aluminum tube and carbon fiber plate on mecanum wheels, with stiff, short-travel independent suspension because the rules set no bumpy road demands. A new high-current drive scheme is meant to make better use of the supercapacitors.
- Gimbal: two M2006 motors drive a differential bevel gear set, with a slip ring for unlimited rotation. The IMU cannot give yaw after a respawn, so page 14 describes a routine that finds yaw zero by tilting the head and reading pitch and roll.
- Power: ten 50 F supercapacitors in series, each with an overvoltage protection chip, charged from two batteries by a dual buck board using an STM32F103C8T6. Ideal diodes stop the batteries from charging each other.
- Current sensing uses 2 milliohm shunts with an INA240 amplifier, chosen because it rejects PWM noise from the MOSFET drive. The IMU board pairs an ICM20602 with an STM32F446 and sends solved data over CAN.
- Control: a DJI C board is the main controller. The motors exceed what two CAN buses can carry, so STM32F105 sub-boards run the motor loops and the main board sends them angle and speed targets.
- Vision: color threshold, contour fitting and SolvePnP locate the ore, with depth camera point clouds added for island alignment. A proximity sensor triggers the grab on falling ore, with timing calibrated for sensor and filter delay.
- Budget lines are 2,000 each for profiles, standard parts, machined parts and raw stock, plus 4,000 for electrical (presumably RMB). They add up to 12,000, but the document prints a total of 10,000. School funding is listed as 100,000.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Rule analysis and priorities |
| 5-7 | Chassis and suspension |
| 7-8 | Differential gimbal |
| 8-9 | Friction wheel ore storage |
| 9-10 | Four-bar lift and claw |
| 10-12 | Power, control boards and sensors |
| 12-14 | Software and gimbal zeroing routine |
| 14-15 | Ore alignment and falling ore detection |
| 16 | Test plan |
| 16-17 | Schedule |
| 17-18 | Staffing and team building |
| 18-19 | Budget, funding and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
