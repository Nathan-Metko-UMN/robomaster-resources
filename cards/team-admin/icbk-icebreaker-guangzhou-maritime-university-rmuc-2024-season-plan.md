# ICBK Icebreaker (Guangzhou Maritime University) RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9560 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-time RMUC team's 2024 season plan, with robot designs, admitted mistakes, test pass marks, an 89,000 yuan budget and staffing risks. -->

Season plan by the ICBK (ICeBreaKer) team of Guangzhou Maritime University, dated December 2023, for its first University Championship attempt. It covers all robots, staffing, budget and publicity. It relies on RMUC 2024 rules, which later seasons changed. Most robot content is plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/135842cqaktphdpwudeedk.attach/%E5%B9%BF%E5%B7%9E%E8%88%AA%E6%B5%B7%E5%AD%A6%E9%99%A2ICBK%E7%A0%B4%E5%86%B0%E8%88%B9%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9560) · 145 pages · ICBK Icebreaker (ICeBreaKer), Guangzhou Maritime University · 2024

## Key points

- Infantry for the 2024 tunnel (550 x 450 mm opening): third chassis version, target width 500 mm and height under 450 mm. Mecanum wheels and motors sit inside a stacked aluminum tube frame, which saves space and protects the motors.
- The first omni-wheel chassis (September 2023) could not climb slopes or ramp jump. Vehicle weight on the dampers was ignored, so clearance was about 50 mm, not 70 mm. The planned self-made wheel holds rollers between two 3 mm carbon fiber plates. The top-fed gimbal fed 150 projectiles in a row without a jam.
- The 2023 hero was too big and heavy to ramp jump, and its electric push-rod hard stop gave about 2 s between shots. The 2024 plan is a bottom-fed gooseneck path, friction wheels, a linkage-driven pitch axis and left-right linked suspension.
- A pneumatic hero was postponed: the air tank competes for space with center feed, and refilling the cylinder adds a delay between shots. Hero pass marks: 10 m spread inside a small armor plate, 15 of 20 lob shots on target, 3 ramp jumps in a row.
- Engineer: gantry lift plus a small 3-axis arm with suction cup, chosen over a large arm. A stepper-driven screw adds a 30-50 mm lift to clear the block inside the semi-closed ore slots. The team goal is level 4 ore exchange; the engineer section asks for level 3 or above.
- Sentry targets: 500 projectiles on board, about 20 kg, and 7 m spread inside a small armor plate. The navigation plan uses wheel odometry, IMU and LiDAR, EKF or AMCL localization, A* global planning, TEB local planning and a decision tree.
- Dart launcher: single-stage 100 mm friction wheels, a 4-dart turntable and a 6020 yaw axis limited to 15 degrees each way. Darts are printed in TPU 95A with 1 mm fiberglass or carbon strips, so TPU dust does not coat the wheels and slow them.
- Self-made power distribution board: seven XT30 sockets and eight CAN ports, because the official center board has only five XT30. Four upright CAN sockets make ESC plugs easier to reach. The supercapacitor work starts from another team's open-source buck-boost design.
- Embedded lessons from 2023: PID tuning was slow because the team lacked control theory and did not use a serial plotting tool early. Reused official infantry code had outdated referee system parsing and weak power control, and too little time was left for tuning.
- Budget table states 89,000 yuan, though its rows add up to 89,300: two infantry 20,000, hero 13,000, engineer 13,000, sentry 12,000, drone 5,000, dart 3,000, travel 20,000, publicity 300, other 3,000. Four advisors gave 75,000 from research funds; travel money depends on qualifying for a regional.
- People risk: three embedded and two mechanical recruits left after a summer contest, which weakened knowledge handover. The response is teaching groups of 3 or 4 per senior member and at least 2 hours in the lab each day.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Goals, reasons for them, and 2023 hero problems |
| 9-13 | 2023 infantry chassis review, suspension types, SolidWorks checklist |
| 13-20 | Mechanical plans by module and robot |
| 20-21 | Embedded problems and vision goals |
| 22-26 | Team's reading of the 2024 rules |
| 27-46 | Tunnel and omni-wheel infantry: design, schedule, tests |
| 46-63 | Hero: design, difficulties, tests, parts, schedule |
| 63-74 | Engineer: gantry, arm, budget, deadlines |
| 74-94 | Sentry: rules, design, navigation plan, schedule |
| 95-100 | Drone: frame, power system, safety |
| 100-108 | Dart and dart launcher |
| 109-111 | Radar station and custom controller |
| 111-117 | Boards, supercapacitor, future technology |
| 118-126 | Team structure and role requirements |
| 126-135 | Resources, budget, risks |
| 135-144 | Publicity and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
