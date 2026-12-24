# Choosing a controller board

[Home](../README.md) › [Guides](README.md)

**In short:** For a new robot, start with the DM-MC02, a ready-made DAMIAO board with three CAN ports (CAN is the wiring that links motors to the controller)<sup>[1](https://github.com/yssickjgd/damiao_mc02_bsp)</sup>. SuperPower (Tongji), VGD (Chang'an) and TARS Go (Jilin) chose it for 2027, with DJI's RoboMaster C board as backup<sup>[2](https://bbs.robomaster.com/wiki/79476243/2198835) [3](https://bbs.robomaster.com/wiki/79795306/1995016) [4](https://bbs.robomaster.com/wiki/78919082/1974226)</sup>. Use the C board for training and simple robots, because it has only two CAN buses<sup>[5](https://bbs.robomaster.com/article/557395)</sup>. Design your own board only when you can name what the DM-MC02 lacks. ARC teams: we read DJI boards as allowed, but ask ARC before you buy a DM-MC02, because it must pass the [off-the-shelf test](arc-open-designs.md#third-party-parts).

## Pick a ready-made board

| Board (chip) | Choose it when | Numbers | Watch out for |
|---|---|---|---|
| DM-MC02 (STM32H723) | New robot, many motors | 3 CAN, 4 PWM (servo) outputs, 12-24 V<sup>[1](https://github.com/yssickjgd/damiao_mc02_bsp)</sup>; about 200 yuan<sup>[2](https://bbs.robomaster.com/wiki/79476243/2198835)</sup> | More work to adapt drivers than on the C board<sup>[6](https://bbs.robomaster.com/wiki/26543070/1132120)</sup> |
| RoboMaster C (STM32F407) | Training, few motors, backup | 2 CAN, 7 PWM, 8-28 V<sup>[5](https://bbs.robomaster.com/article/557395) [7](https://bbs.robomaster.com/wiki/20204847/809947)</sup>; 369 yuan in a 2022 plan<sup>[8](https://bbs.robomaster.com/article/8763)</sup> | No analog input pins<sup>[9](https://bbs.robomaster.com/wiki/78920236/1982369)</sup> |
| RoboMaster A (STM32F427) | You already own one | 2 CAN, 16 PWM, 26 V maximum<sup>[5](https://bbs.robomaster.com/article/557395) [10](https://bbs.robomaster.com/wiki/20204847/814345)</sup> | Plugging in live power can damage it<sup>[11](https://bbs.robomaster.com/article/760616)</sup>; gimbal angle drifts<sup>[12](https://bbs.robomaster.com/article/9155)</sup> |

## Count CAN devices before you buy

- **Typical totals:** Alliance (NJUST) counted 13-18 devices on infantry and sentry, 20 on hero and 31 on engineer in 2026<sup>[13](../translations/electrical/main-boards/njust-rmcs-slave-boards-2026/njust-rmcs-slave-boards-2026.pdf)</sup>.
- **When two buses run out:** FYT (Central South) kept one bus for links between boards, which left room for seven motors at most. Its swerve chassis (wheels that steer and drive) needed eight, so it moved to an H723 chip<sup>[14](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup>.
- **If you must keep a two-bus board:** add a CAN module or send motor commands less often<sup>[5](https://bbs.robomaster.com/article/557395)</sup>.
- **If one board is not enough:** COD (Liaoning) uses a DM-MC02 in its 2027 chassis and a C board in the gimbal, the aiming turret<sup>[15](https://bbs.robomaster.com/wiki/87269098/2000256)</sup>.

## Do these steps in order

1. List every motor, encoder, servo and sensor, and assign each to a port. Check the current rules manual before you fix the design.
2. Learn on a C board with DJI's examples, which McMaster offers with English comments<sup>[16](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo)</sup>.
3. Test each new C board over USB. Its factory firmware checks the IMU (motion sensor), remote, PWM and CAN<sup>[17](https://bbs.robomaster.com/article/9544)</sup>.
4. Start DM-MC02 code from an open package with motor drivers and an empty project<sup>[18](https://github.com/yssickjgd/damiao_mc02_bsp)</sup>.
5. Test all three CAN buses. On TCN's 2026 hero, one DM-MC02 froze after one frame on CAN1, cause unknown<sup>[19](https://bbs.robomaster.com/wiki/46351571/1896126)</sup>.
6. Keep your proven board for matches until the new one passes robot tests, as Xiamen University does<sup>[20](https://bbs.robomaster.com/wiki/79252748/1985878)</sup>.

## Fix common DM-MC02 and C board problems

The first two can damage the board.

| Problem | Fix |
|---|---|
| DM-MC02 IMU heater can burn the board<sup>[21](https://bbs.robomaster.com/wiki/957031/59261)</sup> | Keep it off until angle data is correct, then limit it in code<sup>[18](https://github.com/yssickjgd/damiao_mc02_bsp) [21](https://bbs.robomaster.com/wiki/957031/59261)</sup> |
| DM-MC02 analog inputs accept only 3.3 V, but its pins supply 5 V | Power sensors from a separate 3.3 V board with common ground<sup>[22](https://bbs.robomaster.com/article/1882875)</sup> |
| DM-MC02 servo ports have no 5 V | Set pin PC15 high in firmware<sup>[23](https://github.com/34fdsf232sa/MC02-DS5-Remote)</sup> |
| DM-MC02 CAN is dead | Connect USB or 24 V power<sup>[1](https://github.com/yssickjgd/damiao_mc02_bsp)</sup> |
| DJI DT7 remote data is shifted on the DM-MC02 | Set the serial port to 9 data bits, including parity<sup>[24](https://bbs.robomaster.com/article/49254)</sup> |
| J-Link debugger cannot connect to the DM-MC02 | Use V9 or newer, not V7<sup>[25](https://github.com/XiaoxingCHN/26IRCCSoftware)</sup> |
| ST-Link programmer used while the DM-MC02 has power | Leave the ST-Link VCC wire off<sup>[26](https://github.com/zihanwang0422/wheel-legged-robot)</sup> |
| C board serial port is silent | In code, the port marked UART1 is USART6, and UART2 is USART1<sup>[27](https://github.com/ffx128/-c-M3508-M2006-GM6020-)</sup> |

## Build your own board only later

- **Allow time:** OVo estimated 3-4 extra weeks for a custom H723 board<sup>[28](https://bbs.robomaster.com/wiki/103904966/2129184)</sup>.
- **Start with an STM32G4 chip:** ENTERPRIZE (HKUST) recommends it to smaller teams because it is easier than the H7 and still has three CAN buses<sup>[29](https://bbs.robomaster.com/article/53682)</sup>. It claims under 50 RMB per board with some hand soldering<sup>[29](https://bbs.robomaster.com/article/53682)</sup>.
- **Make the processor part replaceable:** The Great Lakes and UBC plug a standard core board into a simple carrier made for each robot<sup>[30](https://bbs.robomaster.com/article/1942192)</sup>. Seven boards had one hardware fault in 43 rounds<sup>[30](https://bbs.robomaster.com/article/1942192)</sup>.
- **Test every board after soldering:** FYT skipped full tests in 2023, and faults delayed its control work<sup>[31](https://bbs.robomaster.com/wiki/91166/22147)</sup>.

## Read next

- **[Damiao DM-MC02 (STM32H7) board support package with motor drivers and examples](https://github.com/yssickjgd/damiao_mc02_bsp)**: DM-MC02 starter code with motor drivers, tests, an empty project and the heater warning.
- **[Type C board demo projects with English comments and GCC Makefiles](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo)** `EN`: DJI's C board example projects with English comments and GCC Makefiles, good for training.
- **[COD Team General Control System for DM-MC02 (STM32H723), Liaoning Univ. of Sci. and Tech., 2025](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf)** `EN`: English document on a complete team control system for the DM-MC02.
- **[NJUST Alliance RMCS_Slave Custom Controller Board Slides by Li Guijia (RM2026)](../translations/electrical/main-boards/njust-rmcs-slave-boards-2026/njust-rmcs-slave-boards-2026.pdf)** `EN`: English slides on why Alliance built its own controller, with CAN counts per robot.
- **[Easy-to-service STM32H723 controller with a core board and custom carrier board](https://bbs.robomaster.com/article/1942192)**: North American H7 core-and-carrier design with its match reliability record.
- **[RM2024 STM32G473 main control board with extension and debug boards](https://github.com/hkustenterprize/RM2024-MainControlBoard)**: Open STM32G473 main board with extension and debug boards. Learn from it for a first custom board, because ARC bans verbatim copies.

<details><summary>Sources (31)</summary>

1. [Damiao DM-MC-Board02 (STM32H7) Development Board User Manual V1.1](https://github.com/yssickjgd/damiao_mc02_bsp), 2026
2. [RM2027 tunnel-crossing sentry design with roll-folding gimbal](https://bbs.robomaster.com/wiki/79476243/2198835), SuperPower (Tongji University), 2027
3. [Shape-changing sentry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1995016), VGD (Chang'an University), 2027
4. [RM2027 tunnel-capable infantry design: omni vs steering-wheel chassis](https://bbs.robomaster.com/wiki/78919082/1974226), TARS Go (Jilin University), 2027
5. [CAN and CAN FD bus load calculator with wiring notes](https://bbs.robomaster.com/article/557395), ironSpirit (Southwest Petroleum University), 2025
6. [RM2026 hero design options for step-climbing chassis](https://bbs.robomaster.com/wiki/26543070/1132120), Zhuxi (Xiangtan University), 2026
7. [RoboMaster Development Board Type C manuals and downloads](https://bbs.robomaster.com/wiki/20204847/809947), RoboMaster Organizing Committee, 2025
8. [Wuhan Institute of Technology Nautilus RMUC 2022 Season Plan](https://bbs.robomaster.com/article/8763), 2021
9. [Rubber-band dart launcher design for RMUC 2027](https://bbs.robomaster.com/wiki/78920236/1982369), Artisans (Anhui Institute of Information Technology), 2027
10. [Development Board Type A, Type B and OLED kit: official manuals and schematics (discontinued)](https://bbs.robomaster.com/wiki/20204847/814345), 2025
11. [RMUC 2025 regionals survey: official replies on referee system, field and parts faults](https://bbs.robomaster.com/article/760616), 2025
12. [RMUC 2022 Full Technical Report, Nanjing Univ. of Aeronautics and Astronautics](https://bbs.robomaster.com/article/9155), 2022
13. [NJUST Alliance RMCS_Slave Custom Controller Board Slides by Li Guijia (RM2026)](../translations/electrical/main-boards/njust-rmcs-slave-boards-2026/njust-rmcs-slave-boards-2026.pdf), Alliance, 2026
14. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
15. [Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256), COD (University of Science and Technology Liaoning), 2027
16. [Type C board demo projects with English comments and GCC Makefiles](https://github.com/macrobomastercontrolteam/Controller_Dev_C_Demo), MacFalcons (McMaster University), 2026
17. [RoboMaster Development Board Type C Embedded Software Tutorial (bookmarked, 2020)](https://bbs.robomaster.com/article/9544), 2023
18. [Damiao DM-MC02 (STM32H7) board support package with motor drivers and examples](https://github.com/yssickjgd/damiao_mc02_bsp), 2026
19. [TCN 2026 hero: unresolved bugs, including DM MC02 CAN1 lockup](https://bbs.robomaster.com/wiki/46351571/1896126), TCN (Liaoning Petrochemical University), 2026
20. [RCS 2027 heavy robot design: swerve chassis and robot arm choices](https://bbs.robomaster.com/wiki/79252748/1985878), RCS (Xiamen University), 2027
21. [TARS Go RM2025 engineer robot plan: six-axis arm and step-climbing chassis](https://bbs.robomaster.com/wiki/957031/59261), TARS Go (Jilin University), 2025
22. [RM2026 engineer custom controller firmware (DM-MC02)](https://bbs.robomaster.com/article/1882875), Jinnan Tiger (Tianjin University of Technology and Education), 2026
23. [Wireless remote and telemetry for DM-MC02 robots (Pico 2 W, PS5 pad, Android app)](https://github.com/34fdsf232sa/MC02-DS5-Remote), 2026
24. [STM32H7 Tutorial 2: Receiving DJI DT7 Remote Data (SBUS/DBUS) with Double-Buffer DMA](https://bbs.robomaster.com/article/49254), 2024
25. [HNU YueLu basic_framework ported to the DM-MC02 (STM32H723) board](https://github.com/XiaoxingCHN/26IRCCSoftware), 2026
26. [Damiao wheel-legged balancing robot: STM32H723 firmware and build notes](https://github.com/zihanwang0422/wheel-legged-robot), 2026
27. [C board speed control for M3508, M2006 and GM6020 on one CAN bus, with PC tool](https://github.com/ffx128/-c-M3508-M2006-GM6020-), 2026
28. [Technical design plan for an RMUL 2027 1v1 infantry robot](https://bbs.robomaster.com/wiki/103904966/2129184), OVo (Lanzhou University of Technology), 2027
29. [STM32G473 main control board with three CAN FD ports and stackable add-ons](https://bbs.robomaster.com/article/53682), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
30. [Easy-to-service STM32H723 controller with a core board and custom carrier board](https://bbs.robomaster.com/article/1942192), The Great Lakes (McMaster, UIUC, Purdue, Virginia Tech) with UBC Pacific Spirit, 2026
31. [RM Award 2024 management report: Central South's FYT methods, reused at USTC](https://bbs.robomaster.com/wiki/91166/22147), RoboWalker (University of Science and Technology of China), 2024

</details>

<sub>Written from 317 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
