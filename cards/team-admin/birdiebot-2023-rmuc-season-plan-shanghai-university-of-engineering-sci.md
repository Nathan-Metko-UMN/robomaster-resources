# Birdiebot 2023 RMUC Season Plan (Shanghai University of Engineering Science)

<!-- source: https://bbs.robomaster.com/article/9204 -->
<!-- section: team-admin/season-plans -->
<!-- about: Birdiebot's 108-page RMUC 2023 season plan, with robot designs, budgets, schedules, recruit training and team rules. -->

108-page RMUC 2023 season plan by team Birdiebot, dated December 2022. It covers rule analysis, a plan for each robot, training, inventory, publicity and team rules. It is a plan, not test results, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/14/210004u7zun3qn71k1nueo.attach/%E4%B8%8A%E6%B5%B7%E5%B7%A5%E7%A8%8B%E6%8A%80%E6%9C%AF%E5%A4%A7%E5%AD%A6%20%E6%9C%A8%E9%B8%A2Birdiebot%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9204) · 108 pages · Birdiebot, Shanghai University of Engineering Science · 2023

## Key points

- Goal: qualify for the national finals again and reach the top 16. The three technical milestones are balancing infantry chassis control, a new supercapacitor and power control version, and 3D SLAM mapping for the new ground sentry.
- Balancing infantry: wheel-legged, with a five-bar parallel leg so equal motor angles lift the body straight up and unload the joint motors. Parts are 4 Unitree A1 and 2 MF9025 motors, plus anti-tip parts. Chassis budget is 14,000 (presumably RMB) and 12 weeks, against 6,000 and 2 weeks for mecanum.
- Swerve infantry was kept out of 2022 matches because bumpy road caused large chassis power swings. With less bumpy road in 2023, the team considered replacing mecanum infantry with swerve.
- Supercapacitor: move from battery and capacitor in series with a buck converter to a parallel buck-boost layout. The aim is to use the energy left at low capacitor voltage and to cut size and heat.
- Sentry: two barrels on one gimbal, fed from above and below, to use its high barrel heat limit. The base is a plain mecanum chassis for early data collection. Navigation uses ROS 2 Nav2 with fisheye camera odometry and a depth camera.
- Engineer: a pneumatic suction-cup mechanism with two-stage lift and three-stage extension catches falling ore. A six-axis arm with a gripper does the ore exchange. A camera reads the light bars on the exchange slot to find its pose for automatic alignment.
- Dart: friction wheels on 3508 motors squeeze the dart along a UPE rail. The front body is glass-filled nylon for stiffness. The rear and tail are one TPU piece, because rigid one-piece tails crack under the wheels and split tails are hard to assemble.
- Vision data rig: two motorized 2-axis ends, one with an armor plate and one with a camera, log their angles so armor plate images are labeled automatically. The reason given is that their open-source Bubble framework, mostly classical vision, still gave false detections in complex scenes.
- Training: about 8-10 senior members train nearly 100 recruits, with five lectures per technical group plus hands-on sessions. Promotion needs over 60 points: 65% final project, 30% weekly and study reports, 5% management view.
- Money control: purchases above 500 need a signed request and review. After costly failed designs in 2022, the lead of any failed project must write a loss report on the causes, which is also used to warn newer members.
- Admitted problems: many experienced sentry members left, custom UI elements froze or did not all appear in 2022, robot-to-robot communication was not finished in 2022, and nobody in embedded control had written a PC debugging program before.

## Where to look

| Pages | Topic |
|---|---|
| 9-10 | Season goals |
| 14-18 | 2023 rule and field change analysis |
| 18-25 | Infantry and balancing infantry |
| 25-30 | Sentry |
| 30-35 | Hero |
| 35-39 | Engineer |
| 39-43 | Dart system |
| 43-46 | Radar station |
| 46-50 | Drone |
| 50-53 | Vision data collection rig |
| 53-54 | Operator UI, debugging program, custom controller |
| 54-58 | Existing and planned technology by group |
| 59-68 | Team structure, recruiting, training |
| 69-79 | Inventory, tools, people, spaces |
| 89-99 | Budget, publicity, sponsorship |
| 100-108 | Reviews, meetings, promotion, finance rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
