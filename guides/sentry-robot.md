# Sentry robot

[Home](../README.md) › [Guides](README.md)

**In short:** Start with omni wheels (rollers on the rims), one barrel, and two yaw (left-right) axes. Most 2027 plans in our sources use this two-yaw layout: a slow big yaw turns the whole head, and a light small yaw aims<sup>[1](https://bbs.robomaster.com/wiki/104016864/2150611) [2](https://bbs.robomaster.com/wiki/79252748/1990235) [3](https://bbs.robomaster.com/wiki/104157318/2166014)</sup>. Add a folding head only if your route needs the tunnel and you have time to test it. If you are late, convert a proven standard robot, as Nebula EGA (Fudan) did in 2026<sup>[4](https://bbs.robomaster.com/wiki/50477308/1970101)</sup>.

## Pick your route first, then the body

The route decides the body: flat ground, the bumpy road, or the low tunnel. At the 2026 regionals of RMUC (the main championship), only 2% of sentries could cross terrain obstacles, but they averaged 5 times the damage of the others<sup>[5](https://bbs.robomaster.com/article/1889487)</sup>. That is a link, not proof that the chassis caused it.

| Body | Choose it when | Numbers reported | Watch out for |
|---|---|---|---|
| Omni wheels | Money or control staff are short<sup>[6](https://bbs.robomaster.com/wiki/23121970/872461)</sup> | Chassis estimates: 2000 to 7000 yuan<sup>[6](https://bbs.robomaster.com/wiki/23121970/872461) [7](https://bbs.robomaster.com/wiki/28979283/1297175)</sup> | Slip and wheel lift on slopes<sup>[8](https://bbs.robomaster.com/article/2002763)</sup> |
| Converted standard robot | You are late | Basically completed its 2026 match tasks<sup>[4](https://bbs.robomaster.com/wiki/50477308/1970101)</sup> | Magazine is hard to enlarge<sup>[9](https://bbs.robomaster.com/article/9218)</sup> |
| Swerve (every wheel steers) | You must cross the bumpy road<sup>[7](https://bbs.robomaster.com/wiki/28979283/1297175) [10](https://bbs.robomaster.com/wiki/29208610/1313268)</sup> | Chassis estimates: 3000 to 12000 yuan<sup>[6](https://bbs.robomaster.com/wiki/23121970/872461) [7](https://bbs.robomaster.com/wiki/28979283/1297175)</sup> | Weight: HKUST's 2024 sentry was too heavy to play<sup>[11](https://bbs.robomaster.com/article/54153)</sup> |
| Fixed low head | You want the tunnel without a fold | ENTERPRIZE (HKUST) 2026: about 248 mm tall<sup>[12](https://bbs.robomaster.com/article/2018237)</sup> | Cannot aim below horizontal<sup>[12](https://bbs.robomaster.com/article/2018237)</sup> |
| Folding head | You need the tunnel and have test time | Huanan Tiger (SCUT) 2026: 240.11 mm folded<sup>[13](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup> | Fold can squeeze the ammunition path<sup>[13](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup> |

## Put the weight on the big yaw

- **Small yaw:** carry only aiming and firing parts. Zhuxi (Xiangtan) claims under 2 kg this way<sup>[14](https://bbs.robomaster.com/wiki/26543070/1130797)</sup>.
- **Big yaw:** carry the magazine and computer here<sup>[14](https://bbs.robomaster.com/wiki/26543070/1130797) [12](https://bbs.robomaster.com/article/2018237)</sup>.
- **Pitch (up-down) axis:** keep ammunition off it, because 750 rounds weigh about 2.4 kg<sup>[15](https://bbs.robomaster.com/article/9230)</sup>.
- **Barrels:** use one. Foshan and PIE (Capital Normal) both dropped a second barrel or gimbal in 2024 after it hurt auto-aim<sup>[16](https://bbs.robomaster.com/article/9675) [17](https://bbs.robomaster.com/wiki/34959/18499)</sup>.
- **LiDAR (laser scanner for navigation):** put it on the big yaw if the chassis will spin, to avoid drift in the scan<sup>[18](https://bbs.robomaster.com/wiki/39659128/1724172)</sup>. RoboWalker (USTC) chose the chassis in 2025 for a stiff, stable mount<sup>[19](https://bbs.robomaster.com/article/803727) [20](https://bbs.robomaster.com/wiki/19000946/780418)</sup>.
- **LiDAR view:** check it in CAD before you build. A lower height limit left TCN (Liaoning Petrochemical) under 50% of its view in 2026<sup>[21](https://bbs.robomaster.com/wiki/46351571/1892611)</sup>.

## Design to these numbers

Check the current manual before you freeze any of them.

- **Height for the tunnel:** 240 to 248 mm<sup>[13](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf) [12](https://bbs.robomaster.com/article/2018237)</sup>. The 2027 field CAD for RMUL (the smaller league) shows 249.5 mm of clearance<sup>[22](https://bbs.robomaster.com/article/1971078)</sup>.
- **Footprint:** 530 to 594 mm square<sup>[23](https://bbs.robomaster.com/article/803637) [13](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup>. For the bumpy road, go wide: Adam (Qilu) grew from 560 to 590 mm to cross it reliably<sup>[24](../translations/mechanical/sentry/qlut-adam-swerve-sentry-2026/qlut-adam-swerve-sentry-2026.pdf)</sup>.
- **Mass:** about 25 kg with the referee system, a design value<sup>[18](https://bbs.robomaster.com/wiki/39659128/1724172)</sup>.
- **Chassis power, RMUC 2027:** 100 W in automatic mode, 60 W in semi-automatic<sup>[25](https://bbs.robomaster.com/article/1969149)</sup>.
- **Barrel heat (rises as you fire), RMUC 2027 automatic mode:** limit 260, cooling 30 per second<sup>[25](https://bbs.robomaster.com/article/1969149)</sup>.

## Stop heat and power failures early

- **Fold motor:** keep moves short. SCUT needs about 6.4 N·m with a safety factor, but its motor is rated for 3 N·m and peaks at 9 N·m<sup>[13](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup>.
- **Holding the fold:** use a gas spring that is stable at both ends, so the motor can switch off<sup>[26](https://github.com/SCNU-Vanguard/TurtleHead)</sup>.
- **LiDAR heat:** cool its base. Xidian stopped drift in 2023 with a phone cooler that held 20 to 30 °C<sup>[27](https://bbs.robomaster.com/article/9444)</sup>.
- **LiDAR power:** add a step-down converter and a guard, as TUP (Shenyang Aerospace) decided after its 2025 failures<sup>[28](https://bbs.robomaster.com/wiki/21459839/1023178)</sup>.

## Build and test in this order

1. Build the chassis and both yaw axes. Make the gimbal (the aiming head) quick to remove, and keep the battery easy to reach<sup>[29](https://bbs.robomaster.com/wiki/36827278/1647284) [30](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf)</sup>.
2. Fire a full magazine to the last round. Fengxinzi (Chengdu) had unreliable feeding when few were left<sup>[8](https://bbs.robomaster.com/article/2002763)</sup>.
3. Run the LiDAR for 2 hours without damage, which is TUP's target<sup>[28](https://bbs.robomaster.com/wiki/21459839/1023178)</sup>.
4. Protect time for full-robot tests. HERO (HIT Weihai) lost over half of its planned test time in 2026, and its sentry repeatedly failed to fire at nationals<sup>[31](https://bbs.robomaster.com/wiki/50445425/1969732)</sup>.
5. If it folds, block tunnel entry until a limit switch and the motor current both confirm the fold<sup>[32](https://bbs.robomaster.com/wiki/104148053/2158238)</sup>.
6. If it folds, copy the targets of Cangqiong (Hefei): 100 fold cycles with over 90% success, and 27 of 30 automatic tunnel passes<sup>[33](https://bbs.robomaster.com/wiki/23894663/926693)</sup>.

## Read next

- **[RM2026 Sentry Robot Mechanical Report (Hefei University of Technology Xuancheng, WDR)](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf)** `EN`: Read first: an honest English report on design mistakes, jams and service problems you can avoid.
- **[Yuanyin Sentry Robot Mechanical Design Report, SCUT South China Tiger (RM2026)](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)** `EN`: English report on a folding tunnel sentry: dimensions, folding linkage, gas spring and torque calculations.
- **[Swerve Sentry Mechanical Design, Qilu University of Technology Adam (RM2026)](../translations/mechanical/sentry/qlut-adam-swerve-sentry-2026/qlut-adam-swerve-sentry-2026.pdf)** `EN`: English swerve sentry design showing why wheel track decides bumpy-road stability.
- **[RM2026 sentry design options and chassis comparison](https://bbs.robomaster.com/wiki/26543070/1130797)**: Dual-yaw redesign that compares chassis types and explains last season's faults, weight split and yaw drive choice.
- **[RM2026 low-profile tunnel sentry with dual yaw, 248 mm tall](https://bbs.robomaster.com/article/2018237)**: Built 248 mm tunnel sentry without a fold, with downloadable files and its problems listed.
- **[South China Univ. of Technology: Ciqian Sentry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803637)**: Compact 25.2 kg swerve sentry with dual yaw, requirements and quick-release parts (Chinese PDF).

<details><summary>Sources (33)</summary>

1. [Folding sentry design for the RMUC 2027 tunnel (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2150611), Cangqiong (Hefei University of Technology), 2027
2. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027
3. [Dual-yaw folding sentry design for RMUC 2027](https://bbs.robomaster.com/wiki/104157318/2166014), Chengfeng (Jiangxi University of Science and Technology), 2027
4. [Technical handover and the EGAdapter firmware rewrite at Fudan](https://bbs.robomaster.com/wiki/50477308/1970101), Nebula EGA (Fudan University), 2026
5. [RMUC 2026 Regionals Young Engineers Conference: Match Review and Statistics](https://bbs.robomaster.com/article/1889487), 2026
6. [Sentry design choices: chassis type and dual-yaw gimbal](https://bbs.robomaster.com/wiki/23121970/872461), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2026
7. [TARS Go 2026 sentry design options: swerve, omni-wheel or mecanum chassis](https://bbs.robomaster.com/wiki/28979283/1297175), TARS Go (Jilin University), 2026
8. [Fengxinzi 2027 sentry design: dual-yaw omni chassis with Mid-360 and Z-LIO](https://bbs.robomaster.com/article/2002763), Fengxinzi (Chengdu University of Information Technology), 2027
9. [Guangdong University of Technology DynamicX Season Plan (RMUC 2023)](https://bbs.robomaster.com/article/9218), 2022
10. [RM2026 rule changes and their design impact, by robot](https://bbs.robomaster.com/wiki/29208610/1313268), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
11. [Low-Cost Swerve Wheel Module Without CNC Parts: Technical Design, HKUST ENTERPRIZE RM2024](https://bbs.robomaster.com/article/54153), 2024
12. [RM2026 low-profile tunnel sentry with dual yaw, 248 mm tall](https://bbs.robomaster.com/article/2018237), ENTERPRIZE (Hong Kong University of Science and Technology), 2026
13. [Yuanyin Sentry Robot Mechanical Design Report, SCUT South China Tiger (RM2026)](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf), SouthChinaTiger, 2026
14. [RM2026 sentry design options and chassis comparison](https://bbs.robomaster.com/wiki/26543070/1130797), Zhuxi (Xiangtan University), 2026
15. [Nanchang University Passion 2023 RMUC season plan](https://bbs.robomaster.com/article/9230), 2022
16. [Foshan University Xingshi (Lion Dance) Team Season Summary (2024)](https://bbs.robomaster.com/article/9675), 2024
17. [PIE 2024 sentry mechanical design: swerve chassis and gimbal rework](https://bbs.robomaster.com/wiki/34959/18499), PIE (Capital Normal University), 2024
18. [RM2026 fully automatic sentry: gimbal design, hardware and test results](https://bbs.robomaster.com/wiki/39659128/1724172), Cangqiong (Hefei University of Technology), 2026
19. [USTC RoboWalker Sentry Navigation Technical Report (RM2025)](https://bbs.robomaster.com/article/803727), 2025
20. [Sentry chassis control with two swerve and two omni wheels](https://bbs.robomaster.com/wiki/19000946/780418), RoboWalker (University of Science and Technology of China), 2025
21. [TCN 2026 sentry: requirements versus match performance](https://bbs.robomaster.com/wiki/46351571/1892611), TCN (Liaoning Petrochemical University), 2026
22. [RMUL 2027 3V3 field map for Gazebo Harmonic](https://bbs.robomaster.com/article/1971078), Courage (Oxbridge College, Kunming University of Science and Technology), 2027
23. [South China Univ. of Technology: Ciqian Sentry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803637), 2025
24. [Swerve Sentry Mechanical Design, Qilu University of Technology Adam (RM2026)](../translations/mechanical/sentry/qlut-adam-swerve-sentry-2026/qlut-adam-swerve-sentry-2026.pdf), Adam, 2026
25. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
26. [TurtleHead: upper-board gimbal and shooter controller for a retracting-neck sentry](https://github.com/SCNU-Vanguard/TurtleHead), Vanguard (South China Normal University), 2027
27. [Xidian University IRobot: Technical Report (2023)](https://bbs.robomaster.com/article/9444), 2023
28. [TUP failure review of the 2025 season: problems, root causes and fixes](https://bbs.robomaster.com/wiki/21459839/1023178), TUP (Shenyang Aerospace University), 2026
29. [HIT Weihai 2026 sentry: mechanical design and omni wheel sizing](https://bbs.robomaster.com/wiki/36827278/1647284), HERO (Harbin Institute of Technology, Weihai), 2026
30. [RM2026 Sentry Robot Mechanical Report (Hefei University of Technology Xuancheng, WDR)](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf), Wandering, 2026
31. [HERO 2026: project management process and lessons learned](https://bbs.robomaster.com/wiki/50445425/1969732), HERO (Harbin Institute of Technology, Weihai), 2026
32. [RM2027 sentry plan: swerve chassis, dual-yaw gimbal, stance switching](https://bbs.robomaster.com/wiki/104148053/2158238), Beijilong joint team (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
33. [RM2026 sentry reliability test plan](https://bbs.robomaster.com/wiki/23894663/926693), Cangqiong (Hefei University of Technology), 2026

</details>

<sub>Written from 606 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
