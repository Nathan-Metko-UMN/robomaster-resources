# Evolution (Guilin Univ. of Electronic Technology) 2022 Infantry Single-Event Season Plan

<!-- source: https://bbs.robomaster.com/article/8751 -->
<!-- section: team-admin/season-plans -->
<!-- about: Plan for a 2022 single-event infantry robot: ramp jump, power rune shooting, modular CAN FD boards, test criteria and a 26,849 RMB budget. -->

Season plan by team Evolution for one infantry robot built for the 2022 infantry speed-run and smart-shooting single event, dated December 2021. It is a plan, not a results report. Drawings were due 29 Nov 2021 and the full robot 6 Dec 2021. Rules and prices are from that season, so check current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/124808hbpmbmi4l4me4bba.attach/2022RoboMster%20%E6%AD%A5%E5%85%B5%E5%8D%95%E9%A1%B9%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8751) · 23 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Event as they read it: the robot passes points A, B, C and D, then activates the power rune. The shortest B-C path needs a ramp jump, so they rank a stable jump, a large steady supercapacitor and consistent shooting as the three keys.
- Targets: full course including the jump within 40 s, over 90% hits beyond 5 m, the whole large power rune activated with 10 small projectiles, and a first prize.
- Mechanical plan: small body to fit the narrow passage behind the rune, a low gimbal with a small turning radius to keep the center of mass down, adaptive suspension, and a GM6020 yaw motor to save space.
- Hardware is split into chassis and gimbal units, each with one power distribution board and one main controller, linked by CAN FD. The aim is one board set and one code base for nearly every robot.
- The main controller is a four-layer STM32F427 board. That chip has no native CAN FD, so an MCP2517FD converts from SPI. Power inputs have reverse-polarity, overvoltage and surge protection; signal lines have ESD protection.
- They chose the BMI088 IMU because firing shocks, above all in hero lob shots, exceeded the 16 g range of most gyro/accelerometer parts. They quote about 25 g for the BMI088.
- Rune vision: minimum-area rectangles separate the armor plate from the center R by size, and pixels between them show whether to hit. Prediction correlates samples with sine and cosine to get frequency, then arctangent for phase.
- Test criteria: the two front wheels land together, as do the two rear wheels, with no damage; no jams or barrel contact; spread within a small armor plate; the supercapacitor still works after the jump; gimbal output closely tracks its target.
- Budget is 26,849 RMB for one robot. The largest items are a Jetson NX at 6,640, a Dahua industrial camera at 2,580, a 9015 motor at 2,200, five chassis M3508 motors at 1,497 and a TB47D battery at 1,359.
- Funding goal is 10,000 RMB through the school and 20,000 RMB from sponsors. The sponsorship timeline runs from preparing materials in November 2021 to receiving funds and goods by April 2022.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Team culture and season targets |
| 6-7 | Skill goals for each group |
| 7-8 | Event analysis and priorities |
| 8-9 | Mechanical design plan |
| 9-11 | Embedded control, boards and IMU choice |
| 11 | Power rune detection and prediction |
| 12-13 | Test plan |
| 13 | Schedule |
| 13-15 | Roles and duties |
| 15-18 | Itemized budget for one robot |
| 19-20 | Funding sources and sponsorship timeline |
| 21-22 | Open-source references from other teams |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
