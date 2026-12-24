# Capital Normal University PIE Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9546 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from Capital Normal University's PIE team, with robot design choices, budget against spending, training, parts tracking and sponsorship tiers. -->

Season plan by the PIE team of Capital Normal University (Beijing) for RMUC 2024, dated December 2023. It covers goals, per-robot plans, budget, tools, sponsorship and lab rules. It describes plans, not results, and is built around the 2024 rules, so check designs against the current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/174612fegbfrcfzexcsk56.attach/%E9%A6%96%E9%83%BD%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A6%20PIE%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9546) · 132 pages · PIE, Capital Normal University · 2024

## Key points

- Context: a 35-person team in its third year of RMUC, up from the teens the year before. It admits it missed its 2023 targets. The stated lessons are to back up a working mechanism before optimizing it and to finish hardware earlier so vision gets time.
- Infantry: the 2023 diagonal swerve robot weighed 20.91 kg and was too bulky. The new one targets about 17 kg and 500 x 500 mm to fit the 550 x 550 x 450 mm tunnel, with omni wheels, bottom ammo feed and a geared 3508 pitch drive. The mecanum balancing infantry is kept and moves from cascade PID to LQR.
- Shooter: 2023 infantry spread was poor and friction wheels wore unevenly. The team blames inconsistent projectile centering and plans to study U-groove bearing spacing at the single-shot stop, plus friction wheel temperature compensation.
- Hero: switches from swerve to mecanum wheels after photogate homing trouble, with 3508 motors set inside the wheels and a base within 510 x 660 mm. Pitch moves to a lead screw to stop shaking and lock for lob shots; a second feed stage steadies projectile entry.
- Engineer: six degrees of freedom built around a SCARA arm, an idea credited to SUSTech's 2023 robot, with a smaller suction cup head. Storage for four ores plus one on the cup gives five per trip. Link lengths were chosen by simulating the reachable workspace.
- Sentry: swerve chassis chosen because wheel slip hurts navigation, about 1000 projectiles stored low, and a single-line planar LiDAR for the team's first navigation attempt. The upper of its two gimbals can be removed so the robot fits the tunnel.
- Dart, drone, radar: darts only need to hit the outpost, matched within 1 g, launched by friction wheels plus a steel weight. The drone carries only a video link gimbal, no shooter, on a ZD450 frame. The radar station uses several industrial cameras and a two-stage neural network, with LiDAR if needed.
- Electronics: a main controller on the RISC-V HPM6750, split into core and base boards for swaps; it needs a 6-layer PCB and external flash. A digital four-switch buck-boost supercapacitor is planned, with the old analog one as fallback. Chassis power is predicted from motor torque current, as referee data lags.
- Money: the 2023 budget was about 372,000 yuan and spending about 333,000; only travel ran over (49,824 against 44,100). The 2024 plan is about 403,000 yuan: 110,080 for robots, 225,819 for team assets, 23,500 for publicity and 44,100 for travel.
- Training: about 120 new students a year get roughly 120 class hours over 13 to 15 weeks, taught by second- and third-year members, then compete in on-campus contests that feed selection. Recruiting starts with a hands-on carnival followed by an info session.
- Management: tasks run in Feishu tables with weekly meetings, files on a NAS and code on Gitee. The team admits members forget to update tasks and that parts lending records broke down under pressure, so it plans pre-printed QR labels with one numbering scheme.
- Sponsorship: four tiers, with the top three starting above 50,000, 30,000 and 10,000 yuan, each matched to logo placement, media exposure and recruiting access. The plan includes the full benefits table and a list of parts and tools wanted from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 7-10 | Team status, season goals and tracking actions |
| 11-13 | 2023 lessons and 2024 rule analysis |
| 13-16 | Infantry plan and schedule |
| 16-19 | Engineer plan and schedule |
| 19-22 | Sentry plan and schedule |
| 22-24 | Hero plan and schedule |
| 25-29 | Dart, drone and radar station plans |
| 30-33 | Operator UI, wireless debugging and custom controller |
| 34-38 | Embedded, vision, hardware and machining groundwork |
| 38-45 | Technical groundwork for each robot, including LQR balancing |
| 46-50 | Roles, headcount and member promotion |
| 54-62 | Recruiting, training and on-campus contests |
| 63-71 | Budget against spending, workspace and equipment |
| 72-101 | Collaboration tools, purchasing, invoices and parts tracking |
| 102-118 | Publicity plan and sponsorship tiers |
| 119-131 | Team rules, review process, meetings and lab duties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
