# South China Normal University PIONEER: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9558 -->
<!-- section: team-admin/season-plans -->
<!-- about: PIONEER's 2024 RMUC season plan: faults and fixes for each robot, dart wing research, training schedules, and budget against actual spending. -->

102-page season plan by team PIONEER of South China Normal University, dated December 2023, for RMUC 2024. It covers every robot, team structure, recruiting, training, budget and sponsorship. It relies on the first version of the 2024 rules, and later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/124948u9t6emxy5z7yiltc.attach/华南师范大学%2BPIONEER%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9558) · 102 pages · PIONEER, South China Normal University · 2024

## Key points

- Last season's spending was 112,464 yuan against a budget of 58,670. Shared parts were worst: 42,554 against 14,135, from worn-out motors and servos, burnt controller boards and broken lenses. The 2024 plan totals 81,331 yuan, about 68% of available funds, to leave room for overruns.
- Infantry faults are listed with causes and fixes: projectiles scraping the barrel because the speed module was loosely fixed, mecanum robots drifting because the center of mass was off-center, 1.5 mm polycarbonate guards breaking, and RFID misreads blamed on nearby conductors or high current.
- Only 400 17 mm projectiles can be resupplied per match (1,500 before), so the infantry moves from top feed to a mid-height feed holding 500. A lower, narrower body is planned to fit the new tunnel, and the balancing infantry would lie down to pass.
- The hero gets a second friction wheel stage to steady muzzle speed and center the projectile, with a fallback to one stage if tests show little gain. Pitch moves to a timing belt drive, and tilted dampers replace the horizontal ones that struggled on bumpy road.
- The engineer drops its servo arm, which lacked degrees of freedom and collided with itself. The plan is a gold-ore arm reaching 300 mm past the chassis, a 5-axis arm for silver ore and exchange, a lift from about 330 to 1100 mm, and constant-force springs to unload the lift motors.
- The sentry plan has a chassis that accepts swerve or omni wheels, near 600 mm in diameter, center ammo feed, cam gravity compensation on pitch and a 12-wire slip ring. Two computers split auto-aim and navigation, using a Livox MID360 with FAST_LIO2.
- Darts hit the outpost well in practice, but aiming took too long for matches. Fixes: crossed roller bearings on yaw, bearing-guided side limits, and a laser rangefinder whose distance sets friction wheel speed through a curve fitted to test shots.
- Dart airframe research treats the dart as a micro air vehicle with a 150 mm span, under 100 g and an aspect ratio near 1. The team picked an inverse Zimmerman wing and the thin MVA-123 airfoil (5.30% thick, 6.55% camber). The guided dart project was shelved because other robots ran late.
- The team had no radar station last season. The plan uses two cameras with stereo vision to locate enemy robots, and a two-stage YOLOv5 network run with OpenVINO to find robots and then read their numbers. It would warn operators of ramp jumps, nearby enemies and enemies at the power rune.
- The team admits it put much time into a drone that never flew, citing poor allocation of people, weight and balance problems and a badly chosen flight controller. The new plan is a smaller, lighter quadcopter with a better controller.
- A third of trainees quit within a month of returning to campus and only 3 became full members, so an autumn camp with trial tasks now leads into dated weekly lessons. Technical and robot leads had conflicting duties, so a temporary lead from the group driving each phase now reports to the project manager.

## Where to look

| Pages | Topic |
|---|---|
| 7-11 | Goals, and last season's problems by technical group |
| 12-14 | Lessons from last season |
| 15-16 | Reading of the 2024 rule changes |
| 17-24 | Infantry: faults, plan, schedule |
| 24-27 | Hero |
| 27-30 | Engineer |
| 30-33 | Sentry |
| 33-35 | Drone |
| 35-41 | Dart system |
| 41-43 | Radar station |
| 43-44 | Operator warnings and custom controller |
| 44-50 | Simulation, gearbox and dart wing research |
| 51-60 | Team structure and job descriptions |
| 60-74 | Recruiting camp and training schedules |
| 75-90 | Spending, inventory, tools, budget, risks |
| 91-101 | Publicity and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
