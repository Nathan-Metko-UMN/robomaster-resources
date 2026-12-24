# Evolution (Guilin Univ. of Electronic Technology): 2022 Engineer Ore Challenge Season Plan

<!-- source: https://bbs.robomaster.com/article/8751 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 plan for an engineer robot in the ore-collection challenge: gripper and suction options, electronics, vision, test targets and an itemized budget. -->

Season plan dated December 2021 by team Evolution of Guilin University of Electronic Technology for the 2022 single-event engineer ore-collection challenge, to be run by a group of six. It is a plan, not a build report, so the designs in it are proposals, and its ore tasks follow the 2022 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/152116j4ag54o35s0oojy3.attach/2022RoboMster%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E5%8D%95%E9%A1%B9%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8751) · 25 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Rule reading: 2022 added a tilted ore and ground ores to the falling ones. The team wants a robot that catches in the air, picks from the ground, flips ore, stores three pieces and places them precisely for exchange.
- Tilted ore has two options: a suction cup that pulls the ore straight out from the front, or a gripper that rolls to grab opposite faces or edges. Suction looks better to them if the seal proves stable; no final choice is recorded.
- Air catch: two ores must be caught within about 5 s, so the gripper needs fast sideways travel. They plan a motor on linear rails first, then a faster air cylinder once it works. Longer gripper plates are the fallback for missed ore.
- Ground ore: they rejected swallowing the ore into the body because it takes too much space, and prefer a second gripper aligned with help from vision. Ore flipping uses two sets of motor-driven shafts wrapped in elastic tape.
- Main controller: STM32F427 plus an MCP2517FD SPI-to-CAN FD chip, chosen because an STM32H7 cost more and had more capability than they needed. The IMU is a BMI088, picked for its wide measuring range (the plan states 25 g) so that data stays stable in collisions.
- Sensors and pneumatics: a WXY15M draw-wire sensor (0.02% full scale) for closed-loop lift height, an E3F-DS30C4 photoelectric sensor (6 to 50 cm), SY3120 solenoid valves and magnetically coupled air cylinders.
- Vision plan: OpenCV color threshold for the yellow gold ore, contour and bounding box, then alignment under the ore. The grab is timed from the indicator light change plus the calculated fall time.
- Test targets: lift to about 800 mm within 1 s without jamming, drive with a 60 kg load, and keep the aluminum frame sound after simulated collisions. Ore must not shift noticeably in the gripper.
- Budget lines include four M3508 motors with C620 ESCs for the chassis, 6,640 yuan for a Jetson NX, 2,580 yuan for an industrial camera, and 16,000 yuan for travel and lodging across the regional and finals.
- Funding goal is 10,000 yuan from the school and 20,000 yuan from sponsors, with sponsor work staged from November 2021 to March 2022. Schedule: drawings by Dec 15, full robot by Dec 20, vision tuned by Jan 30 (the January dates are printed as 2021, probably a typo for 2022).

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and main technical ideas |
| 4 | Mechanical options for tilted, falling and ground ore |
| 5-8 | Electronics layout, board choices, sensors and pneumatics |
| 9-10 | Control software and ore vision approach |
| 10-12 | Test plan and pass criteria |
| 12 | Schedule |
| 12-15 | Team roles and staffing |
| 16-20 | Itemized budget by mechanism, plus travel |
| 21-22 | Funding and sponsorship plan |
| 22-24 | References and lessons from other teams' open-source work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
