# Stellaris (Guilin University of Technology) 2022 Dart Season Plan, RMUT Single Event

<!-- source: https://bbs.robomaster.com/article/8752 -->
<!-- section: mechanical/dart -->
<!-- about: 2022 dart season plan from Stellaris: why they left rubber bands for friction wheels, plus dart design, electronics, test plan and a parts budget. -->

Season plan dated December 2021 by team Stellaris of Guilin University of Technology for the 2022 dart target single event. It covers the dart, launcher, electronics, control, tests, schedule and budget. It is a plan, not a build report, and its 2022 rules are old: check current dart rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/193925scgwy9g7mzc5w64c.attach/%E6%A1%82%E6%9E%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20stellaris%E6%88%98%E9%98%9F%20%E9%AB%98%E6%A0%A1%E5%8D%95%E9%A1%B9%E8%B5%9B%E2%80%94%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8752) · 18 pages · Stellaris, Guilin University of Technology · 2022

## Key points

- The team drops last season's rubber-band launcher. They report very poor results: heavy recoil, danger when stretched, no fine adjustment because the bands were tied on, and landing data that had to be measured again after each band change.
- The new launcher uses two pairs of friction wheels (4 wheels, 4 hobby 40A ESCs) that speed the dart up in stages. Range is tuned through motor speed, which the team already knows from its other robots.
- Dart body: as long as the new rules allow, with four fins all angled one way so the dart spins in flight. The center of mass sits toward the front because the detection module in the nose must hit the armor plate.
- Loading: a motor drives a multi-bar linkage that pushes darts one by one into the friction wheels. The goal is to fire all four darts while the dart gate is open, without shifting the landing point.
- Aiming: a 2006 motor for pitch and a 6623 for yaw, run by cascaded PID on encoder or gyro feedback. The parts budget does not match: it lists 3510 and 3508 motors, a rubber-band hook and an air cylinder, but no friction wheels. Do not use it as a parts list for this design.
- Electronics: an STM32F427 main controller, two power distribution boards and a DR16 receiver. A self-designed ESC is planned with STM32G474, DRV8301 driver and IRF7480 MOSFETs.
- In-flight correction is an idea taken from other teams' open-source work: a momentum wheel, a gyro and an STM32F401 with cascaded PID. The cited hanging test gave angle changes of 50 degrees in pitch and 80 degrees in yaw.
- Test plan: change one variable at a time (wheel speed, launch pitch, wheel gap, dart shape, weight and center of mass) with hand loading first. Then add the loader and shoot at mock outpost and base targets.
- Budget: 7,532 yuan for one launcher with four darts, against 14,000 yuan of planned funding: 9,000 from the school and 5,000 from sponsors. They expect many broken printed darts and plan soft flooring for landings.
- The dart group is only three people: one mechanical, one embedded control and one advisor. The team says it lost many experienced members, so each robot type gets a fixed small group with one or two veterans as advisors.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and problems with the rubber-band launcher |
| 4 | Dart body, friction wheel launcher, loader and launcher frame |
| 4-6 | Electronics list, block diagram and boards |
| 6-8 | Control software, PID and Kalman filter |
| 8-9 | Mechanical and control test plans |
| 9-10 | Schedule, October 2021 to the June 2022 regional |
| 10-12 | Team roles and structure |
| 12-13 | Cost drivers and self-designed ESC parts |
| 13-16 | Parts budget |
| 16 | Funding plan |
| 17 | Reference links and what the team learned from them |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
