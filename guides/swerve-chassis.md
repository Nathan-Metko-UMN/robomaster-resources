# Swerve chassis

[Home](../README.md) › [Guides](README.md)

**In short:** In a swerve chassis, a second motor steers each driven wheel. Choose it if your robot must climb, cross bumpy road or carry a heavy load. For a first module, steer with a GM6020 (a DJI motor that knows its angle at power-up) and drive with an M3508, a pairing several teams use<sup>[1](https://bbs.robomaster.com/wiki/20735577/812531) [2](https://bbs.robomaster.com/wiki/79252748/1985878) [3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>. Prove one module before you build four, and watch the weight: a poor swerve can be less agile than omni wheels (wheels with free side rollers) at the same power<sup>[4](https://bbs.robomaster.com/article/54153)</sup>.

## Decide if you need swerve

| Layout | Choose it when | Cost estimates | Watch out for |
|---|---|---|---|
| Four swerve | You need climbing, bumpy road or a heavy load | About 6,000 yuan<sup>[5](https://bbs.robomaster.com/wiki/29208610/1313226)</sup>; COD: 4,400*<sup>[6](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> | Adds 5 to 7 kg<sup>[7](https://bbs.robomaster.com/wiki/104016864/2146876)</sup> |
| Two swerve, two unpowered omni | Four modules are too heavy or complex | COD: 3,200*<sup>[6](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> | One slipping module slows the whole robot<sup>[6](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> |
| Four omni | You want the cheapest build | About 4,000 yuan<sup>[5](https://bbs.robomaster.com/wiki/29208610/1313226)</sup>; COD: 3,000*<sup>[6](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> | Slips on slopes; rollers wear<sup>[8](https://bbs.robomaster.com/wiki/103325896/2017409) [9](https://bbs.robomaster.com/wiki/78919082/1974226)</sup> |

All costs are for sentries (autonomous robots). *COD (University of Science and Technology Liaoning) states no currency<sup>[6](https://bbs.robomaster.com/wiki/87269098/1995948)</sup>.

**Power rules:** In 2026, steering alone drew about 120 W on bumpy road in one 34 kg robot, equal to its whole power limit<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>. Teams report that steering no longer counts toward chassis power in the 2027 season<sup>[10](https://bbs.robomaster.com/wiki/78919082/2000924) [11](https://bbs.robomaster.com/wiki/78890980/2226804)</sup>. Check the current manual before you set a power budget.

## Pick the steering motor

| Option | Choose it when | Weight | Watch out for |
|---|---|---|---|
| GM6020, no gears | It is your first module | 468 g<sup>[12](https://bbs.robomaster.com/article/1970152)</sup> | Near its torque limit on bumps at almost 35 kg<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> |
| M3508 with gears | Weight matters most | 130 g rotor, before gears<sup>[12](https://bbs.robomaster.com/article/1970152)</sup> | Needs a sensor to find zero; high current when changing direction<sup>[13](../translations/mechanical/chassis/cqu-conqu-r1-swerve-module-2026/cqu-conqu-r1-swerve-module-2026.pdf) [12](https://bbs.robomaster.com/article/1970152)</sup> |
| LK 4005 with gears | The module must be lower | About 280 g less than a GM6020<sup>[14](https://bbs.robomaster.com/wiki/21484196/1186956)</sup> | Gears wear and need careful assembly<sup>[14](https://bbs.robomaster.com/wiki/21484196/1186956)</sup> |

For the drive motor, keep the stock M3508 gearbox. Cangqiong (Hefei University of Technology) built its own in 2026 and measured almost no difference<sup>[15](https://bbs.robomaster.com/wiki/29877349/1358175)</sup>.

## Set your design targets

- **Module weight:** 1.2 to 1.8 kg is typical<sup>[7](https://bbs.robomaster.com/wiki/104016864/2146876)</sup>. A 2026 module from FYT (Central South University) weighs about 2.5 kg<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
- **Wheel size:** start at 100 to 110 mm<sup>[7](https://bbs.robomaster.com/wiki/104016864/2146876) [16](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf)</sup>. FYT chose 136 mm to cross bumpy road easily<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
- **Wheel surface:** use a 90A coating (a rubber hardness grade). It gripped like softer 80A but wore better for Huanan Tiger (SCUT)<sup>[17](https://bbs.robomaster.com/article/803637)</sup>.
- **Drive torque:** about 2 N·m per wheel is the useful maximum for a 25 kg robot with 110 mm wheels. More is wasted<sup>[13](../translations/mechanical/chassis/cqu-conqu-r1-swerve-module-2026/cqu-conqu-r1-swerve-module-2026.pdf)</sup>.
- **Speed:** expect less than you calculate. ENTERPRIZE (HKUST) reached 2.5 m/s in 2024, against 3.57 m/s in theory<sup>[18](https://bbs.robomaster.com/article/54153)</sup>.
- **Alignment:** keep the wheel within 0.1 mm of the steering axis, or steering may bind<sup>[19](https://bbs.robomaster.com/wiki/21484196/1184734)</sup>.
- **Repair:** design for a 10-minute module swap<sup>[20](../translations/mechanical/engineer/xjtlu-omnix-engineer-2026/xjtlu-omnix-engineer-2026.pdf) [18](https://bbs.robomaster.com/article/54153)</sup>.

## Build and test in this order

1. Design one module with vertical suspension rails, the mainstream choice. Swing arms are lighter but do not move the wheel straight up and down<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
2. Size the gas springs. Weigh the robot without the parts below the steering axis, divide by four and add some margin<sup>[21](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf)</sup>.
3. Lift the robot before first power-up. Check steering zeros, wheel numbers, motor addresses (CAN IDs) and motor directions<sup>[22](https://github.com/LYHrmer/Rudder-Swerve-Control)</sup>.
4. Keep it lifted. Test one wheel's steering, one wheel's drive, straight and sideways motion, spinning, then a lost connection<sup>[22](https://github.com/LYHrmer/Rudder-Swerve-Control)</sup>.
5. Command a 90-degree steering step at zero speed. Aim for under 5 degrees of overshoot and 200% of rated current<sup>[23](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
6. Drive every field feature with the first prototype. In 2023, one team found too late that its swerve could roll over when descending a slope slowly<sup>[24](https://bbs.robomaster.com/article/9423)</sup>.

## Prevent these failures

| Problem | Cause | Fix |
|---|---|---|
| Bolts shake loose | Bumpy road | Low-strength threadlocker; never clamp bolts onto printed parts<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> |
| Travel limiter screws shear | Two M3 screws take the jump load | Shoulder screws in moved holes<sup>[25](https://bbs.robomaster.com/wiki/39659128/1682445)</sup> |
| Wheel tilts under load | Off-center shock absorber | Join both side plates with long M4 standoffs<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> |
| Suspension sliders break | Suspension bottoms out | Bump stop in 95A TPU (flexible plastic), at least 50% infill<sup>[26](https://bbs.robomaster.com/article/760969)</sup> |
| Robot starts crooked | Tire friction beats steering torque<sup>[27](https://bbs.robomaster.com/wiki/460455/43545)</sup> | Try polyurethane tires; they grip less than rubber<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> |
| Wheels slip at the event | Venue mat differs from lab mat<sup>[28](https://bbs.robomaster.com/article/8531)</sup> | Test on the venue's floor material<sup>[28](https://bbs.robomaster.com/article/8531)</sup> |

## Read next

- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: Start here: an English report on a full module, with weight, tire and suspension choices, bolt failures, fixes and measured steering power.
- **[Low-cost swerve drive module with no custom CNC metal parts](https://bbs.robomaster.com/article/54153)**: Low-cost module without custom CNC metal parts, with SolidWorks and STEP files, sized to replace omni wheels.
- **[RM2026 Swerve Sentry/Infantry Mechanical Design (Univ. of Science and Technology Liaoning, COD)](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf)** `EN`: English module design with a 1:8 drive reduction, a laser-cut ring gear and a comparison of steering motors.
- **[Four-wheel swerve chassis control layer for STM32F407](https://github.com/LYHrmer/Rudder-Swerve-Control)**: Swerve control code for the STM32F407 with a safe order for first power-up and testing.
- **[RM2025 all-CNC swerve module and M3508 gearbox](https://bbs.robomaster.com/article/760969)**: All-CNC module with drawings, suspension limits, bump stop details and assembly warnings.
- **[R1 Swerve Module Mechanical Design, Chongqing University ConQU (ROBOCON 2026)](../translations/mechanical/chassis/cqu-conqu-r1-swerve-module-2026/cqu-conqu-r1-swerve-module-2026.pdf)** `EN`: English weight, torque and gearing calculations behind a 1.2 kg module (built for ROBOCON, but with the same motors).

<details><summary>Sources (28)</summary>

1. [Swerve (steered wheel) module design history](https://bbs.robomaster.com/wiki/20735577/812531), South China Tiger (South China University of Technology), 2025
2. [RCS 2027 heavy robot design: swerve chassis and robot arm choices](https://bbs.robomaster.com/wiki/79252748/1985878), RCS (Xiamen University), 2027
3. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
4. [Low-cost swerve drive module with no custom CNC metal parts](https://bbs.robomaster.com/article/54153), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
5. [Sentry design options for RM2026: swerve vs omni-wheel chassis](https://bbs.robomaster.com/wiki/29208610/1313226), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
6. [Sentry design options for 2027: swerve, half-swerve or omni](https://bbs.robomaster.com/wiki/87269098/1995948), COD (University of Science and Technology Liaoning), 2027
7. [Tunnel-crossing infantry design for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2146876), Cangqiong (Hefei University of Technology), 2027
8. [RMUC 2027 sentry and infantry design with two steered wheels and a folding gimbal](https://bbs.robomaster.com/wiki/103325896/2017409), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
9. [RM2027 tunnel-capable infantry design: omni vs steering-wheel chassis](https://bbs.robomaster.com/wiki/78919082/1974226), TARS Go (Jilin University), 2027
10. [RMUC 2027 key rule changes and their impact](https://bbs.robomaster.com/wiki/78919082/2000924), TARS Go (Jilin University), 2027
11. [2027 heavy robot (merged hero and engineer) design comparison](https://bbs.robomaster.com/wiki/78890980/2226804), Jingang (Hebei Normal University), 2027
12. [SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152), Taurus, 2026
13. [R1 Swerve Module Mechanical Design, Chongqing University ConQU (ROBOCON 2026)](../translations/mechanical/chassis/cqu-conqu-r1-swerve-module-2026/cqu-conqu-r1-swerve-module-2026.pdf), 2026
14. [RCIA RM2026 swerve-drive infantry design choices](https://bbs.robomaster.com/wiki/21484196/1186956), RCIA (Shenzhen Polytechnic University), 2026
15. [Swerve infantry design and test results, RMUC 2026 mid-season](https://bbs.robomaster.com/wiki/29877349/1358175), Cangqiong (Hefei University of Technology), 2026
16. [RM2026 Swerve Sentry/Infantry Mechanical Design (Univ. of Science and Technology Liaoning, COD)](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf), COD, 2026
17. [South China Univ. of Technology: Ciqian Sentry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803637), 2025
18. [Low-Cost Swerve Wheel Module Without CNC Parts: R&D Report, HKUST ENTERPRIZE RM2024](https://bbs.robomaster.com/article/54153), 2024
19. [RCIA RM2026 engineer: 7-DoF arm versus gantry](https://bbs.robomaster.com/wiki/21484196/1184734), RCIA (Shenzhen Polytechnic University), 2026
20. [RM2026 Engineer Robot Technical Report, Mechanical (XJTLU Taicang, OmniX)](../translations/mechanical/engineer/xjtlu-omnix-engineer-2026/xjtlu-omnix-engineer-2026.pdf), OmniX Team, 2026
21. [Active Rocker-Arm Suspension Engineer Robot Technical Report, NJUST Alliance (2025)](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf), Alliance, 2025
22. [Four-wheel swerve chassis control layer for STM32F407](https://github.com/LYHrmer/Rudder-Swerve-Control), Qiqi (Shandong University of Technology), 2026
23. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
24. [China University of Petroleum (East China) RPS Team Season Summary (2023)](https://bbs.robomaster.com/article/9423), 2023
25. [RM2026 steered-wheel infantry: design validation and drop tests](https://bbs.robomaster.com/wiki/39659128/1682445), Cangqiong (Hefei University of Technology), 2026
26. [RM2025 all-CNC swerve module and M3508 gearbox](https://bbs.robomaster.com/article/760969), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
27. [RPS 2024 engineer: mechanical design with swerve chassis](https://bbs.robomaster.com/wiki/460455/43545), RPS (China University of Petroleum, East China), 2024
28. [Northeastern University T-DT: Season Summary Document (2021)](https://bbs.robomaster.com/article/8531), 2021

</details>

<sub>Written from 382 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
