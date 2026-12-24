# Captain's Experience Report, DreamTeam (North China University of Technology), 2025 Season

<!-- source: https://bbs.robomaster.com/article/812995 -->
<!-- section: team-admin/project-management -->
<!-- about: A 2025 captain explains how a small team returned to RMUC after five years, with robot design mistakes, schedule, budget, management and training advice. -->

A 10-page retrospective by the 2025 captain of DreamTeam, North China University of Technology. It explains how a small, low-budget team returned to RMUC after five years away and reached the national finals, with frank notes on robot design mistakes, schedule, management and training.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d75a4f0c55cd45d793c8cabbff685d511759755202467/2025%E5%B9%B4RoboMaster%E4%BC%98%E7%A7%80%E9%98%9F%E9%95%BF%E7%BB%8F%E9%AA%8C%E5%88%86%E4%BA%AB-%E5%8C%97%E6%96%B9%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6-%E6%BD%98%E4%BD%B3%E4%BF%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/812995) · 10 pages · DreamTeam, North China University of Technology · 2025

## Key points

- Result: 11th in the RMUC southern regional, taking the last national finals slot, then out 1-3 in the top 32. The captain credits luck as well as progress; the team ranked 155th on points, lowest of those in the finals and revival rounds.
- Suggested minimum for entering RMUC: 100,000-150,000 RMB for R&D, about 150,000 RMB for travel with 20+ people, 20-25 core members, one experienced person per technical group, full advisor support, a large test area, and reliably advancing past the RMUL group stage. DreamTeam had about 15 core members.
- Hero: the catapult-style shooter on a swerve chassis failed often at the regional, with a different fault each time. A six-friction-wheel omni hero replaced it, going from assembly to match in one month. In hindsight he would choose six friction wheels, a mecanum or omni chassis and LiDAR.
- Sentry: big and small yaw axes, three friction wheels, four swerve modules and an in-house 12:1 gearbox for the 3508 motor. The gimbal was set above the 400 mm central highland barrier, giving up tunnel access; navigation turned out good enough that tunnel access would have been the better choice.
- Engineer: a six-axis arm, chosen because gantry designs did poorly in 2024. Arm kinematics had to work in simulation before any parts were machined. The team judged that only two of three were possible (two-ore storage, tunnel, spinning) and dropped spinning; some finals teams managed all three.
- Drone: 28-inch propellers gave less lift than 30-inch ones. Four used TB48S batteries hit their output limit at 13 kg, allowing only about 30 s of flight. New batteries had a slow-start problem and two burned out until the team built its own soft-start module.
- Dart: the compound bow plan was dropped because off-the-shelf bows were too wide and a member left midway. The extension-spring launcher used a stepper motor with too little torque, so at the regional it targeted only the outpost. Doubling the springs later raised dart breakage, and it underperformed at the finals.
- Reliability: a cut 6-pin armor plate cable disabled the sentry and contributed to an RMUL loss. Afterward the team tested cable protection by repeatedly shooting its robots with several hundred projectiles.
- Management: weekly meetings checked last week's tasks and set new ones, and missed work was added to the next week. Robot-type leads did not work with so few people, so the captain tracked every core member himself while group leads managed the trainees.
- Embedded training: about three weeks of self-taught C with some 20 exercises and a small game, then two to three months of STM32 using an in-house 111-page guide (GPIO to CAN, PID and chassis kinematics), then FreeRTOS and C++. The guide was not yet public.
- Post-regional slump: members left for graduation, graduate school exams and internships, so first-year students had to lead the improvements. Some others relaxed after qualifying, which he names as an important cause of the weak finals result.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Three-season results, team background, budget |
| 1-3 | Technical choices and mistakes for each robot type |
| 3-5 | Preparation timeline, September to August |
| 5-7 | Team structure and progress management |
| 7-8 | Embedded control training program |
| 8-9 | Captain's own story and why the team returned to RMUC |
| 9 | Suggested budget, staffing and skill level for entering RMUC |
| 10 | Acknowledgements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
