# Tianjin University Beiyang Jijia: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9210 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tianjin University's RMUC 2023 season plan, with design choices for every robot, training schedules, cost limits and purchasing rules. -->

A 53-page season plan for RMUC 2023, published in December 2022 by the Tianjin University team. It covers goals, plans for every robot, training, budget, sponsorship and team rules. It is a plan, not a results report, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/093242baziazupduoueozo.attach/%E5%A4%A9%E6%B4%A5%E5%A4%A7%E5%AD%A6%20%E5%8C%97%E6%B4%8B%E6%9C%BA%E7%94%B2%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9210) · 53 pages · Beiyang Jijia, Tianjin University · 2023

## Key points

- Goals: a national second prize is the floor, reaching national finals is the basic target, and top 16 is the hope. In 2022 the team placed 11th in the Central regional. The engineer and sentry get the most R&D effort because the 2023 rules changed them most.
- Infantry: move from side to bottom ammo feed to cut rotating inertia and free the pitch axis, run the feed chain through the yaw motor center, and add double barrels fed by a double-helix feeder. Gimbal targets are response within 100 ms and overshoot within 5%.
- Infantry faults they admit: broken wheel-module dampers, abnormal vibration, power units dropping out from CAN bus problems, muzzle speed shifting as friction wheels overheat, and supercapacitor MOSFET gate voltage oscillating above 5 A.
- Sentry: omni wheels, two independent shooters, an 800-round magazine, 1-2 2D LiDARs, one industrial camera and two TX2 computers, one for auto-aim and one for navigation. To save money it reuses the 2022 infantry chassis, which leaves little room for the magazine and sensors.
- Hero: aims for lob shots at 9 m (outpost) and 20 m (base). Plans include a center ammo feed with a snake-like jointed path that keeps its length as the gimbal pitches, spring and damper gravity compensation, extra pitch reduction, and ADRC in place of PID.
- Engineer: a 6-axis arm aimed at fast level-4 ore exchange, storage for up to 4 ores, and a depth camera with error under 1 cm. The chassis gets a suspension lock so the arm base does not shift while it moves. A custom controller is the backup if automatic grabbing fails.
- Dart launcher: friction-wheel drive, lead-screw pitch, geared yaw, and a revolver-style changer for four darts. The team warns that friction wheels disturb the trajectory and that it lacks dart body data. Drone: the operator aims by hand, with no vision, partly to save money. The shooter target is 30 Hz without jams.
- Radar station: one LiDAR plus one camera, jointly calibrated with open-source ROS tools. YOLO finds armor plates and the matching point cloud gives position. Few embedded members knew Ubuntu or ROS, which they list as a difficulty for both radar and sentry.
- Past setbacks: 2021 auto-aim worked only on a test robot, 2022 infantry auto-aim worked at the regional but the power rune was not reliably activated, and the first balancing infantry missed the regional because stability testing was unfinished.
- Training: mechanical recruits take a roughly 2-month camp from CAD basics to lightweight design, with short quizzes and design tasks. First-year embedded recruits do C++ first, then daily STM32 labs from GPIO to CAN, FreeRTOS and PID. Second-years get one-on-one coaching.
- Budget control: each robot group must stay under 140% of the final robot's cost by the mid-term review and under 210% in total by the complete-form review. The university gives over 100,000 yuan a year, and four sponsors added over 30,000 yuan in the previous season.
- Purchasing: after lost and missed invoices, they moved from chat apps to Feishu approvals. The project manager approves the need, the captain approves payment from team funds, and the buyer must start the reimbursement claim within one month of receiving the invoice.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Season goals and main R&D priorities |
| 10 | Team's reading of the 2023 rule changes |
| 11-15 | Infantry: needs, design changes, schedule, known faults |
| 15-17 | Sentry: sensors, computers, difficulties, schedule |
| 18-21 | Hero: lob shot needs, design choices, schedule |
| 22-25 | Engineer: 6-axis arm, chassis lock, ore storage, vision |
| 25-28 | Dart and dart launcher |
| 28-29 | Radar station |
| 29-31 | Drone, and custom controller for sentry commands |
| 31-32 | Technology status: auto-aim, ROS, balancing infantry, arm |
| 32-34 | Team structure, roles and headcount |
| 35-41 | Recruiting and week-by-week training plans |
| 42-44 | Resources, software tools, funding and cost limits |
| 45-48 | Publicity calendar and sponsor benefits |
| 49-52 | Decision process, purchasing rules and lab safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
