# Navigator (BNU-HKBU United International College) RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9557 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-year RMUC team's 2024 season plan with rule analysis, low-risk robot design choices, build schedules, staffing and sponsorship lessons. -->

Public season plan, dated December 2023, from Navigator, a one-year-old team of 33 preparing its first RMUC (2024). It covers rule analysis, plans for every robot, staffing, resources and sponsorship. These are plans, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/103107mfzcb7r7cm8655y5.attach/%E5%8C%97%E4%BA%AC%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6-%E9%A6%99%E6%B8%AF%E6%B5%B8%E4%BC%9A%E5%A4%A7%E5%AD%A6%E8%81%94%E5%90%88%E5%9B%BD%E9%99%85%E5%AD%A6%E9%99%A2%20Navigator%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3%20%E5%85%AC%E5%BC%80%E7%89%88%E6%9C%AC.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/9557) · 54 pages · Navigator, BNU-HKBU United International College (UIC) · 2024

## Key points

- Goals come in two levels: reach the regional knockout stage and earn a place in the revival round, or at minimum qualify for RMUC. The year before, the team built one infantry, modified from the official robot, and entered only the RMUL infantry event.
- The school has no mechanical engineering major, so the team plays to its computer science strength: simple, proven mechanisms combined with stable embedded control and accurate vision. Some mechanical members bring FRC/VEX experience.
- Balancing infantry is ruled out for lack of time and money; only a mini wheel-legged model is planned for study. One infantry uses bottom feed to stay low enough for the new tunnel, the other a safer top feed based on Shanghai Jiao Tong University's design.
- Infantry, hero and engineer share an in-house chassis with embedded mecanum wheel modules, which frees internal space. Common interfaces are meant to let chassis frames and function modules swap between robots.
- The hero targets 50 large projectiles fired without a jam. It uses bottom feed because that ammo mass on the gimbal would hurt stability. A dedicated lob shot hero was judged beyond the team's design ability.
- The engineer plan is a five-axis suction cup arm with 6020 motors driving three key joints directly. The gripper should swap out within five minutes. Arm kinematics will be tried both on the STM32 (Eigen) and on a mini PC over USB-CDC, weighing CPU load against delay.
- The sentry gets a swerve chassis to use its high early power limit and to give better wheel odometry for navigation. If the mini PC crashes, embedded control must still spin the robot defensively and drive it home.
- The drone plan targets 500 projectiles within a 15 kg limit, a CUAV V6 flight controller and millimeter-wave radar for height hold. Snail friction wheel motors need steady voltage, so a 24 V, 30 A regulator is planned.
- Auto-aim plan: classical light-bar matching, a small CNN for armor numbers, PnP, then a second-order Kalman filter with delay and gravity compensation. Navigation pairs EKF-ICP localization with move_base (A*) and a decision tree.
- Last season cost 30,013.60 yuan. The team blames outsourced plate and aluminum machining for extra cost and shipping delays, and loose financial tracking for duplicate purchases. The 2024 budget figures are blanked out.
- Trade shows gave 30+ interested companies, but very few turned into sponsors, so the target is only 2 to 5. Sponsors are sorted by what they give: cash, products or technical advice.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Team status, goals and progress tracking |
| 10-13 | Last season's review and 2024 rule analysis |
| 14-17 | Infantry plan and schedule |
| 17-19 | Hero plan and schedule |
| 20-21 | Engineer plan and arm control options |
| 21-24 | Sentry plan, swerve chassis and fallback behavior |
| 24-25 | Drone requirements and equipment choices |
| 26-27 | Dart system plan |
| 27-28 | Radar station, operator interface and navigation |
| 28-31 | Shared technology: chassis, code framework, auto-aim, path planning |
| 32-41 | Team structure, roles and requirements |
| 42-46 | Resources, budget layout and feasibility |
| 47-48 | Publicity plan |
| 48-53 | Sponsorship plan and supplier contacts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
