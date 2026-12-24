# Supercapacitors

[Home](../README.md) › [Guides](README.md)

**In short:** A supercapacitor module stores spare chassis power and releases it for sprints; WDR (HFUT Xuancheng) got 200 W extra for about 5 seconds<sup>[1](../translations/electrical/supercapacitors/hfut-xuancheng-wdr-cot-supercap-2026/hfut-xuancheng-wdr-cot-supercap-2026.pdf)</sup>. Recent designs from ENTERPRIZE (HKUST), Fudan and RCS (Xiamen) use a bidirectional four-switch buck-boost, a converter that moves power both ways at any bank voltage<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf) [3](https://bbs.robomaster.com/wiki/28708500/1263733) [4](https://bbs.robomaster.com/wiki/79252748/1990235)</sup>. Learn from HKUST's open RM2024 controller, not the harder-to-debug 2025 version<sup>[5](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging)</sup>. ARC bans verbatim copies and third-party supercapacitor control boards, so [design your own board and firmware](arc-open-designs.md) and disclose your sources. Spend your time on the bank (the cells in series), protection and testing, because copies also fail: Mas robot's had a 50% chance of working on the field<sup>[6](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf)</sup>.

## Check the 2027 limits before buying parts
These limits change, so check the current manual.

- **Energy:** one module per ground robot, at most 2000 J nominal (½ × capacitance × rated voltage²) and 2200 J measured<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Current:** at most 15 A, peak and continuous, through the referee's capacitor management module<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Older designs may assume the 2025 limit of 30 A peak<sup>[8](https://bbs.robomaster.com/wiki/8337157/714992)</sup>.
- **Wiring:** bank, then management module, then your controller<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. The module's data cable goes to CAN1 on the power management module<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **No capacitors:** at ARC, hero, engineer, infantry and sentry robots still need the management module ([rule S135](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=63)). At DJI's 2027 events, heavy, standard and sentry robots need it<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Inspection:** bring out an XT30 (power plug) female lead at least 100 mm long<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. The bank is discharged below 1 V, and an abnormally fast voltage drop fails<sup>[7](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Choose a controller: learn from the four-switch design

| Layout | Choose when | Reported numbers | Watch out for |
|---|---|---|---|
| Four-switch, parallel to the chassis | Default | HKUST 2024: up to 24 V at 15 A, about 97.5% peak efficiency, under 100 yuan<sup>[9](https://bbs.robomaster.com/wiki/4580/54127) [10](https://bbs.robomaster.com/wiki/4580/54127)</sup> | Chassis firmware must also limit motor power<sup>[9](https://bbs.robomaster.com/wiki/4580/54127)</sup> |
| Half bridge | A 21 V bank is enough | Stellaris (Guilin University of Technology): 150 W, 96%, about 90 yuan<sup>[11](https://bbs.robomaster.com/article/715177) [12](https://bbs.robomaster.com/article/714505)</sup> | Can feed a robot the referee cut off; add a series switch<sup>[13](https://bbs.robomaster.com/article/426424)</sup> |
| Two-phase | Your team is experienced | Over 96.5% efficiency<sup>[14](https://bbs.robomaster.com/wiki/26543070/1130797)</sup> | Complex control and board layout<sup>[14](https://bbs.robomaster.com/wiki/26543070/1130797)</sup> |
| Bank wired straight to motors | You cannot build a converter | Hunan 2023: easier, recovers braking energy<sup>[15](https://bbs.robomaster.com/article/9424)</sup> | Below 12 V, motor controllers may shut down<sup>[16](https://github.com/Meta-Team/Datasheets) [17](https://bbs.robomaster.com/wiki/697214/8869)</sup> |

HKUST's parallel layout lets the chassis keep driving on referee power if the module fails and is cut off<sup>[9](https://bbs.robomaster.com/wiki/4580/54127)</sup>. You rarely need two phases: one can handle about 600-700 W<sup>[18](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf)</sup>, while 15 A from a full 29 V bank is only 435 W<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup>.

## Pick a bank that fits your controller

| Cells in series | Nominal rating | Choose when |
|---|---|---|
| 7 of 3.0 V, 60 F | 21 V, 1890 J<sup>[19](https://bbs.robomaster.com/article/43367)</sup> | Your board follows the RM2024 design and you want fewer cells<sup>[9](https://bbs.robomaster.com/wiki/4580/54127) [19](https://bbs.robomaster.com/article/43367)</sup> |
| 9 of 2.7 V, 60 F | 24.3 V, 1968 J<sup>[19](https://bbs.robomaster.com/article/43367)</sup> | You want a common size<sup>[20](https://bbs.robomaster.com/wiki/8559423/566214)</sup>; charge to 24 V or less on the RM2024 board<sup>[9](https://bbs.robomaster.com/wiki/4580/54127)</sup> |
| 10 of 3.0 V, 44 F | 30 V, 1980 J<sup>[21](https://bbs.robomaster.com/wiki/86243714/1988277)</sup> | You need the most power and your controller is rated for this voltage<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |

- **Expect less than nominal.** At 200 W, 7-cell banks from six brands gave 1182 J (Jierong) to 1476 J (YMIN)<sup>[22](https://donotfreeze.github.io/robomaster/supercap-bank-test-report/)</sup>.
- **Test every batch.** The same cell from one shop gave banks of 1500 J and almost 2000 J<sup>[22](https://donotfreeze.github.io/robomaster/supercap-bank-test-report/)</sup>.
- **Start with passive balancing**, simple circuits that drain overfull cells. Jilin dropped active balancing for 2027 after many failures<sup>[23](https://bbs.robomaster.com/wiki/78919082/1974226)</sup>; PHOENIX still uses it for fast cycling<sup>[24](https://bbs.robomaster.com/wiki/78938361/2012706)</sup>.
- **Replace banks every 2 to 3 years.** Five used banks fell from 2200 J to 1700-1800 J in about 15 months<sup>[25](https://bbs.robomaster.com/article/9634)</sup>.

## Check that your board has these protections

| Problem | What to build in |
|---|---|
| Bank unplugged while charging | Overvoltage protection on both sides; a Pacific Spirit (UBC) prototype burned without it<sup>[18](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf)</sup> |
| Internal short | 20 A fast fuses, placed so the chassis stays powered<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |
| Capacitors feed a robot the referee cut off | Stop when chassis voltage falls below 18 V, or 15 V on wheel-legged robots<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |
| Surge at power-on | Start with duty cycle = bank voltage ÷ chassis voltage<sup>[9](https://bbs.robomaster.com/wiki/4580/54127)</sup> |
| Power limit jumps by up to 100 W | Low-pass filter the limit; ARTINX (SUSTech) had smoke without it<sup>[26](https://bbs.robomaster.com/article/55220)</sup> |
| CAN (data bus) lost | After 500 ms, use a safe power target; HKUST chose 37 W in 2025<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |
| Bank nearly empty | Reduce current below 10 V, stop near 5 V<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |
| No room for braking energy | Stop charging near 90%, except before fights or jumps<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup> |

## Build and test in this order
Work with an experienced member: Stellaris rates this job as dangerous as machining<sup>[27](https://bbs.robomaster.com/article/43609)</sup>. Never short the bank.

1. Check soldering and flash the firmware<sup>[28](https://github.com/GKD-RM-Lab/SuperCap_GKD)</sup>. Then limit the supply to 0.1 A, raise it from about 4 V and check each onboard supply voltage<sup>[29](../translations/electrical/supercapacitors/hkust-supercap-power-board-user-guide-2025/hkust-supercap-power-board-user-guide-2025.pdf)</sup>.
2. Calibrate voltage, then current, before connecting a bank<sup>[28](https://github.com/GKD-RM-Lab/SuperCap_GKD)</sup>. Every board needs its own coefficients<sup>[30](https://bbs.robomaster.com/article/1937985)</sup>.
3. Tune the current loop, then the power loop, then test CAN<sup>[28](https://github.com/GKD-RM-Lab/SuperCap_GKD)</sup>.
4. Test each BW6103 (cell drain chip) before fitting cells; it should trigger at 2.93-2.98 V<sup>[31](https://bbs.robomaster.com/article/760959)</sup>.
5. Set the charge voltage for your cell count and rating<sup>[32](../translations/electrical/supercapacitors/njust-supercap-controller-2026/njust-supercap-controller-2026.pdf)</sup>. Charge slowly the first time: HKUST uses 1 A, and voltage should rise evenly over about 2 minutes<sup>[31](https://bbs.robomaster.com/article/760959)</sup>.
6. Run motor tests from a battery, because a bench supply cannot absorb returned current<sup>[29](../translations/electrical/supercapacitors/hkust-supercap-power-board-user-guide-2025/hkust-supercap-power-board-user-guide-2025.pdf)</sup>.
7. Test collisions, vibration and drops. HERO (HIT Weihai) reports zero failures in 2026 after such tests<sup>[33](https://bbs.robomaster.com/wiki/50445425/1969731)</sup>.

Start when the season starts<sup>[34](https://bbs.robomaster.com/wiki/697214/5407)</sup>. A full line-up with spares needs about 8 controllers<sup>[2](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)</sup>.

## Read next

- **[RM2024 supercapacitor controller, hardware and firmware](https://github.com/hkustenterprize/RM2024-SuperCapacitorController)**: Start here: open hardware and STM32F334 firmware for HKUST's RM2024 controller, the design to learn from before you draw your own.
- **[Supercapacitor and Wireless Charging System Technical Report, HKUST ENTERPRIZE (2025)](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf)** `EN`: Full English report on part choices, control loops, protection limits, bank design and costs. Read it to understand why the protections exist.
- **[Supercapacitor bank test report: six cell brands compared for RoboMaster](https://donotfreeze.github.io/robomaster/supercap-bank-test-report/)**: Measured energy and resistance for six cell brands. Use it to choose cells and plan your own bank test.
- **[Supercapacitor and Wireless Charging Power Board User Guide, HKUST ENTERPRIZE (2025)](../translations/electrical/supercapacitors/hkust-supercap-power-board-user-guide-2025/hkust-supercap-power-board-user-guide-2025.pdf)** `EN`: English step-by-step first power-on and debugging guide. It covers HKUST's 2025 board, so adapt the voltages to yours.
- **[RM2025 compact 1980 J supercapacitor bank that fits in the armor bracket](https://bbs.robomaster.com/article/760959)**: Compact 1980 J bank with assembly steps and test thresholds. Its armor-bracket fit does not work with 2027 armor, and its 28.5 V charge is above the RM2024 controller's 24 V limit.
- **[Supercapacitor Technical Report, Team Pacific Spirit (RM2024)](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf)** `EN`: English report on a two-phase design, with protection thresholds and a real burn-out explained. Best for experienced teams.

<details><summary>Sources (34)</summary>

1. [RM2026 COT Valley Current Mode Supercapacitor Controller (HFUT Xuancheng, WDR)](../translations/electrical/supercapacitors/hfut-xuancheng-wdr-cot-supercap-2026/hfut-xuancheng-wdr-cot-supercap-2026.pdf), Wandering, 2026
2. [Supercapacitor and Wireless Charging System Technical Report, HKUST ENTERPRIZE (2025)](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf), ENTERPRIZE, 2025
3. [Fudan EGA wheel-legged infantry design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263733), EGA (Fudan University), 2026
4. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027
5. [RM2025 supercapacitor controller with integrated wireless charging](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
6. [Chassis Power Control Algorithm for All Configurations, Mas robot (2026 pre-release)](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf), 2026
7. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
8. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.2.0](https://bbs.robomaster.com/wiki/8337157/714992), 2025
9. [HKUST ENTERPRIZE RM2024 Supercapacitor Controller: Full Hardware and Software Report V1.1](https://bbs.robomaster.com/wiki/4580/54127), 2024
10. [RM2024 supercapacitor controller, full hardware and firmware release](https://bbs.robomaster.com/wiki/4580/54127), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
11. [User manual for the RM2025 Supercapacitor Module Plus](https://bbs.robomaster.com/article/715177), Stellaris (Guilin University of Technology), 2025
12. [Supercapacitor controller Plus: hardware design with remote voltage sensing](https://bbs.robomaster.com/article/714505), Stellaris (Guilin University of Technology), 2025
13. [Supercapacitor controller Lite and Plus: STM32G4 C library and guide](https://bbs.robomaster.com/article/426424), Stellaris (Guilin University of Technology), 2025
14. [RM2026 sentry design options and chassis comparison](https://bbs.robomaster.com/wiki/26543070/1130797), Zhuxi (Xiangtan University), 2026
15. [Infantry Robot Technical Report, Hunan University Yuelu (RM2023)](https://bbs.robomaster.com/article/9424), 2023
16. [Supercapacitor Constant-Power Control Board User Guide](https://github.com/Meta-Team/Datasheets), 2024
17. [RMUL 2022 Heilongjiang exchange talk 3: hardware design and supercapacitors](https://bbs.robomaster.com/wiki/697214/8869), WINGS OF DREAM (Harbin Engineering University), 2022
18. [Supercapacitor Technical Report, Team Pacific Spirit (RM2024)](../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf), 2026
19. [Supercapacitor bank, 7 x 3 V 60 F, with plug-in balancing board](https://bbs.robomaster.com/article/43367), Stellaris (Guilin University of Technology), 2024
20. [Two-board supercapacitor module for the RM2025 hero](https://bbs.robomaster.com/wiki/8559423/566214), RCS (Xiamen University), 2025
21. [HERO 2027 infantry technical design and parts selection](https://bbs.robomaster.com/wiki/86243714/1988277), HERO (Harbin Institute of Technology, Weihai), 2027
22. [Supercapacitor bank test report: six cell brands compared for RoboMaster](https://donotfreeze.github.io/robomaster/supercap-bank-test-report/), Qunxing (Guilin University of Technology)
23. [RM2027 tunnel-capable infantry design: omni vs steering-wheel chassis](https://bbs.robomaster.com/wiki/78919082/1974226), TARS Go (Jilin University), 2027
24. [Tunnel-crossing sentry design for RMUC 2027: folding head, control and vision](https://bbs.robomaster.com/wiki/78938361/2012706), PHOENIX (Hangzhou Dianzi University), 2027
25. [Supercapacitor bank test: six brands of 3 V 60 F cells compared](https://bbs.robomaster.com/article/9634), Stellaris (Guilin University of Technology), 2025
26. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
27. [Learning roadmap for new electrical team members](https://bbs.robomaster.com/article/43609), Stellaris (Guilin University of Technology), 2024
28. [RM2025 supercapacitor controller based on the HKUST design, with bring-up guide](https://github.com/GKD-RM-Lab/SuperCap_GKD), GKD (Southwest University), 2025
29. [Supercapacitor and Wireless Charging Power Board User Guide, HKUST ENTERPRIZE (2025)](../translations/electrical/supercapacitors/hkust-supercap-power-board-user-guide-2025/hkust-supercap-power-board-user-guide-2025.pdf), ENTERPRIZE, 2025
30. [LinkZap: automatic calibration system for supercapacitor boards](https://bbs.robomaster.com/article/1937985), VGD (Chang'an University), 2026
31. [RM2025 compact 1980 J supercapacitor bank that fits in the armor bracket](https://bbs.robomaster.com/article/760959), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
32. [NJUST Alliance Supercapacitor Controller with Digital Peak Current Control (RM2026)](../translations/electrical/supercapacitors/njust-supercap-controller-2026/njust-supercap-controller-2026.pdf), Alliance, 2026
33. [HERO 2026: robot quality control from design review to maintenance](https://bbs.robomaster.com/wiki/50445425/1969731), HERO (Harbin Institute of Technology, Weihai), 2026
34. [Supercapacitor module design guide and Q&A (2019 forum round table)](https://bbs.robomaster.com/wiki/697214/5407), TDT (Northeastern University, China), 2019

</details>

<sub>Written from 1020 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
