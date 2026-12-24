# Choosing motors

[Home](../README.md) › [Guides](README.md)

**In short:** Start with M3508 motors on the wheels, an M2006 to feed the balls, a GM6020 to turn a light gimbal (the aiming head) and a DM4310 to tilt it. RCS (Xiamen University) uses nearly this set on its 2027 sentry, the autonomous robot<sup>[1](https://bbs.robomaster.com/wiki/79252748/1990235)</sup>. Buy the larger DAMIAO (DM) motors only for folding axes, legs or arms. Choose by rated torque, which a motor can hold continuously, not by advertised peak torque<sup>[2](https://bbs.robomaster.com/article/1944677)</sup>.

## Pick a motor by job

Torque is rated / peak in N·m. DJI prices come from one 2025 team budget<sup>[3](https://bbs.robomaster.com/wiki/990876/66587)</sup>. DAMIAO prices are 2027 RoboMaster team prices, with 24 V versions for the 4310 and 4340<sup>[4](https://bbs.robomaster.com/article/1972997)</sup>. Get your own quote.

| Job | Start with | Numbers | Watch out for |
|---|---|---|---|
| Wheels | M3508 + C620 controller | 3 rated at 469 rpm, 365 g; 299 + 239 yuan<sup>[5](https://bbs.robomaster.com/wiki/20204847/809954) [3](https://bbs.robomaster.com/wiki/990876/66587)</sup> | Stock gearbox is easy but bulky; open-source hub ones fail often<sup>[1](https://bbs.robomaster.com/wiki/79252748/1990235)</sup> |
| Friction wheels (launch the balls) | M3508 without gearbox | 120 g, 390 rpm/V<sup>[6](https://bbs.robomaster.com/wiki/20204847/817322)</sup> | One team held speed only within 10-15 rpm<sup>[7](https://bbs.robomaster.com/article/54152)</sup> |
| Feeder (pushes balls to the launcher) | M2006 + C610 controller | 1 rated at 416 rpm, 90 g; 165 + 95 yuan<sup>[8](https://bbs.robomaster.com/wiki/20204847/809956) [3](https://bbs.robomaster.com/wiki/990876/66587)</sup> | One team saw gear play after 2 days<sup>[9](https://bbs.robomaster.com/article/1937989)</sup> |
| Yaw (turning), light gimbal | GM6020 | 1.2 rated, 468 g, no gears; 539 yuan<sup>[10](https://bbs.robomaster.com/wiki/87269098/2000256) [3](https://bbs.robomaster.com/wiki/990876/66587)</sup> | Too weak for one heavy twin-shooter gimbal<sup>[11](https://bbs.robomaster.com/article/9444)</sup> |
| Pitch (tilt), heavier yaw, arm wrist | DM4310 | 3 / 7, about 300 g; 539 yuan<sup>[10](https://bbs.robomaster.com/wiki/87269098/2000256) [4](https://bbs.robomaster.com/article/1972997)</sup> | Overheated after about 10 minutes of spinning a heavy sentry yaw<sup>[12](https://bbs.robomaster.com/article/2018237)</sup> |
| Folding axis, middle arm joint | DM4340 | 9 / 27; 709 yuan<sup>[13](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf) [4](https://bbs.robomaster.com/article/1972997)</sup> | Slow<sup>[14](https://bbs.robomaster.com/article/803707)</sup>; another team lists 12 / 40, so check your version<sup>[10](https://bbs.robomaster.com/wiki/87269098/2000256)</sup> |
| Leg joint, arm shoulder | DM8009P | 20 / 40, 930 g; 999 yuan<sup>[15](https://bbs.robomaster.com/wiki/36312070/1638382) [4](https://bbs.robomaster.com/article/1972997)</sup> | One team measured a cutoff near 17.5 V<sup>[16](https://bbs.robomaster.com/article/1936347)</sup> |
| Heaviest arm joint | DM6248P | 30 / 97, 628 g; 999 yuan<sup>[15](https://bbs.robomaster.com/wiki/36312070/1638382) [4](https://bbs.robomaster.com/article/1972997)</sup> | Often out of stock; one 2026 team could buy only one<sup>[17](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)</sup> |

COD (University of Science and Technology Liaoning) designed its 2027 arm around a 24 V chassis limit<sup>[18](https://bbs.robomaster.com/wiki/87269098/1995983)</sup>. Check the current manual before you order a 48 V version.

## Size a joint before you buy

1. Calculate the holding torque in the worst pose, usually with the arm stretched out level. FYT (Central South University) got 15.23 N·m and used a DM8009, rated at 20<sup>[13](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf)</sup>.
2. Add margin. IRobot (Xidian University) divides the holding torque by 0.8<sup>[19](https://bbs.robomaster.com/wiki/9044052/581791)</sup>.
3. Pick a motor whose rated torque is above that result. Then check its torque at your working speed and with a sagging battery<sup>[2](https://bbs.robomaster.com/article/1944677)</sup>.
4. Do not oversize. IRobot plans DM4340s for two 2027 arm joints that need only 5-6 N·m, which saves space and inertia<sup>[20](https://bbs.robomaster.com/wiki/103309542/2018377)</sup>.
5. Run the loaded joint in its real housing. Closed housings and printed brackets can lower the torque it can hold<sup>[21](https://bbs.robomaster.com/article/1970259)</sup>.

## When two motors could do the job

- **Yaw, GM6020 or DM4310:** Go by gimbal weight. IRobot's 2023 sentry needed the DM4310 for a heavy gimbal, then returned to the GM6020 with a lighter one, which removed the play<sup>[11](https://bbs.robomaster.com/article/9444)</sup>.
- **Large sentry yaw:** Consider the DM6006, which Combat (Nanjing University of Science and Technology, Jiangyin) chose for 2027<sup>[22](https://bbs.robomaster.com/wiki/103325896/2017409)</sup>.
- **Pitch, DM4310 or DM4340P:** Consider the DM4340P from about 1.3 N·m of constant load. VGD (Chang'an University) calculated faster acceleration with it there<sup>[23](https://bbs.robomaster.com/wiki/79795306/1979837)</sup>.
- **Feeder, M2006 or LK MG4005:** Choose the MG4005 if the feeder must know its position after a power loss. SuperPower (Tongji University) plans it for 2027, with the M2006 as backup<sup>[24](https://bbs.robomaster.com/wiki/79476243/2198835)</sup>.

## Test and maintain your motors

- **Before installing:** Check communication, encoder, direction and noise, and label faulty parts<sup>[25](../translations/electrical/wiring/tup-control-supplies-usage/tup-control-supplies-usage.pdf)</sup>. To find a DJI fault, swap the motor and controller one at a time<sup>[26](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester)</sup>.
- **Heat:** Log temperature under load. The C610 reports none, so check the M2006 with a separate sensor<sup>[27](https://github.com/ffx128/-c-M3508-M2006-GM6020-)</sup>.
- **ID clash on CAN (the motor data bus):** Do not put GM6020 IDs 1-4 and C610/C620 IDs 5-8 on one bus. They share feedback addresses<sup>[28](https://github.com/Suzu-Gears/RoboMaster_Control_Arduino)</sup>.
- **DAMIAO start-up:** Have the code check the status flag and enable the motor again if needed<sup>[29](https://bbs.robomaster.com/article/1882732)</sup>. Re-zero joints that turn more than once, because the turn count is lost at power-off<sup>[29](https://bbs.robomaster.com/article/1882732)</sup>.
- **Screws:** Draw a line across M3508 gearbox bolts, so you can see when one loosens<sup>[30](https://bbs.robomaster.com/article/809954)</sup>. Check screw length too, because long ones can touch the windings<sup>[21](https://bbs.robomaster.com/article/1970259)</sup>.
- **Grease:** With heavy daily use, regrease M3508 gearboxes at 3 months. Inspect them after more than 2 idle months<sup>[30](https://bbs.robomaster.com/article/809954)</sup>.
- **Spares:** Keep extra motors and controllers. RCS lists faults in 7 of 35 M3508s and 12 of 38 C620s<sup>[31](https://bbs.robomaster.com/wiki/79252748/1977024)</sup>.

## Other brands: test one before you commit

- **LK:** ENTERPRIZE (HKUST) uses them in its 2026 engineer, the robot with an arm<sup>[32](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)</sup>. On VGD's 2026 hero, they would not re-enable after an overvoltage trip<sup>[33](https://bbs.robomaster.com/wiki/79795306/1991696)</sup>.
- **Unitree A1 and GO1:** Avoid them for long holds. In one team's climbing legs they overheated within 1 to 3 minutes<sup>[34](https://bbs.robomaster.com/wiki/40640484/1706236)</sup>.
- **RobStride RS03:** It lists 21 / 60 N·m, 900 g and 999 yuan<sup>[35](https://github.com/RobStride/Product_Information)</sup>. The rating assumes a specified heat sink<sup>[35](https://github.com/RobStride/Product_Information)</sup>.

## Read next

- **[Damiao official materials repo: motor manuals, SDK, tools, firmware (English and Chinese)](https://github.com/dmBots/dmBot)** `EN`: Official DAMIAO manuals, SDK, tools and firmware in English and Chinese; read before wiring a DM motor.
- **[Arduino library for M2006, M3508 and GM6020 motors over CAN](https://github.com/Suzu-Gears/RoboMaster_Control_Arduino)** `EN`: English Arduino library for the M2006, M3508 and GM6020 that also detects CAN ID conflicts.
- **[RM-MotorBench: motor test bench for DJI A/C boards and Damiao MC02](https://github.com/wbz2006/RM-MotorBench)**: Test bench that runs DJI and some DAMIAO motors from a web page without reflashing.
- **[Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256)**: Compact 2027 comparison of torque, speed and weight for each infantry axis.
- **[Linux SocketCAN driver for GM6020, M3508 and M2006 motors in Rust, C and C++](https://github.com/mjforan/rm_motors_can)** `EN`: English Linux SocketCAN driver for the GM6020, M3508 and M2006 in Rust, C and C++.
- **[RobStride (Lingzu) actuator docs: specs, prices, English manuals and STEP files](https://github.com/RobStride/Product_Information)**: RobStride prices and specs, with English manuals and STEP models.

<details><summary>Sources (35)</summary>

1. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027
2. [Mechanical beginner tutorial 02: control basics and why hardware limits tuning](https://bbs.robomaster.com/article/1944677), AIM (University of Nottingham Ningbo China), 2026
3. [Xingshi 2025 hero robot plan: suspension, ammo feed and pitch axis](https://bbs.robomaster.com/wiki/990876/66587), Xingshi (Foshan University), 2025
4. [DAMIAO joint motor prices for RoboMaster 2027 teams](https://bbs.robomaster.com/article/1972997), 2027
5. [Official M3508, M2006 and GM6020 motor manuals and demo code](https://bbs.robomaster.com/wiki/20204847/809954), RoboMaster Organizing Committee, 2025
6. [M3508 motor without gearbox: official electrical constants, manual and CAD](https://bbs.robomaster.com/wiki/20204847/817322), 2025
7. [Friction Wheel Design Guide, NUAA (RM Award 2024)](https://bbs.robomaster.com/article/54152), 2024
8. [M2006 gear motor and C610 speed controller: official specs, manuals, CAD and demo code](https://bbs.robomaster.com/wiki/20204847/809956), 2025
9. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
10. [Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256), COD (University of Science and Technology Liaoning), 2027
11. [Xidian University IRobot: Technical Report (2023)](https://bbs.robomaster.com/article/9444), 2023
12. [RM2026 low-profile tunnel sentry with dual yaw, 248 mm tall](https://bbs.robomaster.com/article/2018237), ENTERPRIZE (Hong Kong University of Science and Technology), 2026
13. [Central South University FYT Engineer Robot Mechanical Design (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-mechanical-2026/csu-fyt-engineer-mechanical-2026.pdf), FYT, 2026
14. [SCUT South China Tiger: Yingxing Engineer Robot Mechanical Design Report (2025)](https://bbs.robomaster.com/article/803707), 2025
15. [RM2026 engineer mechanical design: low chassis, z-axis lift, 6-axis arm](https://bbs.robomaster.com/wiki/36312070/1638382), SuperPower (Tongji University), 2026
16. [Zhejiang University Hello World Team RM2026 Buffer Capacitor Control Design](https://bbs.robomaster.com/article/1936347), Hello World, 2026
17. [BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf), DreamChaser, 2026
18. [Heavy robot design options for 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/87269098/1995983), COD (University of Science and Technology Liaoning), 2027
19. [Xidian 2025 engineer: chassis and rocker-arm step-climbing design](https://bbs.robomaster.com/wiki/9044052/581791), IRobot (Xidian University), 2025
20. [RM2027 heavy robot plan: six-axis arm and docking 42 mm shooter](https://bbs.robomaster.com/wiki/103309542/2018377), IRobot (Xidian University), 2027
21. [Beginner mechanical tutorial 03 continued: motors, pneumatics, actuators](https://bbs.robomaster.com/article/1970259), AIM (University of Nottingham Ningbo China), 2026
22. [RMUC 2027 sentry and infantry design with two steered wheels and a folding gimbal](https://bbs.robomaster.com/wiki/103325896/2017409), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
23. [Folding tunnel infantry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1979837), VGD (Chang'an University), 2027
24. [RM2027 tunnel-crossing sentry design with roll-folding gimbal](https://bbs.robomaster.com/wiki/79476243/2198835), SuperPower (Tongji University), 2027
25. [TUP Embedded Control Supplies Usage Rules, Shenyang Aerospace University](../translations/electrical/wiring/tup-control-supplies-usage/tup-control-supplies-usage.pdf), TUP, 2025
26. [C Board tester for a single M2006/C610, M3508/C620 or GM6020](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester), 2026
27. [C board speed control for M3508, M2006 and GM6020 on one CAN bus, with PC tool](https://github.com/ffx128/-c-M3508-M2006-GM6020-), 2026
28. [Arduino library for M2006, M3508 and GM6020 motors over CAN](https://github.com/Suzu-Gears/RoboMaster_Control_Arduino), 2026
29. [Engineer arm firmware and bug notes from the 2026 Engineer Challenge](https://bbs.robomaster.com/article/1882732), NOTOS (Nanfang College Guangzhou), 2026
30. [RoboMaster M3508 P19 Gear Motor Maintenance Manual V1.0](https://bbs.robomaster.com/article/809954), 2025
31. [RCS team budget: 2026 planned versus actual spending by robot](https://bbs.robomaster.com/wiki/79252748/1977024), RCS (Xiamen University), 2027
32. [Engineer, Dart System and Catapult Hero Mechanical Design, HKUST ENTERPRIZE (RM2026)](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf), ENTERPRIZE, 2026
33. [Heavy robot design for RMUC 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/79795306/1991696), VGD (Chang'an University), 2027
34. [CUBOT 2026 engineer problem log: climbing, motor overheating and UART faults](https://bbs.robomaster.com/wiki/40640484/1706236), CUBOT (China University of Mining and Technology), 2026
35. [RobStride (Lingzu) actuator docs: specs, prices, English manuals and STEP files](https://github.com/RobStride/Product_Information), 2026

</details>

<sub>Written from 425 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
