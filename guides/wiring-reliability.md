# Wiring and reliability

[Home](../README.md) › [Guides](README.md)

**In short:** Many match-losing wiring faults are simple: a plug not pushed in, or a slip ring (the rotating connector between chassis and gimbal) losing contact<sup>[1](https://bbs.robomaster.com/article/1942083) [2](https://bbs.robomaster.com/wiki/46351571/1894510)</sup>. Choose a short connector list, plan cable routes while drawing the robot, and lock every plug in place<sup>[3](https://bbs.robomaster.com/wiki/84423720/1986415) [4](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf) [5](https://bbs.robomaster.com/wiki/36312070/1638382)</sup>. Then test while the robot spins and crosses bumps, not only at rest<sup>[6](https://bbs.robomaster.com/wiki/24232688/862209) [7](https://bbs.robomaster.com/wiki/8337157/1883859)</sup>. If your robot is already wired, start at "Check before every match".

## Choose a few connectors and stick to them

CAN is the data bus that links motors and controllers.

| Connector | Use it for | Numbers | Watch out for |
|---|---|---|---|
| XT30 | Referee power module outputs ([ARC manual, page 38](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=38)), [C620](../notes/pdfs/parts/dji-robomaster-c620-brushless-esc-user-guide-v1-0-november-2025.md) and [GM6020](https://bbs.robomaster.com/article/1639001) power | 18 AWG wire<sup>[8](https://bbs.robomaster.com/wiki/24969388/931709)</sup>; about 200 matings, 80 if wiggled<sup>[9](https://bbs.robomaster.com/wiki/26543070/1132686)</sup> | Reversed polarity burns hardware<sup>[10](https://github.com/wbz2006/RM-MotorBench)</sup> |
| XT60 | Referee power module input, thicker power leads | 14 AWG wire<sup>[8](https://bbs.robomaster.com/wiki/24969388/931709)</sup> | Impacts loosen it; tie the cable to the board<sup>[11](https://bbs.robomaster.com/wiki/36312070/1638381)</sup> |
| GH1.25 | Referee power module: 6-pin armor, 4-pin RFID and capacitor module, 3-pin serial. GM6020: 2-pin CAN, 3-pin PWM. Other CAN and serial signals<sup>[12](https://bbs.robomaster.com/article/8354)</sup> | 26 AWG in DJI's kit<sup>[13](https://bbs.robomaster.com/wiki/20204847/814345)</sup> | Deforms and cracks with use<sup>[14](https://bbs.robomaster.com/wiki/8628672/573087) [9](https://bbs.robomaster.com/wiki/26543070/1132686)</sup> |
| XT30 (2+2) | Power and signal in one plug<sup>[9](https://bbs.robomaster.com/wiki/26543070/1132686)</sup> | None reported | One break affects the whole cable<sup>[15](https://bbs.robomaster.com/wiki/26543070/1131695)</sup> |
| GX16 (round, screws shut) | Slip ring ends<sup>[16](https://bbs.robomaster.com/article/811243)</sup> | Rated 5 A per pin<sup>[16](https://bbs.robomaster.com/article/811243)</sup> | Some are too wide for a GM6020 motor's hollow shaft (18 mm); measure before you order<sup>[16](https://bbs.robomaster.com/article/811243)</sup> |

- **GH1.25 or XT30 (2+2)?** Xiangtan University left GH after worn plugs caused uncontrolled motors, but found 2+2 cables slow to repair<sup>[9](https://bbs.robomaster.com/wiki/26543070/1132686) [15](https://bbs.robomaster.com/wiki/26543070/1131695)</sup>. Choose by which problem hurts you more.
- **Mixing Damiao and DJI motors?** Their 4-pin XT30 plugs have opposite wire orders. Match the CAN_H and CAN_L labels, not the pin positions<sup>[17](https://github.com/benny1232123/dexterous-hand)</sup>.
- **Wiring motors to controllers?** Both use three phase leads plus a sensor cable: 7-pin from [M3508](../notes/pdfs/parts/dji-robomaster-m3508-brushless-dc-motor-user-guide-v1-0-october-2025.md) to C620, 4-pin from [M2006](../notes/pdfs/parts/dji-robomaster-m2006-p36-brushless-gearmotor-user-manual-v1-0-march-20.md) to C610.
- **Linking a board on the Chassis port to a board on another port?** Use only signal cable of 24 AWG or thinner, with 50 mA at most in total ([ARC and DJI rule](arc-open-designs.md#what-carries-over-unchanged)).

## Size the slip ring before you buy it

- **Count lines.** Stellaris (Guilin University of Technology) needs about 15 and uses a 24-wire ring rated 2 A per wire<sup>[16](https://bbs.robomaster.com/article/811243)</sup>.
- **Leave spare current.** Taurus (SCAU) ran short at its regional, then reserved 10 A for three DM4310 motors and 6 A for the friction wheels and feeder<sup>[18](https://bbs.robomaster.com/article/1970152)</sup>.
- **Put plugs on both ends** so a spare swaps in quickly<sup>[16](https://bbs.robomaster.com/article/811243)</sup>. Bare solder joints break where solder stiffens the wire, so set them in epoxy inside the plug<sup>[16](https://bbs.robomaster.com/article/811243)</sup>.
- **Keep camera data off the ring.** GMaster (XJTLU and Liverpool) had unstable auto-aim in 2021. It recommends a computer on the gimbal, with only CAN and power crossing<sup>[19](https://bbs.robomaster.com/article/8555)</sup>.

## Tie, clamp and insulate every cable

- Tie cables along the whole run, and zip-tie or glue XT30 plugs<sup>[5](https://bbs.robomaster.com/wiki/36312070/1638382)</sup>.
- Clamp the computer's USB plug. One loose port dropped the camera, at worst after every shot<sup>[20](https://bbs.robomaster.com/article/1937989)</sup>.
- Mount boards on glass fiber or insulating printed plates. At RoboPioneers (China University of Petroleum, East China), component leads pierced tape, touched carbon plate and burned a supercapacitor<sup>[21](https://bbs.robomaster.com/wiki/49406239/1942864)</sup>.
- Use twisted pair for CAN, with a 120 ohm resistor (terminator) at each end of the bus<sup>[22](https://bbs.robomaster.com/article/1644)</sup>.
- Keep the back of the field interaction module (RFID reader) at least 30 mm from metal or carbon<sup>[23](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- On foam mats, hang a conductive chain from chassis to floor. PIP (Beijing University of Technology) blamed static for a fire<sup>[24](https://bbs.robomaster.com/wiki/30807504/1458370)</sup>.

## Check before every match

Rules and test procedures change, so check the current manual.

**Power off**

1. Push in every plug, strap the battery and check referee system wiring<sup>[1](https://bbs.robomaster.com/article/1942083) [25](https://bbs.robomaster.com/wiki/39853612/1683766)</sup>.
2. Move each joint through its full travel. Look for pulling, pinching and wear<sup>[26](https://bbs.robomaster.com/article/1970326)</sup>.
3. Measure resistance from CAN_H to CAN_L. Aim for 60 ohms; below 40, CAN is unstable at high load<sup>[27](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester) [28](https://bbs.robomaster.com/article/557395)</sup>.
4. Set the multimeter to buzzer and touch ground and each supply port. A beep means a short: do not power on<sup>[29](https://bbs.robomaster.com/article/713537)</sup>.

**Power on**

5. In the referee software, cut Chassis, Ammo-Booster (launcher) and Gimbal power in turn. Only the matching parts should stop<sup>[30](https://bbs.robomaster.com/wiki/8337157/1670344)</sup>.
6. On bumpy ground, spin 5 s each way, alternate 10 s, drive 10 s and cross bumps 5 s. The controller must show "good" (RMUC 2026)<sup>[7](https://bbs.robomaster.com/wiki/8337157/1883859)</sup>.

## Find the fault from the symptom

- **CAN fails after a speed controller swap:** check its terminator and restore 60 ohms<sup>[28](https://bbs.robomaster.com/article/557395)</sup>.
- **CAN fails across the slip ring:** with power off, measure at the gimbal and switch on one extra chassis terminator. If 60 ohms does not drop to 40, the link is broken<sup>[29](https://bbs.robomaster.com/article/713537)</sup>.
- **A motor drops out:** look for a cable being pulled. Shorten it and tie it to the frame<sup>[31](https://bbs.robomaster.com/wiki/36312070/1638374)</sup>.
- **The gimbal dies at match start:** look for gimbal devices wired to the Ammo-Booster port<sup>[30](https://bbs.robomaster.com/wiki/8337157/1670344)</sup>.
- **Faults take too long to trace:** label wires and update the wiring diagram after every change<sup>[32](https://bbs.robomaster.com/wiki/50569081/1970188) [33](https://bbs.robomaster.com/wiki/50467823/1969858)</sup>.

## Read next

- **[Hardware Wiring Standard: Wire Gauges, XT Connectors, Soldering (Tiangong University, 2025)](https://bbs.robomaster.com/wiki/24969388/931709)**: Start here: a full wiring standard to adapt, with wire gauges, XT plug roles, soldering steps and short checks. Its 22 AWG signal wire is too thick between chassis boards and other boards. If the link fails, use [our English notes](../notes/pdfs/electrical/hardware-wiring-standard-tiangong-university-triple-i-2026-season.md), which link the PDF.
- **[Multimeter basics for robot wiring, CAN termination and slip ring checks](https://bbs.robomaster.com/article/713537)**: Multimeter steps for finding shorts, checking CAN termination and spotting broken slip ring links.
- **[Slip ring hub board with GX16 quick connectors for infantry and sentry gimbals](https://bbs.robomaster.com/article/811243)**: Slip ring wire allocation, GX16 plug choice, soldering tips, and connector heat and wear tests.
- **[Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209)**: Reliability test plan with pass limits, including communication tests while the chassis spins.
- **[RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)** `EN`: English infantry report that explains passing USB 2.0 full speed through a slip ring on three wires.
- **[Low-cost PCB slip ring for wheel-legged robots](https://bbs.robomaster.com/article/1969968)**: Low-cost circuit-board slip ring with files, parts list, assembly steps and season results.

<details><summary>Sources (33)</summary>

1. [RM2026 radar radio decoder and test transmitter for NanoSDR (sp_rf_2026)](https://bbs.robomaster.com/article/1942083), SuperPower (Tongji University), 2026
2. [TCN 2026 hero: match failures and testing blind spots](https://bbs.robomaster.com/wiki/46351571/1894510), TCN (Liaoning Petrochemical University), 2026
3. [RM2027 infantry design: omni-wheel and serial wheel-legged robots](https://bbs.robomaster.com/wiki/84423720/1986415), DeusEXE (Zhejiang University of Technology), 2027
4. [TUP Mechanical Design Process Guide, Shenyang Aerospace University](../translations/mechanical/design-skills/tup-mechanical-design-process/tup-mechanical-design-process.pdf), TUP, 2025
5. [RM2026 engineer mechanical design: low chassis, z-axis lift, 6-axis arm](https://bbs.robomaster.com/wiki/36312070/1638382), SuperPower (Tongji University), 2026
6. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
7. [RMUC 2026 pre-match self-check guide](https://bbs.robomaster.com/wiki/8337157/1883859), RoboMaster Organizing Committee, 2026
8. [Hardware Wiring Standard: Wire Gauges, XT Connectors, Soldering (Tiangong University, 2025)](https://bbs.robomaster.com/wiki/24969388/931709), Triple i, 2025
9. [RM2026 infantry chassis options: mecanum, omni with struts, wheel-legged, tracked](https://bbs.robomaster.com/wiki/26543070/1132686), Zhuxi (Xiangtan University), 2026
10. [RM-MotorBench: motor test bench for DJI A/C boards and Damiao MC02](https://github.com/wbz2006/RM-MotorBench), 2026
11. [RM2026 engineer wiring and power distribution (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638381), SuperPower (Tongji University), 2026
12. [Infantry Robot Technical Report, RM2021 (NUAA Changkong Yufeng)](https://bbs.robomaster.com/article/8354), 2021
13. [Development Board Type A, Type B and OLED kit: official manuals and schematics (discontinued)](https://bbs.robomaster.com/wiki/20204847/814345), 2025
14. [STM32F407 main control board redesign for reliability](https://bbs.robomaster.com/wiki/8628672/573087), I Hiter (Harbin Institute of Technology), 2025
15. [RM2026 engineer design options: gantry versus six-axis arm](https://bbs.robomaster.com/wiki/26543070/1131695), Zhuxi (Xiangtan University), 2026
16. [Slip ring hub board with GX16 quick connectors for infantry and sentry gimbals](https://bbs.robomaster.com/article/811243), Stellaris (Guilin University of Technology), 2025
17. [GM6020 gripper firmware for the Damiao STM32H723 board](https://github.com/benny1232123/dexterous-hand), 2026
18. [SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152), Taurus, 2026
19. [XJTLU and Liverpool GMaster dual-barrel infantry technical report (RM2021)](https://bbs.robomaster.com/article/8555), 2021
20. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
21. [RM2026 hero mechanical design: serial-leg hip joint and tube-carbon frame](https://bbs.robomaster.com/wiki/49406239/1942864), RoboPioneers (China University of Petroleum, East China), 2026
22. [CAN bus wiring guide: cable choice, topology and termination](https://bbs.robomaster.com/article/1644), 2015
23. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
24. [Static buildup on foam floor mats: sentry power adapter fire analysis](https://bbs.robomaster.com/wiki/30807504/1458370), PIP (Beijing University of Technology), 2026
25. [RMUL 2026 team leader meeting slides (online session)](https://bbs.robomaster.com/wiki/39853612/1683766), 2026
26. [RobotPilots handover review: people, technology and process](https://bbs.robomaster.com/article/1970326), RobotPilots (Shenzhen University), 2026
27. [C Board tester for a single M2006/C610, M3508/C620 or GM6020](https://github.com/CHAOSvoid1/CBoard_Motor_ESC_Tester), 2026
28. [CAN and CAN FD bus load calculator with wiring notes](https://bbs.robomaster.com/article/557395), ironSpirit (Southwest Petroleum University), 2025
29. [Multimeter basics for robot wiring, CAN termination and slip ring checks](https://bbs.robomaster.com/article/713537), Stellaris (Guilin University of Technology), 2025
30. [RMUL 2026 pre-match self-check guide](https://bbs.robomaster.com/wiki/8337157/1670344), RoboMaster Organizing Committee, 2026
31. [RM2026 engineer problem and fix log with version history (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638374), SuperPower (Tongji University), 2026
32. [Wild Wolf quality management: design for repair, modules and self-checks](https://bbs.robomaster.com/wiki/50569081/1970188), Wild Wolf (Guangzhou City University of Technology), 2026
33. [SouthChinaTiger quality management process and fault severity levels](https://bbs.robomaster.com/wiki/50467823/1969858), SouthChinaTiger (South China University of Technology), 2026

</details>

<sub>Written from 637 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
