# CAD standards and design reviews

[Home](../README.md) › [Guides](README.md)

**In short:** Teams with a documented process use fixed file names, a shared part library and several reviews before machining<sup>[1](https://bbs.robomaster.com/article/766927) [2](https://bbs.robomaster.com/wiki/24617704/867862) [3](https://bbs.robomaster.com/article/8677)</sup>. Start with three rules: one CAD version, one naming scheme, and no order until a second person has checked the drawing. Nebula EGA (Fudan) says one drawing error on an outsourced precision part costs at least 5-7 days<sup>[4](https://bbs.robomaster.com/wiki/28708500/1263747)</sup>. Zhenglong Lingcang (NEUQ) claims its 2025 reviews cut rework from design defects by 45%<sup>[5](https://bbs.robomaster.com/wiki/8553954/564886)</sup>.

## Check every part before you order it

- Run interference detection (a search for overlapping parts) with screws and washers modeled<sup>[6](https://bbs.robomaster.com/article/188) [7](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf)</sup>.
- Confirm that a screwdriver reaches every screw and that parts do not collide during assembly<sup>[8](https://bbs.robomaster.com/article/7814)</sup>.
- Match holes to the real motor threads. SuperPower (Tongji) drew M4 holes for M3 threads<sup>[9](https://bbs.robomaster.com/wiki/36312070/1638374)</sup>.
- Reserve space for cables, boards, sensors and the computer<sup>[10](https://bbs.robomaster.com/article/761042)</sup>.
- Measure purchased parts. One motor's stator was 1 mm thicker than its library model<sup>[11](../translations/mechanical/chassis/csu-ek-swerve-module-2025/csu-ek-swerve-module-2025.pdf)</sup>.
- Make the 2D and 3D files match, and state tolerances, roughness and material<sup>[12](https://bbs.robomaster.com/article/7262)</sup>.
- Mark threads, check quantities and resend modified parts<sup>[13](https://bbs.robomaster.com/article/2004432)</sup>.

## Review the design in this order

1. Write targets as numbers, such as a magazine holding 600 projectiles<sup>[14](https://bbs.robomaster.com/article/1969866)</sup>. Take size and weight limits from the current manual.
2. Compare a main and a backup design on strengths, risks, time and cost<sup>[15](https://bbs.robomaster.com/wiki/50569081/1970189)</sup>.
3. Check drawings weekly for strength, machining, assembly, wiring and maintenance<sup>[3](https://bbs.robomaster.com/article/8677)</sup>.
4. Ask control members to check wiring access, and vision members to check camera angle and computer position<sup>[16](https://bbs.robomaster.com/article/9232)</sup>.
5. 3D print parts to check assembly, but machine the tolerance-critical ones<sup>[17](../translations/mechanical/design-skills/smbu-polar-bear-experience-notes-2025/smbu-polar-bear-experience-notes-2025.pdf)</sup>.
6. Before release, have the designer, a named checker and the technical lead review each part<sup>[18](https://bbs.robomaster.com/wiki/5322089/346464)</sup>.
7. Log every later change with its date, reason and owner<sup>[19](https://bbs.robomaster.com/article/1969888)</sup>.

Review senior members too: HERO (HIT Weihai) relaxed this and got an overweight core model with interferences<sup>[20](https://bbs.robomaster.com/wiki/50445425/1969732)</sup>. If full-team reviews take too long, keep them for whole robots and core modules, as Cangxia (Fujian University of Technology) plans to do<sup>[21](https://bbs.robomaster.com/wiki/46329876/1884607)</sup>.

## Set up shared files once

- **CAD version:** Agree on one, because SolidWorks 2016 cannot open 2017 files<sup>[22](https://bbs.robomaster.com/article/5961)</sup>. Free 2027 licenses cover 2022, 2023 and 2026, for teams qualified for on-site events<sup>[23](https://bbs.robomaster.com/article/1977124)</sup>.
- **Names:** Copy ENTERPRIZE (HKUST): `CFB_3mm_` for 3 mm carbon plate, `STD_` standard, `3DP_` printed, `CNC_` machined aluminum<sup>[1](https://bbs.robomaster.com/article/766927) [24](https://bbs.robomaster.com/article/20424)</sup>.
- **Structure:** Use one top assembly with a subassembly per module<sup>[25](https://bbs.robomaster.com/article/4858)</sup>.
- **Modeling:** Fully define sketches and give every part a material<sup>[26](../translations/mechanical/design-skills/tup-mechanical-drawing-standard/tup-mechanical-drawing-standard.pdf)</sup>.
- **Versions:** Keep at least three: released for machining, installed on the robot, season archive<sup>[27](https://bbs.robomaster.com/wiki/50477308/1970108)</sup>.

Pick one storage place from the table. Do not pass CAD through chat apps, which caused version mix-ups at TARS_Go (Jilin University)<sup>[28](https://bbs.robomaster.com/article/9236)</sup>.

| Storage | Choose it when | Watch out for |
|---|---|---|
| Team file server | You want simple folders per robot<sup>[29](https://bbs.robomaster.com/article/7747)</sup> | Copy standard parts into the project, or links break<sup>[29](https://bbs.robomaster.com/article/7747)</sup> |
| GrabCAD | Teammates should review changes before syncing<sup>[30](https://bbs.robomaster.com/wiki/19139830/770058)</sup> | Make one project per robot<sup>[30](https://bbs.robomaster.com/wiki/19139830/770058)</sup> |
| SolidWorks PDM (check-out system) | You need rollback and a parts list per version<sup>[31](https://bbs.robomaster.com/article/7058)</sup> | Someone must maintain the libraries<sup>[31](https://bbs.robomaster.com/article/7058)</sup> |
| Fusion 360 team | You already use Fusion | Only the first person to open a file can save<sup>[32](https://bbs.robomaster.com/article/9218)</sup> |
| Git LFS (Git for large files) | You already use Git | Close SolidWorks first; exclude `~$` lock files<sup>[33](https://github.com/HoraceCh/26-EngBot)</sup> |

## Weigh real parts, because CAD reads low

Give each module a mass target, then replace estimates with scale readings. ArtInnov (Guangzhou Academy of Fine Arts) found its CAD mass was only 60% of the real mass, because electronics, cables and fasteners were missing<sup>[34](https://bbs.robomaster.com/article/1941530)</sup>. Correct purchased parts too: one 2026 model listed the M3508 motor with gearbox at 60.7 g instead of about 365 g<sup>[35](https://github.com/Neomelt/rm_sim_26)</sup>.

## Simulate only the parts that carry load

FEA is computer stress analysis. Use these team examples as starting loads, not standards.

| Part | Load | Accept |
|---|---|---|
| Chassis middle plate, 2022 | 80 N from gimbal (aiming mount) | Under 0.5 mm bending<sup>[36](https://bbs.robomaster.com/article/9136)</sup> |
| Gimbal side plate, 2022 | 30 N | Under 0.2 mm bending<sup>[36](https://bbs.robomaster.com/article/9136)</sup> |
| Engineer robot arm, rollover | Separately: 1000 N axial, 1000 N radial, 200 Nm torsion | Safety factor 1.5<sup>[37](https://bbs.robomaster.com/wiki/20260548/809842)</sup> |

- For palm-size or smaller plates, start with a 2 mm mesh<sup>[38](https://bbs.robomaster.com/article/7057)</sup>.
- In SolidWorks, choose 6061-T6, not the built-in "6061 alloy"<sup>[37](https://bbs.robomaster.com/wiki/20260548/809842)</sup>.
- Physically test key parts as well<sup>[39](https://bbs.robomaster.com/article/1969879)</sup>.

## Read next

- **[TUP Mechanical Drawing Standard V1.1, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-drawing-standard/tup-mechanical-drawing-standard.pdf)** `EN`: English drawing standard with modeling and assembly habits you can adopt directly.
- **[RM2025 CAD pack of official parts: referee system, motors, ESCs](https://bbs.robomaster.com/article/772526)**: CAD pack of official parts: referee system, motors and speed controllers for your shared library.
- **[Little Penguin's Experience Notes v1.2.0, Shenzhen MSU-BIT Polar Bear Team (2025)](../translations/mechanical/design-skills/smbu-polar-bear-experience-notes-2025/smbu-polar-bear-experience-notes-2025.pdf)** `EN`: English design notes on checking assembly and tolerances with prototypes before ordering.
- **[SCALE: BOM and machining file exporter for SolidWorks assemblies](https://bbs.robomaster.com/article/2004432)**: SolidWorks tool that exports parts lists and machining files sorted by process.
- **[Gazebo Harmonic sentry simulator with CAD-derived mass and inertia (2026)](https://github.com/Neomelt/rm_sim_26)**: Repository showing how wrong CAD masses were found and corrected in a sentry model.
- **[ANSYS Topology Optimization in 7 Steps (CSU FYT and USST RoboVigor, 2020)](https://bbs.robomaster.com/article/7057)**: Seven-step ANSYS tutorial in Chinese with simple mesh size and quality rules for robot plates.

<details><summary>Sources (39)</summary>

1. [RM2024 direct-drive mecanum infantry built for the tunnel (HKUST)](https://bbs.robomaster.com/article/766927), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
2. [SuperPower RM2026 season plan: knowledge handover inventory](https://bbs.robomaster.com/wiki/24617704/867862), SuperPower (Tongji University), 2026
3. [Guangzhou City Univ. of Technology Wild Wolf Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8677), 2021
4. [Fudan EGA resource review and 2026 season budget](https://bbs.robomaster.com/wiki/28708500/1263747), Xingyun (Nebula) EGA (Fudan University), 2026
5. [Team processes for new member training and progress tracking (NEUQ, RMUC 2025)](https://bbs.robomaster.com/wiki/8553954/564886), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
6. [SolidWorks tips: shortcuts, mates, drawings and modeling habits](https://bbs.robomaster.com/article/188), 2015
7. [TUP Mechanical Design Process Guide, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf), TUP, 2025
8. [Mechanical design pitfalls for new members, with engineer robot examples](https://bbs.robomaster.com/article/7814), Hongying 209 (Nanchang Hangkong University), 2021
9. [RM2026 engineer problem and fix log with version history (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638374), SuperPower (Tongji University), 2026
10. [Dongguan University of Technology ACE: 2025 Engineer Robot Technical Report](https://bbs.robomaster.com/article/761042), 2025
11. [5065-2006 Low-Cost Swerve Wheel Module: Mechanical Design, Central South Univ. Team EK (2025)](../translations/mechanical/chassis/csu-ek-swerve-module-2025/csu-ek-swerve-module-2025.pdf), 2026
12. [RM2020 Livestream 19: Machining Custom Parts](https://bbs.robomaster.com/article/7262), 2020
13. [SCALE: BOM and machining file exporter for SolidWorks assemblies](https://bbs.robomaster.com/article/2004432), SHARK (Jiangnan University, Xiake Bay Campus), 2027
14. [Ling BUG RM2026 handover review: people, code framework, robot testing](https://bbs.robomaster.com/article/1969866), Ling BUG, 2026
15. [Wild Wolf project management: requirement and design review process](https://bbs.robomaster.com/wiki/50569081/1970189), Wild Wolf (Guangzhou City University of Technology), 2026
16. [South China Normal University PIONEER: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9232), 2022
17. [Little Penguin's Experience Notes v1.2.0, Shenzhen MSU-BIT Polar Bear Team (2025)](../translations/mechanical/design-skills/smbu-polar-bear-experience-notes-2025/smbu-polar-bear-experience-notes-2025.pdf), Polar bear, 2025
18. [WDR 2025 root causes and fixes for recruiting and R&D problems](https://bbs.robomaster.com/wiki/5322089/346464), WDR (Hefei University of Technology, Xuancheng), 2025
19. [RM2026 team succession case studies: retention, recruiting and training](https://bbs.robomaster.com/article/1969888), SuperPower (Tongji University), 2026
20. [HERO 2026: project management process and lessons learned](https://bbs.robomaster.com/wiki/50445425/1969732), HERO (Harbin Institute of Technology, Weihai), 2026
21. [Robot project management: how requirements are raised and approved](https://bbs.robomaster.com/wiki/46329876/1884607), Cangxia (Fujian University of Technology), 2026
22. [RM2018 High School Winter Camp Group 14 Report: Head-to-Head Match (Runner-up)](https://bbs.robomaster.com/article/5961), 2019
23. [Free one-year SOLIDWORKS licenses for RoboMaster 2027 teams](https://bbs.robomaster.com/article/1977124), 2027
24. [RM2024 wheel-legged balancing infantry CAD and report from HKUST](https://bbs.robomaster.com/article/20424), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
25. [RM2018 Open Source Award Judging Details: Mechanical](https://bbs.robomaster.com/article/4858), 2018
26. [TUP Mechanical Drawing Standard V1.1, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-drawing-standard/tup-mechanical-drawing-standard.pdf), TUP, 2025
27. [Document and knowledge tool setup at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970108), Nebula EGA (Fudan University), 2026
28. [Jilin University TARS_Go: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9236), 2022
29. [SUSTech ARTINX 2021 Season Plan v2.0](https://bbs.robomaster.com/article/7747), 2020
30. [How SJTU Jiaolong shares CAD in GrabCAD and tracks projects in Feishu (Lark)](https://bbs.robomaster.com/wiki/19139830/770058), Jiaolong (Shanghai Jiao Tong University), 2025
31. [RM2020 Livestream 11: PDM Data Management for Team CAD Collaboration](https://bbs.robomaster.com/article/7058), 2020
32. [Guangdong University of Technology DynamicX Season Plan (RMUC 2023)](https://bbs.robomaster.com/article/9218), 2022
33. [RM2026 SPR engineer robot: SolidWorks CAD, DXF, BOM and arm/chassis firmware](https://github.com/HoraceCh/26-EngBot), 2026
34. [Robocon 2026 R1 and R2 robots: CAD and mechanical design report](https://bbs.robomaster.com/article/1941530), ArtInnov (Guangzhou Academy of Fine Arts), 2026
35. [Gazebo Harmonic sentry simulator with CAD-derived mass and inertia (2026)](https://github.com/Neomelt/rm_sim_26), 2026
36. [Huazhong University of Science and Technology Wolf Fang: RM2022 technical report](https://bbs.robomaster.com/article/9136), 2022
37. [Parallel-drive pitch joints for an engineer arm](https://bbs.robomaster.com/wiki/20260548/809842), ARTINX (Southern University of Science and Technology), 2025
38. [ANSYS Topology Optimization in 7 Steps (CSU FYT and USST RoboVigor, 2020)](https://bbs.robomaster.com/article/7057), 2020
39. [Taurus RM2026 handover report from a top-16 team](https://bbs.robomaster.com/article/1969879), Taurus (South China Agricultural University), 2026

</details>

<sub>Written from 386 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
