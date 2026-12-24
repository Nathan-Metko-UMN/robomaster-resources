# Motor control and PID tuning

[Home](../README.md) › [Guides](README.md)

**In short:** Start with cascaded PID: an outer angle loop sets the target for an inner speed loop. Tune the speed loop first, because an unstable one makes angle tuning useless<sup>[1](https://bbs.robomaster.com/wiki/36312070/1638379) [2](https://github.com/HKUAstar/control-training-template)</sup>. Practice on one motor powered on its own, with live plots, before touching the complete robot<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup>. P reacts to the error, I to its running sum, and D to its rate of change.

## Make it turn

Lift the wheels, give each motor its own ID, then keep sending its command frame: standard 8-byte frames at 1 Mbps, two bytes per motor, high byte first. If nothing moves, see [No motion over CAN](troubleshooting/motors-escs.md#no-motion-over-can).

| Motor | Command frame | Range | Feedback frame |
|---|---|---|---|
| M3508 with C620 | 0x200 (IDs 1 to 4), 0x1FF (IDs 5 to 8) | -16384 to 16384 = -20 to 20 A | 0x200 + ID, 1 kHz |
| GM6020, voltage mode | 0x1FF (IDs 1 to 4), 0x2FF (IDs 5 to 7) | -25000 to 25000 | 0x204 + ID, 1 kHz |
| GM6020, current mode | 0x1FE (IDs 1 to 4), 0x2FE (IDs 5 to 7) | -16384 to 16384 = -3 to 3 A | 0x204 + ID, 1 kHz |

**C620:** [English manual](https://rm-static.djicdn.com/tem/17348/RoboMaster%20C620%20Brushless%20DC%20Motor%20Speed%20Controller%20V1.01.pdf) · [notes](../notes/pdfs/parts/dji-robomaster-c620-brushless-esc-user-guide-v1-0-november-2025.md) · [STM32 HAL tutorial](https://github.com/RoboGrinder-ECE/Motor_Control). **GM6020:** [English manual](https://rm-static.djicdn.com/tem/17348/RM%20GM6020%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%EF%BC%88%E8%8B%B1%EF%BC%8920231103.pdf) · [notes](../notes/pdfs/parts/dji-robomaster-gm6020-brushless-motor-user-manual-v1-4-october-2023.md).

## Tune one motor in this order

1. **Make it safe.** Lift chassis wheels, cap the M3508 (wheel motor) raw current command at 2500, and keep a power cut-off ready. Remove the cap only after direction and emergency-stop tests<sup>[4](https://github.com/BAOXI11/CBoard_Omni_Chassis)</sup>.
2. **Check signs.** Read feedback with motors disabled, then confirm loop direction at low output<sup>[2](https://github.com/HKUAstar/control-training-template)</sup>.
3. **Plot live.** Record target, angle, error, speed and output, and change one thing at a time<sup>[5](https://bbs.robomaster.com/article/1941330)</sup>. Segger Ozone and J-Scope both work<sup>[6](https://github.com/awublack/HNUYueLuRM2026DartLauncher) [7](https://bbs.robomaster.com/wiki/697214/5682)</sup>.
4. **Tune speed.** Set I and D to zero. Raise P until response is crisp, and back off if it buzzes. Then raise I until the motor reaches its target under load<sup>[8](https://github.com/yongkangc871/M3508_Lib)</sup>.
5. **Tune angle.** Raise P: too low lags, too high oscillates<sup>[9](https://github.com/orbitzzzz/GM6020_SineTrack)</sup>.
6. **Add feedforward.** This is output calculated from the target or a load model, so PID only corrects the rest<sup>[10](https://github.com/Guevara-666/GM6020_Control)</sup>. It works if the PI output shrinks<sup>[11](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf)</sup>.
7. **Repeat under load.** Tune each chassis motor separately, then the whole robot<sup>[12](https://bbs.robomaster.com/wiki/79252748/1977037)</sup>.

## Fix shaking, overshoot and sudden jumps

| Symptom | Likely cause | Fix |
|---|---|---|
| Motor races at power-on | Wrong sign, wrong ID or high gain<sup>[4](https://github.com/BAOXI11/CBoard_Omni_Chassis)</sup> | Cut power, then check each<sup>[4](https://github.com/BAOXI11/CBoard_Omni_Chassis)</sup> |
| More gain, more shaking | Flexible mount, belt or loose joint<sup>[13](https://bbs.robomaster.com/article/1944677)</sup> | Fix mechanics before retuning<sup>[13](https://bbs.robomaster.com/article/1944677)</sup> |
| Slow swing that gains do not cure | Startup boost or current ramp limit<sup>[14](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal) [15](https://github.com/benny1232123/dexterous-hand)</sup> | Remove the boost; allow faster current change<sup>[14](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal) [15](https://github.com/benny1232123/dexterous-hand)</sup> |
| Rough GM6020 (gimbal motor) at low speed | Speed arrives in whole rpm<sup>[16](https://github.com/dan-n0103/GM6020-sin-track)</sup> | Low-pass filter near 13 Hz<sup>[16](https://github.com/dan-n0103/GM6020-sin-track)</sup> |
| Overshoot after big moves | I builds up<sup>[1](https://bbs.robomaster.com/wiki/36312070/1638379)</sup> | Pause I at large error or full output<sup>[17](https://github.com/Szturin/TEFCtrl_DMstm32h7_template)</sup> |
| Spikes on target jumps | D uses the error<sup>[1](https://bbs.robomaster.com/wiki/36312070/1638379)</sup> | Calculate D from feedback<sup>[1](https://bbs.robomaster.com/wiki/36312070/1638379)</sup> |
| Copied gain far too strong | Different angle units or D formula<sup>[15](https://github.com/benny1232123/dexterous-hand) [14](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal)</sup> | Convert units; check for division by the time step<sup>[15](https://github.com/benny1232123/dexterous-hand) [14](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal)</sup> |
| Lurch on reconnect | I grew while offline<sup>[18](https://github.com/Northstar-Advanced-Robotics/northstar-intro)</sup> | Zero output and skip PID when offline<sup>[18](https://github.com/Northstar-Advanced-Robotics/northstar-intro)</sup> |

## Numbers to aim for

- **Loop rate:** 1 kHz, matching RoboMaster motor feedback<sup>[7](https://bbs.robomaster.com/wiki/697214/5682)</sup>.
- **Gimbal response:** SuperPower (Tongji) set a 2023 goal of 100 ms for the largest move, with overshoot within 5%<sup>[19](https://bbs.robomaster.com/article/9222)</sup>.
- **Gains:** find your own. Published M3508 speed P values run from 2.5 to 6000 because firmware differs<sup>[20](https://github.com/ffx128/-c-M3508-M2006-GM6020-) [4](https://github.com/BAOXI11/CBoard_Omni_Chassis)</sup>.
- **Power:** high output limits pushed one 2022 swerve chassis (steered wheels) over its power limit<sup>[21](https://bbs.robomaster.com/article/9063)</sup>. Check the current manual for yours.

## When to go beyond basic PID

| Option | Choose it when | Reported result | Watch out for |
|---|---|---|---|
| PID plus feedforward | Tracking lags, or wheels respond unevenly | Omni wheel rise time fell from 250-316 ms to 28-36 ms<sup>[22](https://github.com/stupid-lemon/2026-omni-wheel-test-car)</sup> | Simple friction formulas fit poorly; use a measured table<sup>[22](https://github.com/stupid-lemon/2026-omni-wheel-test-car)</sup> |
| LQR (gains computed from a model) | You have measured inertia and damping | Mas robot's author claims ten minutes per motor, 2025<sup>[23](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf)</sup> | Another robot's gains will not fit<sup>[24](https://bbs.robomaster.com/article/2262661)</sup> |
| Sliding mode (a nonlinear controller) | Yaw axis, little time | Fudan claims 3 key parameters and half an hour, 2025<sup>[25](https://github.com/SadMei/SMC_Controller)</sup> | Jittery targets; not used on pitch<sup>[25](https://github.com/SadMei/SMC_Controller)</sup> |

## Measure your gimbal before using a model

Skip this for a first PID. System identification means driving an axis with known torque, then fitting inertia and friction to the logged motion.

1. Use the assembled robot with its real load, away from mechanical stops<sup>[26](https://github.com/Skylark0924/System_Identification)</sup>.
2. Keep position and speed loops active on pitch so it stays in range<sup>[27](https://bbs.robomaster.com/article/3653)</sup>.
3. For gravity feedforward, hold several pitch angles and fit a sine to the torque<sup>[28](https://github.com/SCNU-Vanguard/NeckGimbal)</sup>.
4. Align timestamps: in tests by Reborn (USTB), a 20 ms offset made damping 70.46% too high<sup>[24](https://bbs.robomaster.com/article/2262661)</sup>.
5. Average several runs, then validate on data not used for the fit<sup>[24](https://bbs.robomaster.com/article/2262661) [29](https://bbs.robomaster.com/wiki/86858058/2009420)</sup>.

## Read next

- **[HKU gimbal control training assignment in Rust (DM-MC02 board)](https://github.com/HKUAstar/control-training-template)**: Start here: a step-by-step GM6020 gimbal exercise for new members, from feedback checks to tuning.
- **[Two-axis gimbal and shooter firmware with pitch tuning notes (STM32F405)](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal)**: Real pitch tuning log: shaking that gains could not fix, with causes and fixes.
- **[SCUT SouthChinaTiger Anti-Drone Detection and Gimbal Control Report (RM2026)](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf)** `EN`: English report with a full gimbal tuning order, friction measurement and feedforward.
- **[Omni-wheel chassis test car: friction identification, feedforward and power calibration](https://github.com/stupid-lemon/2026-omni-wheel-test-car)**: Measured wheel friction, inertia and feedforward results, before and after.
- **[On-board system identification for gimbal inertia and damping](https://bbs.robomaster.com/article/2262661)**: Complete gimbal identification procedure with open code, measured results and common errors.
- **[A Practical Guide to Control Theory (free English and Chinese book)](https://github.com/liuskywalkerjskd/Control-Note)** `EN`: Free control theory book in English, for the background behind these steps.

<details><summary>Sources (29)</summary>

1. [RM2026 engineer arm control: dual-loop PID, feedforward and tuning](https://bbs.robomaster.com/wiki/36312070/1638379), SuperPower (Tongji University), 2026
2. [HKU gimbal control training assignment in Rust (DM-MC02 board)](https://github.com/HKUAstar/control-training-template), Herkules (University of Hong Kong), 2027
3. [Three-stage new member training and selection plan](https://bbs.robomaster.com/wiki/78920236/1974293), Artisans (Anhui Institute of Information Technology), 2027
4. [Three-wheel and four-wheel omni chassis firmware for the DJI Type C board](https://github.com/BAOXI11/CBoard_Omni_Chassis), 2026
5. [RM Studio PC: parameter tuning and runtime monitor for robot firmware](https://bbs.robomaster.com/article/1941330), Navigator Beta (Hong Kong Baptist University), 2026
6. [YueLu RM2026 dart launcher firmware](https://github.com/awublack/HNUYueLuRM2026DartLauncher), YueLu (Hunan University), 2026
7. [RM Roundtable 9: PID control questions and answers](https://bbs.robomaster.com/wiki/697214/5682), 2019
8. [M3508 and C620 mecanum chassis firmware for STM32G474](https://github.com/yongkangc871/M3508_Lib), 2026
9. [GM6020 sine speed and position tracking on the Type C board](https://github.com/orbitzzzz/GM6020_SineTrack), 2026
10. [PID Controller Notes for GM6020 Motor Control](https://github.com/Guevara-666/GM6020_Control), 2026
11. [SCUT SouthChinaTiger Anti-Drone Detection and Gimbal Control Report (RM2026)](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf), SouthChinaTiger, 2026
12. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
13. [Mechanical beginner tutorial 02: control basics and why hardware limits tuning](https://bbs.robomaster.com/article/1944677), AIM (University of Nottingham Ningbo China), 2026
14. [Two-axis gimbal and shooter firmware with pitch tuning notes (STM32F405)](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal), 2026
15. [GM6020 gripper firmware for the Damiao STM32H723 board](https://github.com/benny1232123/dexterous-hand), 2026
16. [GM6020 sine position and speed tracking on STM32F427](https://github.com/dan-n0103/GM6020-sin-track), 2026
17. [TEFCtrl: STM32H723 firmware template for the Damiao DM-MC-Board02](https://github.com/Szturin/TEFCtrl_DMstm32h7_template), 2026
18. [Northstar intro project: spin a GM6020 with a joystick](https://github.com/Northstar-Advanced-Robotics/northstar-intro), Northstar (University of Minnesota), 2026
19. [Tongji University SuperPower: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9222), 2022
20. [C board speed control for M3508, M2006 and GM6020 on one CAN bus, with PC tool](https://github.com/ffx128/-c-M3508-M2006-GM6020-), 2026
21. [Capital Normal University PIE: Technical Report (2022)](https://bbs.robomaster.com/article/9063), 2022
22. [Omni-wheel chassis test car: friction identification, feedforward and power calibration](https://github.com/stupid-lemon/2026-omni-wheel-test-car), 2027
23. [Chassis Power Control Algorithm for All Configurations, Mas robot (2026 pre-release)](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf), 2026
24. [On-board system identification for gimbal inertia and damping](https://bbs.robomaster.com/article/2262661), Reborn (University of Science and Technology Beijing), 2027
25. [Sliding mode controller for the gimbal yaw axis](https://github.com/SadMei/SMC_Controller), EGA (Fudan University), 2025
26. [Gimbal system identification and PID tuning in MATLAB](https://github.com/Skylark0924/System_Identification), 2019
27. [Gimbal transfer function analysis and applications (official tutorial)](https://bbs.robomaster.com/article/3653), 2018
28. [NeckGimbal: XRobot controller for a 2-axis gimbal on a lifting neck](https://github.com/SCNU-Vanguard/NeckGimbal), VANGUARD (South China Normal University, Foshan Campus), 2026
29. [WDR 2027 heavy robot design (combined engineer and hero)](https://bbs.robomaster.com/wiki/86858058/2009420), Wandering (Hefei University of Technology, Xuancheng), 2027

</details>

<sub>Written from 567 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
