# Shenyang Aerospace University TUP: 2022 Balancing Infantry Plan for the RMUT Single Events

<!-- source: https://bbs.robomaster.com/article/8739 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: TUP's 2022 plan for a wheel-legged balancing infantry: gimbal and shooter choices, LQR balance model, leg control, test plan, weekly schedule and budget. -->

Season plan by team TUP (Shenyang Aerospace University), dated December 2021, for a wheel-legged balancing infantry in the 2022 RMUT infantry racing and smart shooting event. It is a plan with simulation claims but no robot test data. It follows the 2022 event rules, so check the current rules before using it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/161922mfccl2cgsa1sggzl.attach/%E6%B2%88%E9%98%B3%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%20TUP%20RoboMaster%202022%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E5%8D%95%E9%A1%B9%E8%B5%9B%20%E6%AD%A5%E5%85%B5%E7%AB%9E%E9%80%9F%E4%B8%8E%E6%99%BA%E8%83%BD%E5%B0%84%E5%87%BB%EF%BC%88%E5%B9%B3%E8%A1%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/8739) · 23 pages · TUP, Shenyang Aerospace University · 2022

## Key points

- Event as the team reads it: the robot passes points A, B and C, then hits the power rune from point D. It has 50 projectiles, and at least two rune blades must be hit to score. The team therefore puts accuracy and reliability first.
- Gimbal: the pitch axis is driven through a simple linkage to lower the upper gimbal's center of mass, and the gimbal is balanced to unload the motor. Ammo feeds from below to lighten the yaw and pitch axes.
- To reduce gimbal wobble, the plan replaces the previous turntable bearing with a more precise crossed roller bearing. A barrel is also added inside the muzzle speed module to tighten the trajectory.
- Shooter: friction wheels run on 3508 motors with the gearboxes removed, and a 6020 motor serves as a counterweight. A vertical friction wheel layout is to be tried. Each projectile should sit in the same position before it touches the wheels.
- Chassis: direct-drive hub motors and joint motors both come from Direct Drive Technology (Benmo), chosen for precise torque control. One DJI C board runs the whole robot under FreeRTOS, and an MPU9250 module provides the chassis attitude.
- Balance control: a Newton-Euler model is linearized at the upright position, and LQR gains come from solving the Riccati equation in MATLAB. The team reports good results in Simulink only. Controller code is generated from MATLAB together with CubeMX.
- Check the printed equations before reusing them. The center-of-mass height uses sine where cosine is expected, and some acceleration terms show M where L is expected. The model is a two-wheeled cart and does not include leg kinematics.
- Leg joints: the joint motors imitate a spring and damper, with two-stage stiffness and separate compression and rebound damping. For a jump, joint torque is commanded directly, then spring-damper mode returns at full extension.
- Gimbal control is cascaded PID with an incomplete derivative term. The friction wheels use ADRC (active disturbance rejection control) to limit the speed drop caused by each projectile.
- Planned stability tests: fast driving over tactile paving, ramp jumps, hero collisions, kicks, driving against a wall and a shifted center of mass. Accuracy tests and full match simulation with the operator follow.
- The budget lines add up to about 25,400 (currency not stated, presumably RMB): 9,800 for development, 9,720 for travel and 5,900 for iterations. Listed funding is 17,000, from the school and student innovation projects.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Rule analysis and overall technical approach |
| 5 | Mechanical design table: chassis, gimbal, shooter |
| 6-7 | Motor choice, hardware block diagram, power tree, board risks, IMU |
| 7-9 | FreeRTOS tasks, remote control link, CAN and peripheral allocation |
| 9-10 | Control overview: LQR, cascaded PID, ADRC |
| 10-11 | Chassis dynamics derivation |
| 12 | MATLAB code generation and leg joint control |
| 13 | Test plan |
| 13-19 | Weekly schedule by group, September to May |
| 19-20 | Staffing and team roles |
| 20-21 | Budget and funding |
| 22 | References, including the ETH Ascento paper |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
