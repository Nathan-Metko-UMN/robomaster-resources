# Engineer robot

[Home](../README.md) › [Guides](README.md)

**In short:** Build one six-axis arm (six motorized joints in a chain) and a gripper that keeps its hold when power is lost<sup>[1](https://bbs.robomaster.com/wiki/29210720/1313926) [2](https://bbs.robomaster.com/wiki/36259839/1672391)</sup>. Aim for reliable level 3 assembly, which all mid-level or better teams managed at the RMUC 2026 regionals<sup>[3](https://bbs.robomaster.com/wiki/39853612/1889487)</sup>. Assembly means fitting an energy unit (a hollow cylinder) onto a target called the tech core, at four levels of difficulty. Leave level 4 for later: FYT (Central South University) used two arms in 2026 and did not reach a high success rate there<sup>[4](https://bbs.robomaster.com/article/1937997)</sup>.

## Start with a six-axis arm unless a row below fits you better

Costs are team estimates.

| Option | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Six-axis | First arm, levels 1 to 3 | 5,000 to 7,000 yuan<sup>[1](https://bbs.robomaster.com/wiki/29210720/1313926) [5](https://bbs.robomaster.com/wiki/22992148/850071)</sup> | One team lost dexterity in some level 3 poses<sup>[6](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)</sup> |
| Seven-axis | The arm keeps hitting your own robot<sup>[7](https://bbs.robomaster.com/wiki/93338328/2184779)</sup> | 7,000 to 7,500 yuan<sup>[8](https://bbs.robomaster.com/wiki/21484196/1184734) [7](https://bbs.robomaster.com/wiki/93338328/2184779)</sup> | More weight, wiring and calibration<sup>[9](https://bbs.robomaster.com/wiki/79756928/2000133)</sup> |
| Two arms | Level 3 already works | 9,000 yuan<sup>[1](https://bbs.robomaster.com/wiki/29210720/1313926)</sup> | FYT's robot neared 35 kg; climbing steps was impractical<sup>[10](https://bbs.robomaster.com/wiki/36259839/1694648)</sup> |
| SCARA-like (arm swings flat, a lift moves it up) | Easy control matters most | 6,000 yuan<sup>[5](https://bbs.robomaster.com/wiki/22992148/850071)</sup> | Tongji judged it weak at levels 3 and 4<sup>[11](https://bbs.robomaster.com/wiki/36312070/1638388)</sup> |
| Gantry (sliding rails) with small arm | Lowest budget | 4,000 yuan<sup>[8](https://bbs.robomaster.com/wiki/21484196/1184734)</sup> | Lift needs 100 to 200 mm of height<sup>[12](https://bbs.robomaster.com/wiki/36259839/1637758)</sup> |

In 2027 the arm may also have to lift a 42 mm launcher module, 6 kg in the plan of TARS Go (Jilin University)<sup>[13](https://bbs.robomaster.com/wiki/78919082/1980386)</sup>. One team estimates 1,500 yuan for a separate pickup mechanism, which is easier to tune but takes space<sup>[7](https://bbs.robomaster.com/wiki/93338328/2184779)</sup>. Decide this before you size the motors.

## Use a lead-screw gripper, not a suction cup

Two teams judged that plain suction cups manage only level 1 or 2 with the 2026 units<sup>[14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf) [15](https://bbs.robomaster.com/wiki/21498773/829453)</sup>.

- **Drive:** use a trapezoidal lead screw. Its thread friction holds the unit when the robot loses power<sup>[14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
- **Trade-off:** it opens more slowly than direct drive<sup>[16](https://bbs.robomaster.com/article/1882734)</sup>.
- **Force:** FYT designed for 20 N of grip, which needs about 144 N of screw thrust<sup>[14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
- **Fingers:** put a soft layer over rigid links, so a crooked grip does not stall the motor<sup>[17](../translations/mechanical/engineer/sylu-tunnel-engineer-2026/sylu-tunnel-engineer-2026.pdf)</sup>.

## Design for these 2027 numbers

These come from RMUC 2027 manual V1.0.0. Check the current manual, including where its x, y and z axes start.

- **Unit:** about 400 ± 50 g. Pulling it off its magnets takes up to 10 N beyond gravity<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Core position:** x -100 to 0, y 100 to 300, z 500 to 700 mm. The tilt varies from level 2 up<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Level 1:** insert the unit<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Level 2:** insert, then slide it 100 mm<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Level 3:** also rotate it up to 90 degrees, to within 5 degrees<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Level 4:** finish both teams' cores within 45 s<sup>[18](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Build and test in this order

1. Make practice units from the rulebook drawings, and expect small differences: one team's copies did not match the real ones<sup>[19](https://bbs.robomaster.com/article/1970800)</sup>.
2. Simulate link lengths against every assembly stage and parking position before you freeze the design<sup>[20](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)</sup>. PIE (Capital Normal University) chose 380 and 400 mm<sup>[21](../translations/mechanical/engineer/cnu-pie-tunnel-engineer-2026/cnu-pie-tunnel-engineer-2026.pdf)</sup>.
3. Size motors as if the whole arm's mass sat at its tip, which leaves margin<sup>[22](https://bbs.robomaster.com/wiki/13136008/637005)</sup>. Two 2026 teams calculated about 35 and 38 N·m at the first up-down joint<sup>[21](../translations/mechanical/engineer/cnu-pie-tunnel-engineer-2026/cnu-pie-tunnel-engineer-2026.pdf) [23](https://bbs.robomaster.com/wiki/36312070/1638382)</sup>.
4. Mount heavy motors near the base, so the arm moves fast with little sway<sup>[14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
5. Hold the maximum-load pose for 2 minutes, then check motor heat<sup>[24](https://bbs.robomaster.com/wiki/13136008/636999)</sup>.
6. Clamp a unit, swing the arm widely, then tap the unit to see if it slips<sup>[25](https://bbs.robomaster.com/wiki/36259839/1637747)</sup>.
7. Automate pickup. FYT cut five units from 61-65 s to 45-46 s<sup>[25](https://bbs.robomaster.com/wiki/36259839/1637747)</sup>.

## Design out these known failures

| What went wrong | What to do |
|---|---|
| Play in the lift screw let the arm wobble 5 degrees | Add two guide rails<sup>[23](https://bbs.robomaster.com/wiki/36312070/1638382)</sup> |
| Shoulder shook on a one-sided bearing | Support both sides<sup>[26](https://github.com/yammmyu/RM2026_Engineer_Arm)</sup> |
| Gripper shaft coupling came apart or shifted | Use a rigid coupling<sup>[2](https://bbs.robomaster.com/wiki/36259839/1672391)</sup> |
| Shorter belt, fitted for tension, wore and skipped teeth | Tension with an idler pulley<sup>[21](../translations/mechanical/engineer/cnu-pie-tunnel-engineer-2026/cnu-pie-tunnel-engineer-2026.pdf)</sup> |
| Cables wound up and locked the wrist | Use a slip ring (rotating connector) or hard stops<sup>[6](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf) [14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> |
| Gear play made the gripper miss | Measure tip error before operator training<sup>[27](https://bbs.robomaster.com/wiki/79252748/1977037)</sup> |

## Read next

- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: Start here. English: compares arm types, then explains a 2026 dual-arm robot joint by joint, including the lead-screw gripper.
- **[BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)** `EN`: English: single-arm and dual-arm designs, with joint, gripper and cable problems and how the team fixed them.
- **[Engineer Robot Embedded Control, South China Agricultural University Taurus (RM2026)](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)** `EN`: English: how to test six-axis link lengths against every assembly stage before you freeze the design.
- **[Shenyang Ligong University Ambition Tunnel Engineer Robot Structure (RM2026)](../translations/mechanical/engineer/sylu-tunnel-engineer-2026/sylu-tunnel-engineer-2026.pdf)** `EN`: English: a 6 kg seven-axis arm with its motor list, plus gripper failures and fixes.
- **[RM2026 dual-arm level-4 engineer robot: CAD, design guide and technical report](https://bbs.robomaster.com/article/1937997)**: Downloadable CAD, design document and assembly videos for a 2026 dual-arm engineer.
- **[RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149)**: Official 2027 core poses, assembly steps, forces and tolerances. In Chinese and [English (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7923150e030c44848d7ae6911521706d1793167825149/RoboMaster%202027%20University%20Championship%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf); use it to check every rule number.

<details><summary>Sources (27)</summary>

1. [RM2026 engineer design options: six-wheel rocker chassis vs four-wheel chassis](https://bbs.robomaster.com/wiki/29210720/1313926), IMCA (Wuyi University, Guangdong), 2026
2. [Dual-arm engineer mechanical design walkthrough, from swerve modules up](https://bbs.robomaster.com/wiki/36259839/1672391), FYT (Central South University), 2026
3. [RMUC 2026 Regionals Young Engineers Conference: Match Review and Statistics](https://bbs.robomaster.com/wiki/39853612/1889487), 2026
4. [RM2026 dual-arm level-4 engineer robot: CAD, design guide and technical report](https://bbs.robomaster.com/article/1937997), FYT (Central South University), 2026
5. [Engineer robot arm selection: SCARA-like arm vs six-axis arm](https://bbs.robomaster.com/wiki/22992148/850071), Horizon (North China University of Science and Technology), 2026
6. [BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf), DreamChaser, 2026
7. [RMUC 2027 heavy robot: requirements, design options and risks](https://bbs.robomaster.com/wiki/93338328/2184779), Zhuxi (Xiangtan University), 2027
8. [RCIA RM2026 engineer: 7-DoF arm versus gantry](https://bbs.robomaster.com/wiki/21484196/1184734), RCIA (Shenzhen Polytechnic University), 2026
9. [Seven-axis folding arm for the 2027 heavy robot](https://bbs.robomaster.com/wiki/79756928/2000133), Mas robot (Hebei University of Technology), 2027
10. [Engineer firmware functions: swerve chassis, 120 W power limit and dual-arm control](https://bbs.robomaster.com/wiki/36259839/1694648), FYT (Central South University), 2026
11. [Comparison of other teams' engineer robots for the 2026 rules](https://bbs.robomaster.com/wiki/36312070/1638388), SuperPower (Tongji University), 2026
12. [Survey of RM2025 engineer robot designs from top teams](https://bbs.robomaster.com/wiki/36259839/1637758), FYT (Central South University), 2026
13. [RM2027 heavy robot design: modular 42 mm launcher options](https://bbs.robomaster.com/wiki/78919082/1980386), TARS Go (Jilin University), 2027
14. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
15. [Engineer robot design trade study: step-climbing chassis and other modules](https://bbs.robomaster.com/wiki/21498773/829453), TRoMaC (Taiyuan University of Technology), 2026
16. [Wuyi University IMCA RM2026 Flexible-Finger Gripper Design Notes](https://bbs.robomaster.com/article/1882734), 2026
17. [Shenyang Ligong University Ambition Tunnel Engineer Robot Structure (RM2026)](../translations/mechanical/engineer/sylu-tunnel-engineer-2026/sylu-tunnel-engineer-2026.pdf), Ambition, 2026
18. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
19. [RMUC 2026 regionals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970800), 2026
20. [Engineer Robot Embedded Control, South China Agricultural University Taurus (RM2026)](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf), Taurus, 2026
21. [Capital Normal University PIE Tunnel Engineer Robot Mechanical Design (RM2026)](../translations/mechanical/engineer/cnu-pie-tunnel-engineer-2026/cnu-pie-tunnel-engineer-2026.pdf), PIE, 2026
22. [RM2025 engineer mechanical design: six-axis arm and mecanum chassis](https://bbs.robomaster.com/wiki/13136008/637005), SouthChinaTiger (South China University of Technology), 2025
23. [RM2026 engineer mechanical design: low chassis, z-axis lift, 6-axis arm](https://bbs.robomaster.com/wiki/36312070/1638382), SuperPower (Tongji University), 2026
24. [RM2025 engineer robot test log: arm joints and wrist differential](https://bbs.robomaster.com/wiki/13136008/636999), SouthChinaTiger (South China University of Technology), 2025
25. [Engineer robot test records and problem log, RMUC 2026](https://bbs.robomaster.com/wiki/36259839/1637747), FYT (Central South University), 2026
26. [RM2026 engineer robot 6-DOF arm and Fin-Ray gripper design write-up](https://github.com/yammmyu/RM2026_Engineer_Arm), Calibur Robotics (National University of Singapore), 2026
27. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027

</details>

<sub>Written from 1926 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
