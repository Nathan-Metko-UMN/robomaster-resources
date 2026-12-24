# COD Team (Univ. of Science and Technology Liaoning) RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9559 -->
<!-- section: team-admin/season-plans -->
<!-- about: COD's RMUC 2024 season plan with rule analysis, plans for every robot, a 51,000 yuan budget, and frank lessons from 2023. -->

Season plan by team COD of University of Science and Technology Liaoning for RMUC 2024, dated December 2023. It covers rule analysis, plans per robot, team structure, budget, publicity and sponsorship. These are plans, not test results, and they are based on the 2024 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/125914cz331eaqxlxsrsel.attach/%E8%BE%BD%E5%AE%81%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%20COD%E6%88%98%E9%98%9F%20RoboMaster%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9559) · 66 pages · COD, University of Science and Technology Liaoning · 2024

## Key points

- Small-team context: 35 members, eight robot groups. After years without leaving the group stage and a 2019 break, COD advanced from its regional group for the first time in 2023 and reached the national finals. The 2024 goal was regional top 8 and national top 16.
- Budget is 51,000 yuan, excluding parts already owned: travel 20,000; engineer, sentry and hardware 5,000 each; hero and drone 4,000 each; infantry and operations 3,000 each; dart and radar station 1,000 each.
- Project tracking failed in 2023: frequent task updates and weekly reports wore members out before the regional, and they began ignoring the system. Stage-based tracking worked better, so 2024 uses that in Feishu with OKRs and KPIs.
- Admitted causes of 2023 overspending: new designers wasting plate stock, old machining equipment, drone redesigns after skipped early tests and lost data, a sentry plan change, and aging or misused official modules.
- Power limit plan: replace the old method, which cut the wheel speed PID output based on the energy buffer and wasted usable power, with a motor power model that computes the torque for a chosen power at the current speed.
- Infantry targets: 7 m spread within one small armor plate, over 20 Hz fire rate without jams, auto-aim lock within 5 m, and magazine capacity raised to 800 projectiles. Larger magazines answer the cut in resupplied projectiles from 1,500 to 400.
- The balancing infantry uses wheel-legged active suspension, a five-bar leg linkage and LQR balance control. The team had no wheel-legged mechanical design of its own yet and planned to learn from open-source robots.
- Hero plan: a three-friction-wheel shooter aiming for 8 m spread within one small armor plate, a smaller frame, a folding magazine lid that stays shut on ramp jump landings, and feedforward to stop wheel slip on slopes.
- Engineer plan: a SCARA-style arm with two yaw joints replacing the old lateral slide, one large suction cup instead of two, storage for at least two ores, and a custom controller. Force control is planned because the enclosed large resource island needs more precision.
- Sentry plan: LiDAR, IMU and wheel odometry fused with an extended Kalman filter, ICP localization and ROS 2 Navigation. Reason: each operator intervention now costs 50 coins. A move from one dual-barrel gimbal to two gimbals was under consideration.
- Dart launcher: pitch is fixed and only yaw adjusts, because friction wheel speed already sets range and a pitch axis added error. Dart bodies are printed in TPU for reuse, and a long-focus camera helps initial aiming.
- The 2023 in-house buck-boost supercapacitor board never ran in matches because of sampling circuit problems. Other admitted faults: unexplained auto-aim dropouts, a camera with too little dynamic range, and too little full-robot testing.

## Where to look

| Pages | Topic |
|---|---|
| 8-11 | Team history, goals per technical group, goal tracking |
| 12-13 | Problems and lessons from the 2023 season |
| 13-17 | Analysis of 2024 rule changes |
| 17-20 | Infantry plan |
| 20-23 | Balancing infantry plan |
| 23-28 | Hero plan |
| 28-30 | Engineer plan |
| 31-34 | Sentry plan |
| 35-37 | Drone plan |
| 37-39 | Dart system plan |
| 39-41 | Radar station plan |
| 41-43 | Power rune practice prop and recognition |
| 43-45 | Client UI, custom controller, technology backlog |
| 46-50 | Team structure and role descriptions |
| 51-54 | Overspending causes, fixes, resources, budget |
| 55-65 | Publicity plan, merchandise, sponsorship tiers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
