# Firmware structure

[Home](../README.md) › [Guides](README.md)

**In short:** Most published robot code runs on FreeRTOS, a small real-time operating system (RTOS) that runs tasks by priority, and splits hardware, module and application code into layers<sup>[1](https://github.com/HNUYueLuRM/basic_framework) [2](https://github.com/kanbudongyeyaokan/SYSU_Infantry) [3](https://github.com/no-saying/2026_zzu_engineer)</sup>. Do not write your own from zero. At ARC you may link a library such as Taproot, but you may not field a copied robot code base: [write your own robot logic and disclose the source](arc-open-designs.md). Start from [Taproot](https://gitlab.com/aruw/controls/taproot) if members can learn C++. Learn from basic_framework if they know only C, or from Meta-Embedded-NG if you have the DM-MC02 board<sup>[4](https://github.com/Northstar-Advanced-Robotics/LateralRoot-old) [1](https://github.com/HNUYueLuRM/basic_framework) [5](https://github.com/Meta-Team/Meta-Embedded-NG)</sup>. Get the safety stops working before you tune anything, and train every member on the framework, because shared code splits into versions when training lags<sup>[6](https://bbs.robomaster.com/wiki/50477308/1970101)</sup>.

## Pick a framework by language and board

New teams should choose from the first three rows. Type A and Type C are RoboMaster control boards.

| Option | Choose it when | What it gives you | Watch out for |
|---|---|---|---|
| [Taproot](https://gitlab.com/aruw/controls/taproot), ARUW (University of Washington) | You want C++ and a [public tutorial](https://michigan-arc.github.io/taproot-tutorial/), on a Type A or C board<sup>[4](https://github.com/Northstar-Advanced-Robotics/LateralRoot-old) [7](https://github.com/stevenj05/E404-Robomaster)</sup> | One codebase for every robot type<sup>[8](https://github.com/Northstar-Advanced-Robotics/northstar-robomaster)</sup> | GPL-3.0 license; ARUW asks users to publish their code<sup>[4](https://github.com/Northstar-Advanced-Robotics/LateralRoot-old)</sup> |
| basic_framework, YueLu (Hunan University) | You know C and use a C board<sup>[1](https://github.com/HNUYueLuRM/basic_framework)</sup> | NYU Shanghai's version has English docs<sup>[9](https://github.com/AlanZhu2006/nyush_rm_control)</sup> | NYU Shanghai's hero file is unfinished, and it has no power or heat limits ([code tour](../notes/code-tours/alanzhu2006-nyush-rm-control.md)). Compiler does not check message types<sup>[10](https://github.com/qorixkk/f4)</sup> |
| Meta-Embedded-NG, Meta (ZJU-UIUC Institute, Zhejiang University) | You use the DM-MC02 (STM32H723 chip)<sup>[5](https://github.com/Meta-Team/Meta-Embedded-NG)</sup> | Same layers and messages as basic_framework<sup>[5](https://github.com/Meta-Team/Meta-Embedded-NG)</sup> | Create `build/` first; no HT or LK motor drivers<sup>[5](https://github.com/Meta-Team/Meta-Embedded-NG)</sup> |
| LibXR with XRobot | You have many robots or chip types<sup>[11](https://github.com/xrobot-org/libxr) [12](https://github.com/QDU-Robomaster/bsp-dev-c)</sup> | WDR (Hefei UT, Xuancheng) moved its 2027 sentry to it<sup>[13](https://bbs.robomaster.com/wiki/86858058/2009412)</sup> | Everyone needs the same tool version<sup>[14](https://github.com/xrobot-org/XRobot) [15](https://github.com/xrobot-org/LibXR_CppCodeGenerator)</sup> |
| Mambo, on Zephyr RTOS | You switch between A, C and DM-MC02 boards<sup>[16](https://github.com/ttwards/mambo)</sup> | Builds in a browser, nothing to install<sup>[16](https://github.com/ttwards/mambo)</sup> | Other boards need Linux or WSL<sup>[16](https://github.com/ttwards/mambo)</sup> |
| RMCS, Alliance (NJUST) | You have strong Linux and ROS 2 (robot software) members<sup>[17](https://bbs.robomaster.com/article/1938302)</sup> | 1 kHz control on the onboard computer, one program for all robots<sup>[18](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)</sup> | South China Normal gave up its own PC-only attempt in 2022<sup>[19](https://bbs.robomaster.com/article/9232)</sup> |

**How the layers work:** In basic_framework, chassis, gimbal (aiming mount) and shooter code only publish and read messages, so you can change one without breaking the rest<sup>[1](https://github.com/HNUYueLuRM/basic_framework)</sup>. In Taproot, a subsystem owns the hardware of one mechanism, a command says what it does, and a scheduler lets only one command use a subsystem at a time ([tutorial chapter](https://github.com/Michigan-ARC/taproot-tutorial/blob/main/03-command-based-architecture.md), [Northstar's explanation](https://northstar-advanced-robotics.github.io/northstar-robomaster/)).

**Do you need an RTOS?** Usually yes: in a single loop, one slow step stalls everything, so SuperPower (Tongji) chose FreeRTOS<sup>[20](https://bbs.robomaster.com/wiki/36312070/1638380)</sup>. Without one, keep every step short, as ARTINX (SUSTech) does in a 1 ms interrupt<sup>[21](https://bbs.robomaster.com/article/55220)</sup>.

## Start with these rates and timeouts

A timeout is how long data may be missing before the code treats the device as offline.

| Item | Teams use |
|---|---|
| Motion sensor (IMU) and motor control | 1 kHz<sup>[10](https://github.com/qorixkk/f4) [22](https://github.com/Misaka21/RMEC) [23](https://github.com/QianmoNai/RM2026_hero_up_board_code)</sup> |
| Chassis, gimbal and shooter logic | 200 to 500 Hz<sup>[10](https://github.com/qorixkk/f4) [23](https://github.com/QianmoNai/RM2026_hero_up_board_code) [24](https://github.com/MahadiAlif/Robot-Control-System)</sup> |
| Offline device check | 20 to 100 Hz<sup>[25](https://github.com/MermaidFAR/H7_BSP) [10](https://github.com/qorixkk/f4) [26](https://github.com/HebutMas/mas_embedded_threadx)</sup> |
| Remote control timeout | 100 ms in several projects<sup>[27](https://github.com/HKUAstar/control-training-template) [28](https://github.com/QDU-Robomaster/DR16) [29](https://github.com/HKUAstar/rust-embedded-examples)</sup>; 30 ms in one<sup>[30](https://bbs.robomaster.com/wiki/79756928/2000054)</sup> |
| Motor feedback timeout | 10 to 100 ms<sup>[30](https://bbs.robomaster.com/wiki/79756928/2000054) [29](https://github.com/HKUAstar/rust-embedded-examples) [31](https://github.com/UESTC-LIMITI-RM/NERV)</sup> |
| Board-to-board timeout | 20 to 100 ms<sup>[32](https://github.com/SCNU-Vanguard/HalfHelmBase) [33](https://github.com/SCNU-Vanguard/TurtleBase)</sup> |

Give the IMU, motor control and CAN (the motor data bus) tasks the highest priorities, and offline checks a low one<sup>[25](https://github.com/MermaidFAR/H7_BSP) [26](https://github.com/HebutMas/mas_embedded_threadx)</sup>. Check your RTOS's numbering: in ThreadX, the lower number wins<sup>[26](https://github.com/HebutMas/mas_embedded_threadx)</sup>.

## Build it in this order

1. Run one motor alone. In basic_framework, replace `RoboInit()` with `BSPInit()` and start only that module<sup>[34](https://github.com/TUT-TeamNirvana/basic_framework_LIF)</sup>.
2. Put each robot's CAN IDs, motor directions, control gains and dimensions in its own header file<sup>[9](https://github.com/AlanZhu2006/nyush_rm_control)</sup>.
3. Let control code only store motor outputs, and let one task send them all<sup>[2](https://github.com/kanbudongyeyaokan/SYSU_Infantry)</sup>.
4. Add the safety stops below, then prove them: lift the wheels, cut communication and confirm that the motors stop<sup>[35](https://github.com/Devid-hui/RM-ball-sweeper)</sup>.
5. Share only the newest value for control targets, but queue events that must all be handled<sup>[36](https://bbs.robomaster.com/article/1985555)</sup>.
6. Test logic on a PC before it reaches the robot, as Artisans (Anhui Institute of Information Technology) does for its 2027 dart launcher<sup>[37](https://bbs.robomaster.com/wiki/78920236/1982369)</sup>.
7. Build every robot after each change to shared code<sup>[38](https://github.com/njupt-robomasters/rmpp) [39](https://github.com/XDU-IRobot/embedded-2026)</sup>.

## Make every failure stop the robot

- **Remote lost:** zero the outputs, and require a deliberate switch action to enable them again<sup>[27](https://github.com/HKUAstar/control-training-template)</sup>.
- **Motor disabled:** send the zero command over CAN. Clearing it in memory does not stop the motor<sup>[27](https://github.com/HKUAstar/control-training-template)</sup>.
- **Loads that can fall:** support them, because zero output is not a brake<sup>[40](https://github.com/BAOXI11/CBoard_Omni_Chassis) [27](https://github.com/HKUAstar/control-training-template)</sup>.
- **Program frozen:** feed the watchdog (automatic reset timer) only while the control loop runs<sup>[41](https://github.com/dan-n0103/GM6020-sin-track)</sup>. Test it: TDT's (Northeastern University, China) 2021 sentry stopped mid-match when its board froze and the watchdog failed<sup>[42](https://bbs.robomaster.com/article/8531)</sup>.
- **Whole link lost:** fit a physical emergency stop or power cut, because C620 motor controllers may keep their last current<sup>[43](https://github.com/CoffeeCat0667/RoboMaster2027_Michael)</sup>. [Forum replies say that they stop](troubleshooting/motors-escs.md#pwm-and-friction-wheels), so test yours with the wheels lifted.
- **Neutral remote data:** keep the robot still. VT03/VT13 receivers send neutral values at inspection and before matches<sup>[44](https://bbs.robomaster.com/wiki/16835401/715201)</sup>. Check the current manual.

## Fix these common mistakes

- **Motors run wild when powered after the board:** send zero current to offline motors, as NUAA did in 2022<sup>[45](https://bbs.robomaster.com/article/9155)</sup>.
- **No serial data on STM32H723:** DMA1 and DMA2 (hardware data copying) cannot reach DTCM memory. Put their buffers in a non-cacheable region at 0x24000000<sup>[46](https://bbs.robomaster.com/article/55648) [25](https://github.com/MermaidFAR/H7_BSP)</sup>.
- **CubeMX (ST's setup tool) deletes your code:** keep it in separate files called from USER CODE blocks<sup>[47](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C) [48](https://github.com/mor0koshi/dinosaur_library)</sup>.
- **Sensor data lost:** CUBOT (China University of Mining and Technology) waited on a serial send every 1 ms. Sending by DMA fixed it<sup>[49](https://bbs.robomaster.com/wiki/40640484/1706236)</sup>.
- **Calibration or bootloader gone:** flash with Erase Sectors, not full chip erase<sup>[50](https://github.com/Neikos096/STU-Infinity-RM-Infantry-Control) [51](https://github.com/Junglece/dji-dev)</sup>.
- **Wrong robot flashed:** always name the robot. ThornBots' (Rose-Hulman) build defaults to engineer, Meta-Embedded-NG's to sentry<sup>[52](https://github.com/Thornbots/MCBV3) [5](https://github.com/Meta-Team/Meta-Embedded-NG)</sup>.

## Read next

- **[Michigan ARC step-by-step Taproot tutorial](https://michigan-arc.github.io/taproot-tutorial/)** `EN`: Eight chapters, from setup to chassis power limiting. ARUW's [template project](https://github.com/uw-advanced-robotics/taproot-template-project) gives you an empty code base for an A or C board.
- **[NYU Shanghai robot firmware based on basic_framework, English docs](https://github.com/AlanZhu2006/nyush_rm_control)** `EN`: basic_framework for the C board with English docs and one settings header per robot.
- **[Meta-Embedded-NG: sentry and infantry firmware for the DaMiao DM-MC02 board](https://github.com/Meta-Team/Meta-Embedded-NG)**: English build guide and code for basic_framework on the DM-MC02 board.
- **[ARUW main robot control code (aruw-mcb)](https://github.com/uw-advanced-robotics/aruw-mcb)** `EN`: Full English robot code from ARUW, with hardware, unit test and simulator builds.
- **[ZLLC RM2027 firmware framework on STM32H723 with FreeRTOS](https://github.com/ZLLC-NEUQ/ZLLC_2027)**: Compares one team's bare-metal and FreeRTOS firmware, with gains and costs (Chinese).
- **[RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)** `EN`: English translation explaining how RMCS runs all control on the onboard computer.

<details><summary>Sources (52)</summary>

1. [YueLu basic_framework: C firmware framework for RoboMaster robots](https://github.com/HNUYueLuRM/basic_framework), YueLu (Hunan University), 2023
2. [SYSU 2026 infantry firmware framework (STM32F407, FreeRTOS)](https://github.com/kanbudongyeyaokan/SYSU_Infantry), Sun Yat-sen University, 2026
3. [RM2026 engineer robot firmware for STM32H723 (three boards)](https://github.com/no-saying/2026_zzu_engineer), Zhongzhou Zhulong (Zhengzhou University), 2026
4. [LateralRoot (old): Northstar's fork of the Taproot control library](https://github.com/Northstar-Advanced-Robotics/LateralRoot-old), Northstar (University of Minnesota), 2026
5. [Meta-Embedded-NG: sentry and infantry firmware for the DaMiao DM-MC02 board](https://github.com/Meta-Team/Meta-Embedded-NG), Meta (ZJU-UIUC Institute, Zhejiang University), 2026
6. [Technical handover and the EGAdapter firmware rewrite at Fudan](https://bbs.robomaster.com/wiki/50477308/1970101), EGA (Fudan University), 2026
7. [E404 robot firmware built on the Taproot template](https://github.com/stevenj05/E404-Robomaster), 2026
8. [Northstar robot firmware on Taproot](https://github.com/Northstar-Advanced-Robotics/northstar-robomaster), Northstar (University of Minnesota Twin Cities), 2027
9. [NYU Shanghai robot firmware based on basic_framework, English docs](https://github.com/AlanZhu2006/nyush_rm_control), NYUSH Robotics Club (NYU Shanghai), 2026
10. [C++20 robot control framework for the DJI C board, based on HNU basic_framework](https://github.com/qorixkk/f4), 2026
11. [LibXR: C++ hardware and OS abstraction layer for MCUs and Linux](https://github.com/xrobot-org/libxr), WEILAI (Qingdao University), 2026
12. [LibXR / XRobot board support package for the RoboMaster Type C board](https://github.com/QDU-Robomaster/bsp-dev-c), Qingdao University RoboMaster team, 2026
13. [WDR 2027 tunnel-passing sentry design](https://bbs.robomaster.com/wiki/86858058/2009412), Wandering (Hefei University of Technology, Xuancheng), 2027
14. [XRobot: module manager and code generator for LibXR robot firmware](https://github.com/xrobot-org/XRobot), WEILAI (Qingdao University), 2026
15. [LibXR code generator for STM32 CubeMX projects](https://github.com/xrobot-org/LibXR_CppCodeGenerator), 2026
16. [Mambo: Zephyr RTOS module for robot controllers (RoboMaster A/C, DM MC02)](https://github.com/ttwards/mambo), 2026
17. [Self-leveling dart launcher base with four independent Z axes](https://bbs.robomaster.com/article/1938302), Alliance (Nanjing University of Science and Technology), 2026
18. [RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf), Alliance, 2026
19. [South China Normal University PIONEER: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9232), 2022
20. [RM2026 engineer firmware architecture on STM32 and FreeRTOS (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638380), SuperPower (Tongji University), 2026
21. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
22. [RMEC: C++17 firmware framework for STM32F407 robots](https://github.com/Misaka21/RMEC), 2026
23. [RM2026 hero gimbal board firmware for DM-MC02 (STM32H723)](https://github.com/QianmoNai/RM2026_hero_up_board_code), FZSD (Fuzhou University), 2026
24. [STM32 and Jetson Nano firmware for standard, sentry and balancing robots](https://github.com/MahadiAlif/Robot-Control-System), 2026
25. [CAT_BSP (H7_BSP): STM32H7 FreeRTOS framework for the Damiao DM-MC02 board](https://github.com/MermaidFAR/H7_BSP), 2026
26. [HEBUT MAS ThreadX firmware framework for all robot types](https://github.com/HebutMas/mas_embedded_threadx), Mas robot (Hebei University of Technology), 2026
27. [HKU gimbal control training assignment in Rust (DM-MC02 board)](https://github.com/HKUAstar/control-training-template), Herkules (University of Hong Kong), 2027
28. [DR16 receiver module for LibXR firmware](https://github.com/QDU-Robomaster/DR16), WEILAI (Qingdao University), 2026
29. [Embassy Rust examples for the RoboMaster Type C board](https://github.com/HKUAstar/rust-embedded-examples), 2026
30. [New member training stages and selection tests by technical group](https://bbs.robomaster.com/wiki/79756928/2000054), Mas robot (Hebei University of Technology), 2027
31. [NERV: C library for motors, chassis and gimbals on STM32H7](https://github.com/UESTC-LIMITI-RM/NERV), LIMITI (University of Electronic Science and Technology of China), 2026
32. [SCNU 2026 lower-board controller for a 2-steer, 2-omni infantry](https://github.com/SCNU-Vanguard/HalfHelmBase), VANGUARD (South China Normal University, Foshan Campus), 2026
33. [TurtleBase: lower-board controller for a dual-board sentry](https://github.com/SCNU-Vanguard/TurtleBase), VANGUARD (South China Normal University, Foshan Campus), 2027
34. [Team Nirvana fork of the YueLu basic_framework for STM32F407](https://github.com/TUT-TeamNirvana/basic_framework_LIF), Team Nirvana (TUT), 2026
35. [Robot that finds and sweeps up 17 mm projectiles from the field](https://github.com/Devid-hui/RM-ball-sweeper), 2026
36. [RM2026 drone gimbal and shooter firmware for the DM-MC02 board](https://bbs.robomaster.com/article/1985555), RCS (Xiamen University), 2026
37. [Rubber-band dart launcher design for RMUC 2027](https://bbs.robomaster.com/wiki/78920236/1982369), Artisans (Anhui Institute of Information Technology), 2027
38. [RMPP: NJUPT Potential robot firmware for STM32F407 boards](https://github.com/njupt-robomasters/rmpp), Potential (Nanjing University of Posts and Telecommunications), 2026
39. [Xidian IRobot 2026 season firmware monorepo for STM32F407 C boards](https://github.com/XDU-IRobot/embedded-2026), IRobot (Xidian University), 2026
40. [Three-wheel and four-wheel omni chassis firmware for the DJI Type C board](https://github.com/BAOXI11/CBoard_Omni_Chassis), 2026
41. [GM6020 sine position and speed tracking on STM32F427](https://github.com/dan-n0103/GM6020-sin-track), 2026
42. [Northeastern University TDT: Season Summary Document (2021)](https://bbs.robomaster.com/article/8531), 2021
43. [Michael: C++ controller for a dual-arm RM2027 robot with web console](https://github.com/CoffeeCat0667/RoboMaster2027_Michael), 2027
44. [VT03 and VT13 video link: how to use them at competition venues](https://bbs.robomaster.com/wiki/16835401/715201), 2025
45. [RMUC 2022 Full Technical Report, Nanjing Univ. of Aeronautics and Astronautics](https://bbs.robomaster.com/article/9155), 2022
46. [STM32H7 Tutorial 3: SRAM Regions and Fixing DMA1/2 Access to TCM](https://bbs.robomaster.com/article/55648), 2024
47. [STM32F103 training exercises: I2C OLED, DMA serial and servo PWM](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C), 2027
48. [dinosaur_library: STM32 HAL library for M3508/M2006 motors, SBUS, encoders and CAN](https://github.com/mor0koshi/dinosaur_library), 2026
49. [CUBOT 2026 engineer problem log: climbing, motor overheating and UART faults](https://bbs.robomaster.com/wiki/40640484/1706236), CUBOT (China University of Mining and Technology), 2026
50. [Dual C-board infantry firmware with browser control console](https://github.com/Neikos096/STU-Infinity-RM-Infantry-Control), Infinity (Shantou University), 2026
51. [C-board firmware set with bootloader, omni infantry apps and motor test page](https://github.com/Junglece/dji-dev), 2026
52. [ThornBots MCBV3: Taproot firmware for infantry, hero, sentry and engineer](https://github.com/Thornbots/MCBV3), Thornbots (Rose-Hulman Institute of Technology), 2026

</details>

<sub>Written from 1151 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
