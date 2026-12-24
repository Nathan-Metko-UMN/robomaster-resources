# Central South University FYT: 2023 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9214 -->
<!-- section: team-admin/season-plans -->
<!-- about: Central South University FYT's full 2023 RMUC season plan, with robot targets, dart lessons, training, budget and member scoring. -->

61-page season plan by team FYT of Central South University, dated December 2022, for RMUC 2023. It covers every robot type, training, budget and team rules. It is a plan, not test results, and its reading of the 2023 rules is out of date for later seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/173714qnq2626b8qifiqz5.attach/中南大学%2BFYT%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9214) · 61 pages · FYT, Central South University (Changsha, Hunan) · 2023

## Key points

- Goals: at least top 8 at the regional and top 16 nationally, with national top 8 as the stretch goal. The team first qualified for the national finals in 2022, but that event was cancelled because of the pandemic.
- Infantry: wheel-legged balancing robot is the main project, beside an improved mecanum version. Targets are 15 kg, 4.8 m/s, a 17 degree slope on 60 W, and a 180 mm spread circle at 12 m.
- Sentry: keeps mecanum wheels because the design is mature and leaves time for iteration. The gimbal feeds ammo half from below, with a directly driven 6020 yaw motor and a rear-mounted 6020 driving pitch through a parallelogram linkage.
- Sentry software: Ubuntu with ROS talks to an RTOS controller over UART at 115200 baud, one 7-byte frame every 10 ms. The minimum goal is moving and firing autonomously between two points; the top goal is roaming its own half.
- Hero: two robots are planned. A side-fed one should cure jams and double shots blamed on a flawed muzzle slider and a feed path that changes shape; its muzzle speed target is 15.8 +/- 0.2 m/s. Budget is about 19,000 yuan.
- Lob-shot hero: rubber-band launch modeled on Shenzhen University, chosen over friction wheels (speed not precise enough) and air (leak risk). Lead screws aim the gimbal because they are precise and self-lock. Budget is about 22,000 yuan.
- Engineer: suction cups with an added roll axis, a double-stroke rack-and-pinion side shift, and a lifting store for 4 ores. Targets are 33 kg, 10 s per ore pickup and level 3 exchange; level 4 is listed as a hard problem.
- Dart mistakes admitted from 2022: launcher too big to aim at both targets once yaw was limited, frame not stiff enough, no knowledge that darts need a power cycle at inspection to change color, and launcher power not wired to the power management module's MINI PC port as it should have been.
- Dart fixes: slewing-ring yaw, twin-slide pitch, an aluminum profile base, a three-way centering clamp before the friction wheels, and a microswitch on the dart's step-down board so it can be power cycled quickly.
- Drone: the old six-rotor was near the 15 kg limit and flew too briefly, so a four-rotor with Hobbywing X6 motors and six TB48S batteries replaces it. A 9-claw feeder reached 25 rounds/s without jams; the need is 500 rounds in 25 s.
- Radar: two or more stitched cameras, YOLOv5 detection and automatic calibration, with camera layouts tested in a Blender copy of the field. It will only separate red from blue, plus the engineer by shape, because armor numbers are too hard to read in wide-view images.
- Money: a season costs somewhat over 100,000 yuan. Expected income is 30,000-50,000 from sponsors and about 80,000 from university innovation grants, plus college support. The sponsorship target is over 120,000 in total value.
- Registered members (35 plus 5 advisors) are picked at three checkpoints: weekly reports 30%, project results 40%, lab conduct 10%, and a vote by robot leads 20%. A fourth absence request or fourth late arrival in a term means removal.
- Workshop rules: every motor is numbered and logged, the captain controls motors, ESCs and referee system parts, wrenches are labeled per robot group, and if a group loses a tool its mechanical members split the cost of a new one.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Team history, season goals and priorities |
| 11-12 | 2023 rule changes and what they mean for each robot |
| 12-15 | Infantry: targets, schedule and staffing |
| 15-18 | Sentry: gimbal, chassis, software layout and UART frame |
| 19-24 | Hero: side-fed and lob-shot versions, targets, budgets, code comment rules |
| 24-27 | Engineer: ore pickup, exchange, targets and schedule |
| 27-30 | Dart and launcher: 2022 faults and redesign |
| 30-31 | Drone: four-rotor redesign, propeller guards and feeder |
| 32-34 | Radar station, operator displays and technical priorities |
| 35-38 | Team structure and role descriptions |
| 38-39 | Recruiting plan and lessons from past years |
| 39-44 | Training plans for mechanical, embedded, hardware and vision groups |
| 45-51 | Resources, tools, cost control, publicity and sponsorship |
| 52-56 | Weekly reports, lab space, tool, parts and spending rules |
| 57-60 | Member duties, meetings, attendance and scoring for registered members |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
