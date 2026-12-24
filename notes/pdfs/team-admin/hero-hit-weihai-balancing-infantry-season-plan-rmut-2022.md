# HERO (HIT Weihai) Balancing Infantry Season Plan, RMUT 2022

<!-- source: https://bbs.robomaster.com/article/8741 -->
<!-- section: team-admin/season-plans -->
<!-- about: HERO's 2022 plan for a wheeled balancing infantry, with PID control, gimbal feedforward and power rune prediction tips, plus schedule and budget. -->

15-page plan dated December 2021 by team HERO of Harbin Institute of Technology (Weihai) for a balancing infantry in the infantry racing and smart shooting event. It is a plan, with almost no robot test results, and it relies on 2022 armor and barrel heat rules that later seasons may have changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/193719qz4fpkz5fxf05fk9.attach/哈尔滨工业大学（威海）%2BHERO%2B步兵竞速与智能射击（平衡步兵组）%2B赛季规划.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/8741) · 15 pages · HERO, Harbin Institute of Technology (Weihai) · 2022

## Key points

- Why build one: the 2022 rules swapped the balancing infantry's four small armor plates for two large ones, which eased the mechanical design, and the earlier barrel heat bonus made the robot better value.
- Three layouts were compared: a three-bar wheel-legged design like ETH's Ascento, a four-bar one like Tencent's Ollie, and plain wheels. They chose plain wheels because people and time were short and it is easier to build and maintain.
- Chassis: welded aluminum tube frame with a low center of mass and a slim V profile, so the robot can lean further on slopes and under impact. Drive motors are high-torque units rated at 18 N·m.
- Suspension uses springs, guide posts, dampers and bump stops between the frame and the motor-wheel units. The team warns that its natural frequency must be kept away from the excitation frequency to avoid self-excited oscillation.
- In-house IMU module: STM32F446RET6, ICM-42688-P and RM3100 magnetometer, sending attitude over CAN. It costs about 60 yuan, saving nearly 300 yuan per robot. A later section names the ICM20602 instead, so check which was used.
- The control board is split into an STM32F427 core board (180 MHz, soft start, hot-plug, 1 A overcurrent cutoff) and a base board changed for each robot. The supercapacitor board senses current with 2 mΩ shunts and INA240 amplifiers.
- Balance control is cascaded PID: speed loop, then angle loop, then angular rate loop, with a separate steering PID added to the output. Disturbance rejection and adapting to a shifting center of mass are only listed as future research.
- Friction wheel tip: freeze the integral term at the moment of firing. Wheel speed then recovers quickly and does not creep upward during continuous fire.
- Auto-aim gimbal tips: smooth the vision setpoint, limit its rate, and feed most (not all) of its rate into the angular rate loop. The team says this removed gimbal buzzing and reduced overshoot.
- Power rune: PnP error lies mostly in distance, so they project points along the camera ray onto the known rune plane. With a fixed camera and 200 frames, the circle fit reached millimeter-level center and radius accuracy.
- Large power rune: find the sine phase from the moment speed crosses its mean value, using acceleration direction to pick the right crossing. Then integrate the speed formula over the flight time from the current angle.
- Resources: 7 people (2 each in mechanical, embedded control and hardware, 1 in vision). Budget is 5,000 yuan mechanical, 12,000 control, 7,000 vision and 3,000 travel, against 20,000 from the school and 5,000 from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Rule analysis, layout choice, chassis and suspension |
| 4-6 | Control boards, in-house IMU, supercapacitor sensing |
| 7 | Software structure and cascaded PID balance control |
| 8-9 | Gimbal, friction wheel, auto-aim smoothing and feedforward |
| 10-11 | Armor plate detection and power rune coordinate correction |
| 11-12 | Small and large power rune prediction |
| 12-13 | Test plan and schedule |
| 13 | Staffing and team building |
| 14 | Budget and funding |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
