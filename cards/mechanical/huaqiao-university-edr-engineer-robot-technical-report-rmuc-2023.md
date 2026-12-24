# Huaqiao University EDR Engineer Robot Technical Report, RMUC 2023

<!-- source: https://bbs.robomaster.com/article/9379 -->
<!-- section: mechanical/engineer -->
<!-- about: Huaqiao University EDR's 2023 engineer robot report: suction pickup, belt-driven two-stage lift, rack-driven extension, firmware and an honest review of missed goals. -->

Technical report by team EDR of Huaqiao University on its 2023 University Championship engineer robot: mechanics, wiring, firmware and a frank season review. Dated July 2023 and designed around that season's ore exchange and resource island rules, so check the current rules before copying dimensions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202307/16/181158jaamv9ceu3pjca9n.attach/%E5%8D%8E%E4%BE%A8%E5%A4%A7%E5%AD%A6EDR%E6%88%98%E9%98%9FRoboMaster%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B2023%E8%B5%9B%E5%AD%A3%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9379) · 29 pages · EDR, Huaqiao University · 2023

## Key points

- Robot summary: 23 kg, 590 x 590 x 580 mm folded and 1140 x 590 x 983 mm extended. It has lift, forward extension, pitch, yaw and roll, on an independently sprung four-wheel mecanum chassis.
- The wrist mixes motors and servos to keep the end light: M3508 and GM6020 were too heavy, and a direct-drive M2006 too weak to turn the ore. Pitch runs through a spare M3508 gearbox output shaft, yaw and roll use high-torque servos.
- The lift is a two-stage design adapted from Xi'an Jiaotong University, with an open-ended timing belt replacing the chain to cut weight, cost and shock. Two M3508 motors move the suction cup from 65 mm to 983 mm; other pages give the maximum as 989 mm or 1138 mm.
- The design section describes a one-motor, single-stage rack-and-pinion extension that pushes both sides of the frame. The rack is 550 mm and travel 557 mm, against 500 mm to the island center line. The season review instead calls it two-stage, with over 600 mm of reach.
- Ore is held by suction from one 24 V brushed vacuum pump (40 L/min, -0.09 MPa) with a 24 V vacuum valve, so the pump need not cycle between picks. Both switch through one two-channel relay.
- The pump draws 42 W, so the team fitted two batteries, one for the chassis and one for the lift and extension. They report run time rising to about 40 minutes.
- Lift control adds a position loop from integrated encoder counts to the speed loop, zeroed by microswitches, to keep left and right motors level. Key-driven chassis commands are ramped to stop wheel slip.
- An on-robot OLED menu built on LVGL tunes PID values and motor CAN IDs, saved to flash or to JSON on an SD card, so robots can share one program without reflashing. The custom controller is a low-cost wired PS2 gamepad with an STM32F103C8T6 converting the protocol.
- Match result: silver ore pickup and level 3 exchange were reliable, but level 4 exchange and catching falling gold ore were not achieved in matches. The part behind the pitch axis was too long, so the cup could not reach the ore within the 500 mm limit.
- Lift gears skipped teeth because a printed part between slider and frame had too much play. A spacing brace at the top reduced this but did not cure it at that stage; the review credits eight sets of rails and sliders with preventing it.
- Admitted mistakes: drawings finished late, little tuning and operator practice time, wrong gyroscope use that made the gripper spin wildly in a match, and inspection problems from not reading the build manual and rules closely.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | 2023 rule changes, goals and review of other teams' engineers |
| 5-7 | Function list and core parameters |
| 7-12 | Overall layout and suction wrist |
| 12-14 | Lift and forward extension |
| 15-16 | Chassis, manufacturing choices, sensors and wiring |
| 17 | Load analysis of the wheel coupling |
| 18-19 | Power distribution boards and custom controller |
| 20-23 | Firmware structure and tuning menu |
| 24-25 | Chassis ramp and lift position loop |
| 25-26 | Tests, versions and problem log |
| 27-28 | Match performance, missed goals and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
