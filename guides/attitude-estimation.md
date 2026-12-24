# Attitude and speed estimation

[Home](../README.md) › [Guides](README.md)

**In short:** An IMU (gyro plus accelerometer chip) tells the robot its angles, but its readings drift. Heat it to a constant temperature, commonly 40 to 45 °C for the BMI088 chip, and calibrate it while the robot is still<sup>[1](https://github.com/Apollo-kernel/CtrBoard_H7_IMU_BMI088) [2](../translations/electrical/main-boards/njust-rmcs-slave-boards-2026/njust-rmcs-slave-boards-2026.pdf) [3](https://github.com/QDU-Robomaster/bsp-dev-mc02)</sup>. New teams can start with Harbin Engineering University's open EKF for the RoboMaster C board, a filter that corrects the gyro with the accelerometer<sup>[4](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example)</sup>. Expect some yaw (heading) drift anyway, because gravity cannot correct heading<sup>[5](https://github.com/QHaoooLG/Robomaster_QIQI)</sup>.

## Set up the IMU in this order

1. **Mount** it near the robot's central axis, away from vibration, and never on a long, thin bracket<sup>[6](https://bbs.robomaster.com/wiki/697214/6229) [7](https://bbs.robomaster.com/article/1944677)</sup>.
2. **Heat** it and wait until it is warm<sup>[1](https://github.com/Apollo-kernel/CtrBoard_H7_IMU_BMI088)</sup>. In XRobot's driver the heater stays off until you set the PID gains<sup>[8](https://github.com/xrobot-org/BMI088)</sup>.
3. **Calibrate** with the board motionless to find the gyro's reading at rest (zero offset). XRobot waits 3 s, averages for 120 s, checks for 60 s, then stores the offset<sup>[8](https://github.com/xrobot-org/BMI088)</sup>.
4. **Read** it with the data-ready interrupt and SPI DMA (background transfer). TARS Go (Jilin University) had large drift and worse 42 mm accuracy with blocking reads<sup>[9](https://bbs.robomaster.com/wiki/78919082/1980386)</sup>.
5. **Run** the filter at 1 kHz, as several teams do<sup>[9](https://bbs.robomaster.com/wiki/78919082/1980386) [10](https://bbs.robomaster.com/article/9137) [11](https://bbs.robomaster.com/article/8525)</sup>.

## Measure your drift

Aim for 1° of yaw drift in 15 minutes, the normal result of a temperature-controlled BMI088 at Northeastern University (RMUA 2022)<sup>[12](../translations/autonomy/ai-challenge/neu-alkaid-rmua-report-2022/neu-alkaid-rmua-report-2022.pdf)</sup>. Others report:

- **C board with an adapted open EKF:** about 1° in 7 minutes<sup>[13](https://bbs.robomaster.com/article/9676)</sup>.
- **ICM-42688P chip heated to 50 °C:** under 1° in 5 minutes (2024)<sup>[14](https://github.com/hkustenterprize/RM2024-MainControlBoard)</sup>.
- **MPU6500 chip, offset averaging only:** roughly 1° per minute, a 2019 estimate<sup>[6](https://bbs.robomaster.com/wiki/697214/6229)</sup>.

If your result is worse or looks too good, check these:

- **Hidden drift:** turn off any code that discards small yaw rates<sup>[15](https://github.com/cmjang/F4_IMU_Altitude_EKF_Mahony)</sup>.
- **Bad board:** replace a C board whose drift changes randomly over time<sup>[16](https://bbs.robomaster.com/wiki/162719/22689)</sup>.
- **Old calibration:** recalibrate if data does not settle at rest or you traveled to another latitude<sup>[17](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf)</sup>.
- **Motion error:** shake the IMU hard, then hold it still. The gap between the first and settled angles is the error built up<sup>[4](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example)</sup>.

## Stop friction wheels from faking pitch

Friction wheels launch the balls, and their vibration can fool the filter. On one 2026 standard robot they caused up to 0.01 rad of false pitch (up-down angle), about 5 cm at 5 m<sup>[18](https://bbs.robomaster.com/article/1972619)</sup>.

**Test:** hold the gimbal (aiming mount) on motor encoder feedback and start the wheels. If IMU pitch waves while the encoder angle stays still, the estimate is wrong<sup>[18](https://bbs.robomaster.com/article/1972619)</sup>.

| Fix | Wave left | Watch out for |
|---|---|---|
| Start here: 20 Hz low-pass on accelerometer input | 13.0% offline; nodding stopped on the robot<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> | A lower cutoff adds lag<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> |
| Lower Mahony gain Kp from 1.0 to 0.2 | 21% on the robot<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> | Slower gravity correction<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> |
| Notch filter at 100.85 Hz | 14.7% offline<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> | Must follow wheel speed<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> |
| VQF filter, time constant 3 s | 1.72% of Mahony's, offline<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> | Not tested on a competition robot<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> |

## Change filters only for a reason

| Filter | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| EKF | Default; can ignore jumps and impacts<sup>[4](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example)</sup> | 29.4 µs per update on an STM32H723<sup>[1](https://github.com/Apollo-kernel/CtrBoard_H7_IMU_BMI088)</sup> | Can lock up; keep Harbin's forced corrections<sup>[4](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example)</sup> |
| VQF | Drift at rest is the problem<sup>[19](https://bbs.robomaster.com/wiki/104016864/2150611)</sup> | TARS Go claims under 0.05° in 20 min at rest<sup>[9](https://bbs.robomaster.com/wiki/78919082/1980386)</sup> | Check dynamic response and computing load<sup>[18](https://bbs.robomaster.com/article/1972619)</sup> |
| Mahony | You need the lightest filter | 1.33 µs on the same board<sup>[1](https://github.com/Apollo-kernel/CtrBoard_H7_IMU_BMI088)</sup> | Set its sample frequency to your real rate<sup>[20](https://github.com/PurdueRM/Embedded-Control)</sup> |

2027 teams use both EKF and VQF<sup>[21](https://github.com/Bayekq/WHURM2027_sentry_mc02) [22](https://github.com/ZLLC-NEUQ/ZLLC_2027) [19](https://bbs.robomaster.com/wiki/104016864/2150611)</sup>. Leave out a magnetometer (compass), because motors and supercapacitors disturb it<sup>[23](https://github.com/pym96/MA_training)</sup>.

## Estimate chassis speed

- Do not integrate the accelerometer alone; the speed drifts quickly<sup>[24](https://github.com/jeffrey070318/infantry_balance_test)</sup>.
- Combine wheel speed and acceleration in a Kalman filter to reduce wheel slip errors<sup>[25](https://bbs.robomaster.com/article/810719) [26](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf)</sup>.
- Take turn rate from the IMU. Taurus (South China Agricultural University) saw large errors from swerve (steered wheel) encoders<sup>[27](https://bbs.robomaster.com/article/9453)</sup>.
- On wheel-legged robots, correct wheel speed for leg motion first<sup>[28](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)</sup>. When you detect slip, trust the filter's prediction over the wheels<sup>[29](https://bbs.robomaster.com/article/1883510)</sup>.

Check the current rules manual before you add sensors or modules.

## Read next

- **[Quaternion EKF attitude estimation example for the RoboMaster Type C board](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example)**: Start here: open C board EKF code with derivation, impact rejection, gyro bias handling and lock-up protection.
- **[XRobot BMI088 IMU driver with heater control and gyro calibration](https://github.com/xrobot-org/BMI088)**: BMI088 driver with heater control, a timed calibration routine and timestamped data.
- **[Why friction wheel vibration corrupts IMU pitch, and how to fix it](https://bbs.robomaster.com/article/1972619)**: Measured cause of friction wheel false pitch, with low-pass, notch, Mahony and VQF fixes compared.
- **[COD Team General Control System for DM-MC02 (STM32H723), Liaoning Univ. of Sci. and Tech., 2025](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf)** `EN`: English DM-MC02 guide with step-by-step gyro calibration and the local gravity setting.
- **[Serial-Leg Infantry Chassis Control Design, Tongji University SuperPower (RM2026)](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)** `EN`: English wheel-legged design that fuses leg-compensated wheel speed with IMU data and detects slip.
- **[Kalman and Bayesian Filters in Python: interactive book](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)** `EN`: Interactive English book on Kalman filters in Python, for readers new to the theory.

<details><summary>Sources (29)</summary>

1. [Apollo-kernel/CtrBoard_H7_IMU_BMI088: ](https://github.com/Apollo-kernel/CtrBoard_H7_IMU_BMI088), 2024
2. [NJUST Alliance RMCS_Slave Custom Controller Board Slides by Li Guijia (RM2026)](../translations/electrical/main-boards/njust-rmcs-slave-boards-2026/njust-rmcs-slave-boards-2026.pdf), Alliance, 2026
3. [LibXR / XRobot board support package for the MC02 board (STM32H723)](https://github.com/QDU-Robomaster/bsp-dev-mc02), QDU-Robomaster (Qingdao University), 2026
4. [Quaternion EKF attitude estimation example for the RoboMaster Type C board](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example), Wings of Dream (Harbin Engineering University), 2022
5. [Auto-Aim System Design (Chuangmeng Zhiyi, Harbin Engineering University, 2021)](https://github.com/QHaoooLG/Robomaster_QIQI), 2024
6. [Gyroscope Q&A: drift, update rate and gimbal stability (RM Roundtable 17)](https://bbs.robomaster.com/wiki/697214/6229), 2019
7. [Mechanical beginner tutorial 02: control basics and why hardware limits tuning](https://bbs.robomaster.com/article/1944677), AIM (University of Nottingham Ningbo China), 2026
8. [XRobot BMI088 IMU driver with heater control and gyro calibration](https://github.com/xrobot-org/BMI088), XRobot, 2026
9. [RM2027 heavy robot design: modular 42 mm launcher options](https://bbs.robomaster.com/wiki/78919082/1980386), TARS Go (Jilin University), 2027
10. [Xidian University IRobot: Full Technical Report (2022)](https://bbs.robomaster.com/article/9137), 2022
11. [Harbin Engineering University Dream Wings RM2021 Infantry Technical Report](https://bbs.robomaster.com/article/8525), 2021
12. [RMUA 2022 Technical Report, Northeastern University (China) Team Alkaid](../translations/autonomy/ai-challenge/neu-alkaid-rmua-report-2022/neu-alkaid-rmua-report-2022.pdf), 2023
13. [North China Univ. of Science and Technology Horizon Engineer Robot Technical Report (RM2024)](https://bbs.robomaster.com/article/9676), 2024
14. [RM2024 STM32G473 main control board with extension and debug boards](https://github.com/hkustenterprize/RM2024-MainControlBoard), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
15. [Attitude Estimation Guide for the Damiao F446 Board (EKF and Mahony), 2024](https://github.com/cmjang/F4_IMU_Altitude_EKF_Mahony), 2024
16. [Drone development lessons: flight testing, friction wheel balancing and fault log](https://bbs.robomaster.com/wiki/162719/22689), Hello World (Zhejiang University), 2024
17. [COD Team General Control System for DM-MC02 (STM32H723), Liaoning Univ. of Sci. and Tech., 2025](../translations/embedded/frameworks/ustl-cod-h7-control-template-2025/ustl-cod-h7-control-template-2025.pdf), 2026
18. [Why friction wheel vibration corrupts IMU pitch, and how to fix it](https://bbs.robomaster.com/article/1972619), 2026
19. [Folding sentry design for the RMUC 2027 tunnel (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2150611), Cangqiong (Hefei University of Technology), 2027
20. [Purdue RoboMaster firmware for all robots (STM32, FreeRTOS)](https://github.com/PurdueRM/Embedded-Control), Purdue RoboMaster (Purdue University), 2026
21. [2027 sentry firmware for two DM-MC02 boards](https://github.com/Bayekq/WHURM2027_sentry_mc02), Wuhan University RoboMaster team, 2027
22. [ZLLC RM2027 firmware framework on STM32H723 with FreeRTOS](https://github.com/ZLLC-NEUQ/ZLLC_2027), ZLLC (Northeastern University at Qinhuangdao), 2027
23. [Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training), 2024
24. [Wheel-Legged Robot Control Theory Handbook: LQR and VMC (unverified draft)](https://github.com/jeffrey070318/infantry_balance_test), 2026
25. [Shanhai Jijia: Motion Compensation for a Spinning Omni-Wheel Chassis (RM2025)](https://bbs.robomaster.com/article/810719), 2025
26. [Offset Parallel Wheel-Legged Balancing Inspection Robot, Hebei Univ. of Tech. Thesis (2026)](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf), 2026
27. [Sentry Technical Report, South China Agricultural University Taurus (RM2023)](https://bbs.robomaster.com/article/9453), 2023
28. [Serial-Leg Infantry Chassis Control Design, Tongji University SuperPower (RM2026)](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf), SuperPower, 2026
29. [RM2026 offset parallel wheel-legged robot firmware (hero and sentry)](https://bbs.robomaster.com/article/1883510), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026

</details>

<sub>Written from 222 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
