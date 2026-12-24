# Balancing robot control

[Home](../README.md) › [Guides](README.md)

**In short:** Keep the robot upright with LQR: motor torque equals precomputed gains times the measured state (tilt, position, speeds). The right gains change with leg length, so teams store each gain as a function of leg length<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862) [2](https://bbs.robomaster.com/wiki/431158/43227) [3](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)</sup>. VMC (virtual model control) then turns the wanted leg force and hip torque into joint motor torques<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862) [4](https://bbs.robomaster.com/wiki/21898602/837437)</sup>. Start with a 6-state LQR for each leg on flat ground, and move to a 10-state whole-robot LQR once it works<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup>.

## Get it standing: seven steps in order

1. **Measure the real robot.** Weigh it assembled and find its center of mass<sup>[6](https://bbs.robomaster.com/article/1944677)</sup>. Check the wheel radius in code; a wrong value nearly stopped one robot from standing<sup>[7](https://github.com/Luo25177/wheel-legged)</sup>.
2. **Compute gains offline.** Solve LQR in MATLAB every 10 mm of leg length and fit each gain as a cubic<sup>[2](https://bbs.robomaster.com/wiki/431158/43227) [8](https://bbs.robomaster.com/article/43412)</sup>. Repeat after any change that moves the center of mass<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup>.
3. **Hunt for sign errors.** Compare the leg Jacobian (the matrix linking joint speeds to leg motion) with a numerical one, then check motor torque directions<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup>.
4. **Simulate.** Helios (SWJTU) exposed bugs early this way<sup>[9](https://bbs.robomaster.com/article/9565)</sup>.
5. **Stand in stages.** Check sensor estimates with the robot supported and hanging<sup>[10](https://bbs.robomaster.com/wiki/79756928/2000169)</sup>. Balance with joints locked, then add VMC<sup>[11](https://bbs.robomaster.com/article/55220)</sup>.
6. **Tune the 6-state version in order:** leg length, leg split (angle between the legs), balance, roll, yaw<sup>[7](https://github.com/Luo25177/wheel-legged)</sup>. Recheck leg length on the ground; one robot needed a much larger D gain there than on a stand<sup>[7](https://github.com/Luo25177/wheel-legged)</sup>.
7. **Add difficulty slowly.** Drive slowly, vary leg length, then test slip and jumps<sup>[10](https://bbs.robomaster.com/wiki/79756928/2000169)</sup>.

## Which controller to choose

| Option | Choose it when | Size | Watch out for |
|---|---|---|---|
| 6-state LQR per leg | First standing, flat ground<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup> | 12 gains<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup> | Separate yaw and leg loops can conflict<sup>[11](https://bbs.robomaster.com/article/55220)</sup> |
| 10-state LQR | Self-righting, one-leg step climbing<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup> | 40 gains<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup> | COD (USTL) saw divergence at high speed<sup>[12](https://bbs.robomaster.com/wiki/87269098/1999512)</sup> |
| LQR plus incremental MPC (predictive control) | Wheel motors cannot reach the requested torque<sup>[10](https://bbs.robomaster.com/wiki/79756928/2000169)</sup> | 6 states, horizon 5<sup>[10](https://bbs.robomaster.com/wiki/79756928/2000169)</sup> | RoboBraver (UESTC Zhongshan) lost some acceleration<sup>[13](https://bbs.robomaster.com/wiki/91166/22843)</sup> |

Skip MPC with hard limits for now: Shanhai Jijia (HEBUT) found it too complex to deploy<sup>[10](https://bbs.robomaster.com/wiki/79756928/2000169)</sup>.

## Numbers to start from

In LQR, Q penalizes state errors and R penalizes motor effort.

| Item | Value |
|---|---|
| Control loop | 500 Hz to 1 kHz<sup>[14](https://github.com/QDU-Robomaster/Wheelleg) [15](https://github.com/Tensor-0/rm-biased-parallel-controller)</sup> |
| 6-state weights (leg angle, position, pitch, each followed by its rate) | Q = diag(1, 1, 500, 50, 5000, 1), R = diag(1, 0.25); FYT (CSU), simulated at 208 mm leg length<sup>[8](https://bbs.robomaster.com/article/43412)</sup> |
| 10-state weights | Pitch 10000, leg angles 1000, position 10, others 1; R = 50 per wheel, 1 per hip; HKU Astar<sup>[16](https://github.com/HKUAstar/Balance-Model-2026)</sup> |
| Leg length error | About 1 cm or less<sup>[17](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf) [18](https://bbs.robomaster.com/wiki/31962716/1514585)</sup> |
| Lift-off (wheel in the air) | Support force below 10 to 30 N, by robot<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862) [15](https://github.com/Tensor-0/rm-biased-parallel-controller) [17](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf)</sup> |
| Slip | Left and right contact speeds differ by 0.05 to 0.15 m/s<sup>[8](https://bbs.robomaster.com/article/43412)</sup> |

Set your own lift-off threshold from a logged drop off a step<sup>[2](https://bbs.robomaster.com/wiki/431158/43227)</sup>.

## If it falls, find the symptom here

| Symptom | Likely cause | Fix |
|---|---|---|
| Falls when a wheel rolls on a ball | Wheel speed spike | Blend IMU acceleration with wheel speed in a Kalman filter<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862) [13](https://bbs.robomaster.com/wiki/91166/22843)</sup> |
| Unstable in the air | Ground feedback still active | Keep only leg angle and rate terms, in hip torque<sup>[3](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf) [8](https://bbs.robomaster.com/article/43412)</sup> |
| Legs split in turns | Uneven wheel torque | PD on the leg angle difference<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862)</sup> |
| Leans outward in turns | Soft leg-length control | Add roll compensation and centripetal feedforward<sup>[1](https://bbs.robomaster.com/wiki/49406239/1942862)</sup> |
| Drifts to one side | Off-center mass | Center the mass; a position offset did not help HKU<sup>[19](https://github.com/jeffrey070318/infantry_balance_test)</sup> |
| Gas-spring robot tips or misreads lift-off | Spring force ignored | Measure it; add it to leg control and lift-off math<sup>[20](https://bbs.robomaster.com/wiki/49406239/1942856)</sup> |
| Violent shaking | Late motor feedback or loose leg joints | Raise CAN message and control rates; reduce play<sup>[7](https://github.com/Luo25177/wheel-legged) [21](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf)</sup> |

LQR only works near upright, so stop it at severe tilt<sup>[5](https://github.com/jeffrey070318/infantry_balance_test)</sup>. After self-righting, sit down before standing up<sup>[3](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)</sup>.

## Climb steps first, jump later

- **Climb without jumping:** extend the legs, hit the step, detect the tilt, then retract<sup>[22](https://bbs.robomaster.com/article/9657)</sup>. Timing is more forgiving than in a jump<sup>[22](https://bbs.robomaster.com/article/9657)</sup>.
- **Tune jumps in parts:** takeoff, then leg retraction, then airborne mode<sup>[23](https://bbs.robomaster.com/article/1969319)</sup>.
- **Trigger with a distance sensor:** operators cannot judge takeoff in first-person view<sup>[24](https://bbs.robomaster.com/wiki/91166/814277)</sup>. For a 20 cm step, CUBOT (CUMT) jumps at 0.31 x speed (meters, m/s), above 0.8 m/s<sup>[24](https://bbs.robomaster.com/wiki/91166/814277)</sup>.
- **Set a pass test:** SuperPower (Tongji) requires 20 self-rights in a row per fallen pose<sup>[25](https://bbs.robomaster.com/wiki/24617704/868054)</sup>. It also requires ten completed jumps per type among scattered balls, with at most two losing balance after landing<sup>[25](https://bbs.robomaster.com/wiki/24617704/868054)</sup>.

Check the current manual for step heights and power limits.

## Read next

- **[Serial-Leg Infantry Chassis Control Design, Tongji University SuperPower (RM2026)](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)** `EN`: Read first. English: complete 10-state design with gain scheduling, lift-off detection, jumping and recovery.
- **[Wheel-legged balancing infantry firmware with LQR and VMC on STM32H723](https://github.com/Tensor-0/rm-biased-parallel-controller)** `EN`: English-documented 1 kHz LQR and VMC firmware with weights and thresholds to compare with yours.
- **[Serial wheel-legged robot modeling and LQR gain generation in MATLAB](https://github.com/Particlela/WBR_simulation)**: MATLAB workflow for step 2: from a serial-leg model to a gain file that firmware includes.
- **[HKU Astar 2026 wheel-legged robot dynamics model and LQR design (MATLAB)](https://github.com/HKUAstar/Balance-Model-2026)**: MATLAB and C example of a 10-state LQR with real masses and weights.
- **[Offset Parallel Wheel-Legged Balancing Inspection Robot, Hebei Univ. of Tech. Thesis (2026)](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf)** `EN`: English thesis with real-robot numbers for leg control, lift-off, jumping and yielding to pushes.
- **[Wheel-Legged Robot Control Theory Handbook: LQR and VMC (unverified draft)](https://github.com/jeffrey070318/infantry_balance_test)**: Chinese handbook, unverified draft: compares 6-state and 10-state LQR and lists VMC checks.

<details><summary>Sources (25)</summary>

1. [RM2026 hero firmware design on STM32F4 and FreeRTOS](https://bbs.robomaster.com/wiki/49406239/1942862), RPS (China University of Petroleum, East China), 2026
2. [RM2024 wheel-legged infantry: LQR and VMC control design](https://bbs.robomaster.com/wiki/431158/43227), FYT (Central South University), 2024
3. [Serial-Leg Infantry Chassis Control Design, Tongji University SuperPower (RM2026)](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf), SuperPower, 2026
4. [Infantry design options: serial-leg vs parallel-leg wheel-legged chassis](https://bbs.robomaster.com/wiki/21898602/837437), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
5. [Wheel-Legged Robot Control Theory Handbook: LQR and VMC (unverified draft)](https://github.com/jeffrey070318/infantry_balance_test), 2026
6. [Mechanical beginner tutorial 02: control basics and why hardware limits tuning](https://bbs.robomaster.com/article/1944677), AIM (University of Nottingham Ningbo China), 2026
7. [Wheel-legged balancing robot firmware with LQR and leg-length PID](https://github.com/Luo25177/wheel-legged), 2025
8. [Central South University FYT Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/43412), 2024
9. [Southwest Jiaotong University Helios RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9565), 2023
10. [Wheel-legged tunnel infantry: control design with LQR and incremental MPC](https://bbs.robomaster.com/wiki/79756928/2000169), Shanhai Jijia (Hebei University of Technology), 2027
11. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
12. [Wheel-legged infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/1999512), COD (University of Science and Technology Liaoning), 2027
13. [RoboBraver control notes: wheel-legged balancing infantry and drone endurance](https://bbs.robomaster.com/wiki/91166/22843), RoboBraver (University of Electronic Science and Technology of China, Zhongshan Institute), 2024
14. [Wheelleg: LibXR wheel-legged chassis control module](https://github.com/QDU-Robomaster/Wheelleg), QDU-Robomaster (Qingdao University), 2026
15. [Wheel-legged balancing infantry firmware with LQR and VMC on STM32H723](https://github.com/Tensor-0/rm-biased-parallel-controller), 2026
16. [HKU Astar 2026 wheel-legged robot dynamics model and LQR design (MATLAB)](https://github.com/HKUAstar/Balance-Model-2026), HKU Astar (University of Hong Kong), 2026
17. [Offset Parallel Wheel-Legged Balancing Inspection Robot, Hebei Univ. of Tech. Thesis (2026)](../translations/mechanical/balance-infantry/hebut-wheel-legged-balance-thesis-2026/hebut-wheel-legged-balance-thesis-2026.pdf), 2026
18. [Infantry build review: legged robot and tunnel-passing robot](https://bbs.robomaster.com/wiki/31962716/1514585), Nautilus (Wuhan Institute of Technology), 2026
19. [HKU Wheel-Legged Balance Infantry: Mechanical and Control Summary, 2024 Season](https://github.com/jeffrey070318/infantry_balance_test), 2026
20. [Wheel-legged hero problems and fixes: yaw response, gas springs, liftoff](https://bbs.robomaster.com/wiki/49406239/1942856), RPS (China University of Petroleum, East China), 2026
21. [Chassis Power Control Algorithm for All Configurations, Shanhai Jijia (2026 pre-release)](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf), 2026
22. [RM2024 compact wheel-legged infantry CAD from Wuhan Institute of Technology](https://bbs.robomaster.com/article/9657), Wuhan Institute of Technology, 2024
23. [Serial-leg balancing infantry control and chassis power limiting (early release)](https://bbs.robomaster.com/article/1969319), 2026
24. [CUBOT engineer arm and wheel-legged jump control report](https://bbs.robomaster.com/wiki/91166/814277), CUBOT (China University of Mining and Technology), 2025
25. [SuperPower RM2026 season plan: serial wheel-legged infantry R&D points](https://bbs.robomaster.com/wiki/24617704/868054), SuperPower (Tongji University), 2026

</details>

<sub>Written from 347 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
