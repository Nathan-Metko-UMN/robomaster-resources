# Chassis control and power limiting

[Home](../README.md) › [Guides](README.md)

**In short:** Predict how much power the motors will draw, then reduce the wheel commands before you send them. Passion (Nanchang University) reported no over-power cases in 2026 with this approach, and ENTERPRIZE (HKUST) reported no health lost to over-power in 2024<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf) [2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup>. If your robot has four omni or mecanum wheels (wheels with rollers that allow sideways driving), start by scaling all four speed targets by one factor. This keeps the direction of travel<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)</sup>.

## What happens if you draw too much

Limits change by season, so check the current manual.

- **Penalty, 2027:** power is checked at 10 Hz against a 60 J energy buffer. If the buffer is empty and you are still over the limit, the chassis loses power for 5 s<sup>[3](https://bbs.robomaster.com/article/1969149) [4](https://bbs.robomaster.com/article/1969150)</sup>.
- **What 60 J allows:** 10 W over the limit for 6 s, or 60 W over for 1 s<sup>[5](https://bbs.robomaster.com/article/715177)</sup>.
- **Swerve (wheels that steer):** steering motors count toward chassis power in the 2025 rules, but not in 2027<sup>[6](https://bbs.robomaster.com/article/714992) [7](https://bbs.robomaster.com/article/1969149)</sup>.

## Build your first limiter in this order

1. **Check the wheels.** With wheels off the ground, test forward and left at 0.2 m/s, rotation at 0.5 rad/s, then the failsafe stop<sup>[8](https://github.com/yongkangc871/M3508_Lib)</sup>. If motion is wrong, fix motor IDs and directions, not signs in the formulas<sup>[9](https://github.com/BAOXI11/CBoard_Omni_Chassis)</sup>.
2. **Log one motor.** Record current, speed and power, with a power meter feeding only that motor and its controller<sup>[10](https://github.com/TGURM304/PowerManager)</sup>. Put load on the motor, because unloaded current data is wrong<sup>[11](../translations/embedded/chassis-control/maxwelldemonlin-motor-power-control/maxwelldemonlin-motor-power-control.pdf)</sup>.
3. **Fit the model.** Find k1, k2 and k3 in: power = torque × speed + k1 × abs(speed) + k2 × torque² + k3<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule) [12](https://bbs.robomaster.com/wiki/36827278/1647282)</sup>. Team 304 (Tiangong University) shares a fitting script for a similar model<sup>[10](https://github.com/TGURM304/PowerManager)</sup>.
4. **Limit every cycle.** Compute wheel speed targets, predict total power, scale the targets if it is over the limit, then run the wheel speed controllers<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)</sup>. Never let the factor exceed 1<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)</sup>.
5. **Correct model error.** Adjust the limit with a proportional (P) loop on buffer or supercapacitor energy. HKUST found that a derivative (D) term easily caused oscillation<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup>.
6. **Add a fallback.** If the referee and supercapacitor links both fail, HKUST uses 0.85 × the last valid limit<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup>.
7. **Add boost last.** A supercapacitor stores energy for short bursts. For a 100 W limit, 304 suggests a target of 120 W × (0.5 + 0.5 × remaining energy fraction)<sup>[10](https://github.com/TGURM304/PowerManager)</sup>.

## When to use a different method

| Method | Choose it when | Reported result | Watch out for |
|---|---|---|---|
| One factor on speed targets | First limiter | HUST, 2023: stable about 3 W below an 80 W limit<sup>[13](../translations/embedded/chassis-control/hust-infantry-power-control-2023/hust-infantry-power-control-2023.pdf)</sup> | Passion's equations assume P-only wheel control<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)</sup> |
| Buffer feedback only | No motor model and no supercapacitor | One 2023 robot: current × (buffer/60)² from 20 to 60 J, cubed below 20 J<sup>[14](https://bbs.robomaster.com/article/9377)</sup> | Fails with a supercapacitor, which hides the excess<sup>[15](https://github.com/MaxwellDemonLin/Motor-modeling-and-power-control)</sup> |
| Power shared by speed error | You limit torque, and equal scaling bends straight driving<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup> | HKUST, 2024: no health lost<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup> | Jitter at small errors<sup>[2](https://github.com/hkustenterprize/RM2024-PowerModule)</sup>; Passion saw drift while spinning<sup>[1](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)</sup> |
| Model refitted while driving | Motors or robot weight vary | Hefei University of Technology: error within 2 W after a while<sup>[16](https://bbs.robomaster.com/wiki/39659128/1682445)</sup> | Pause updates during long constant-speed driving<sup>[17](https://bbs.robomaster.com/wiki/36827278/1647279)</sup> |

## Fix common problems

- **Path bends while spinning:** add yaw motor speed × a delay of 1 to 10 ms to the gimbal-to-chassis angle. Tune the delay at high spin<sup>[18](https://bbs.robomaster.com/article/9137)</sup>.
- **Power spikes when spin ends:** keep turning the same way until nearly aligned with the gimbal (turret), then straighten<sup>[19](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf) [20](https://github.com/zpclyn/Mas2024_Infantry_Control)</sup>.
- **Swerve wheels turn too far:** if steering error exceeds 90°, rotate the target 180° and reverse the drive wheel<sup>[21](https://github.com/LYHrmer/Rudder-Swerve-Control)</sup>.
- **Swerve drags sideways:** multiply drive speed by the cube of cos(steering error)<sup>[21](https://github.com/LYHrmer/Rudder-Swerve-Control)</sup>.
- **Balancing robot falls:** do not limit power by clamping wheel torque<sup>[19](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf)</sup>. Lower the speed limit as capacitor energy drops<sup>[22](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf)</sup>.

## Test before a match

- **Tune with the limiter on.** Qingdao University skipped this in 2023, and its fault stayed hidden until matches<sup>[23](https://bbs.robomaster.com/article/9568)</sup>.
- **Test hard cases:** starts, stops, slopes and stalled wheels<sup>[24](https://bbs.robomaster.com/wiki/697214/5561)</sup>. TCN (Liaoning Petrochemical University) found that a claimed 2 W error held only at steady state<sup>[25](https://bbs.robomaster.com/wiki/46351571/1894510)</sup>.
- **Plot buffer energy.** It should dip during starts and stops, then recover at constant speed<sup>[24](https://bbs.robomaster.com/wiki/697214/5561)</sup>.
- **Check the referee power module** against a meter on a constant load. Request repair if it is off by more than 5%<sup>[26](https://bbs.robomaster.com/article/804681)</sup>.

## Read next

- **[Four-Wheel Chassis Power Allocation Algorithm, Nanchang University Passion (2026)](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf)** `EN`: Start here: English derivation and code for one-factor speed scaling, the recommended first limiter.
- **[Chassis power prediction, limiting and allocation module (304 team)](https://github.com/TGURM304/PowerManager)**: Open limiter code with a fitting script, starting coefficients and a supercapacitor example.
- **[Motor Modeling and Power Control Report by MaxwellDemonLin](../translations/embedded/chassis-control/maxwelldemonlin-motor-power-control/maxwelldemonlin-motor-power-control.pdf)** `EN`: English M3508 and C620 power model with common deployment problems; read it before logging motor data.
- **[HKUST RM2024 chassis power control module with online motor model fitting](https://github.com/hkustenterprize/RM2024-PowerModule)**: HKUST's match-tested code: live fitting, error-based sharing, energy loop and link-failure fallbacks.
- **[Infantry Chassis Power Control Notes, HUST Infantry (2023)](../translations/embedded/chassis-control/hust-infantry-power-control-2023/hust-infantry-power-control-2023.pdf)** `EN`: English notes on data collection, fitting and target scaling when wheel loops use an integral term.
- **[Chassis Power Control Algorithm for All Configurations, Shanhai Jijia (2026 pre-release)](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf)** `EN`: English design covering spin exit, uphill power sharing and balancing robots.

<details><summary>Sources (26)</summary>

1. [Four-Wheel Chassis Power Allocation Algorithm, Nanchang University Passion (2026)](../translations/embedded/chassis-control/nanchang-passion-chassis-power-control-2026/nanchang-passion-chassis-power-control-2026.pdf), Passion, 2026
2. [HKUST RM2024 chassis power control module with online motor model fitting](https://github.com/hkustenterprize/RM2024-PowerModule), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
3. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
4. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969150), 2026
5. [User manual for the RM2025 Supercapacitor Module Plus](https://bbs.robomaster.com/article/715177), Stellaris (Guilin University of Technology), 2025
6. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.2.0](https://bbs.robomaster.com/article/714992), 2025
7. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
8. [M3508 and C620 mecanum chassis firmware for STM32G474](https://github.com/yongkangc871/M3508_Lib), 2026
9. [Three-wheel and four-wheel omni chassis firmware for the DJI Type C board](https://github.com/BAOXI11/CBoard_Omni_Chassis), 2026
10. [Chassis power prediction, limiting and allocation module (304 team)](https://github.com/TGURM304/PowerManager), 304 (Tiangong University), 2026
11. [Motor Modeling and Power Control Report by MaxwellDemonLin](../translations/embedded/chassis-control/maxwelldemonlin-motor-power-control/maxwelldemonlin-motor-power-control.pdf), 2026
12. [HIT Weihai 2026 sentry: RT-Thread firmware and dual-yaw LQR control](https://bbs.robomaster.com/wiki/36827278/1647282), HERO (Harbin Institute of Technology, Weihai), 2026
13. [Infantry Chassis Power Control Notes, HUST Infantry (2023)](../translations/embedded/chassis-control/hust-infantry-power-control-2023/hust-infantry-power-control-2023.pdf), 2023
14. [RM2023 Robot Technical Report (Chang'an University VGD)](https://bbs.robomaster.com/article/9377), 2023
15. [Motor power model and chassis power control for supercapacitor robots](https://github.com/MaxwellDemonLin/Motor-modeling-and-power-control), 2026
16. [RM2026 steered-wheel infantry: design validation and drop tests](https://bbs.robomaster.com/wiki/39659128/1682445), Cangqiong (Hefei University of Technology), 2026
17. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
18. [Xidian University IRobot: Full Technical Report (2022)](https://bbs.robomaster.com/article/9137), 2022
19. [Chassis Power Control Algorithm for All Configurations, Shanhai Jijia (2026 pre-release)](../translations/embedded/chassis-control/shanhai-jijia-chassis-power-control-2026/shanhai-jijia-chassis-power-control-2026.pdf), 2026
20. [2024 mecanum infantry firmware with a documented chassis power limiter](https://github.com/zpclyn/Mas2024_Infantry_Control), Shanhai Mas (Hebei University of Technology), 2024
21. [Four-wheel swerve chassis control layer for STM32F407](https://github.com/LYHrmer/Rudder-Swerve-Control), Qiqi (Shandong University of Technology), 2026
22. [Serial-Leg Infantry Chassis Control Design, Tongji University SuperPower (RM2026)](../translations/embedded/balance-control/tongji-superpower-serial-leg-control-2026/tongji-superpower-serial-leg-control-2026.pdf), SuperPower, 2026
23. [Qingdao University Future (Weilai) RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9568), 2023
24. [RM Roundtable 6: chassis power limiting for infantry and hero](https://bbs.robomaster.com/wiki/697214/5561), 2019
25. [TCN 2026 hero: match failures and testing blind spots](https://bbs.robomaster.com/wiki/46351571/1894510), TCN (Liaoning Petrochemical University), 2026
26. [RoboMaster Referee System FAQ V2.4 (2026-01-30)](https://bbs.robomaster.com/article/804681), 2025

</details>

<sub>Written from 507 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
