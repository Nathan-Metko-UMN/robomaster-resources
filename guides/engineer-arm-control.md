# Engineer arm control

[Home](../README.md) › [Guides](README.md)

**In short:** Start with a six-axis arm whose last three axes meet at one point. That shape lets you turn a gripper pose into joint angles with direct equations, called closed-form inverse kinematics (IK)<sup>[1](https://bbs.robomaster.com/wiki/36756457/1645626)</sup>. Several 2026 teams pair this IK or a similar solver with gravity feedforward, which is motor torque that carries the arm's own weight<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648) [3](https://bbs.robomaster.com/wiki/36312070/1638380) [4](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)</sup>. Next, add one-key pickup sequences, and let the operator do the final insertion by hand<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648) [5](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup>.

## Build a first arm in seven steps

1. **Check the geometry model.** Compare computed gripper positions with the measured arm. FYT (Central South) matched within 1 cm<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648)</sup>.
2. **Weigh each finished link** with its motor, screws and cables. SolidWorks mass reads low<sup>[6](https://bbs.robomaster.com/wiki/36312070/1638379) [3](https://bbs.robomaster.com/wiki/36312070/1638380)</sup>.
3. **Tune each joint's PID (error-correcting control) without gravity compensation.** Limit only the PID output, then add gravity feedforward after the limiter<sup>[4](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)</sup>.
4. **Pick one IK solution.** You get up to eight. Discard those outside joint limits, then take the smallest weighted joint change<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648) [7](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup>.
5. **Smooth every target.** Use cubic or S-curve paths for one-key moves and a low-pass filter for live operator input<sup>[1](https://bbs.robomaster.com/wiki/36756457/1645626) [8](https://bbs.robomaster.com/wiki/86858058/2009420)</sup>.
6. **Build one-key sequences.** Interpolate joint angles for large moves, and move the gripper in a straight line when gripping<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648)</sup>.
7. **Plan for failed steps.** Give each step a timeout, and let the operator stop or step back<sup>[9](https://bbs.robomaster.com/article/9121) [10](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf)</sup>.

## Check these before the arm moves

- Confirm that software or hardware can cut off every motor<sup>[11](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32)</sup>.
- Do not assume one lost motor disables the rest. DreamChaser (BIT) needs a separate disable call<sup>[12](../translations/embedded/engineer-control/bit-dual-arm-control-2026/bit-dual-arm-control-2026.pdf)</sup>.
- Set your arm's real joint limits. A library default of ±π is not safe<sup>[13](https://github.com/NomadJoeviolet/Double7RArm)</sup>.
- Test with a motor emulator, then check live angles in a view-only mode<sup>[14](https://github.com/illini-robomaster/Engineer2026_Control)</sup>.
- Give the operator an abort key and a key for each motor<sup>[15](https://bbs.robomaster.com/article/9442)</sup>.

## Numbers to aim for

- **Steady-state error:** under 0.1° per joint with gravity compensation, I Hiter (HIT), 2025<sup>[16](https://bbs.robomaster.com/wiki/8628672/573085)</sup>.
- **Control period:** 2 to 4 ms<sup>[8](https://bbs.robomaster.com/wiki/86858058/2009420) [17](https://github.com/GgbNnD/Engineer-Components) [18](https://github.com/RoboMaster-DLMU-CONE/yandy-arm)</sup>.
- **Settling after a 45° step:** about 0.51 s at HIT Shenzhen, down from 0.89 s, using a tracking differentiator (a target smoother)<sup>[1](https://bbs.robomaster.com/wiki/36756457/1645626)</sup>.
- **Homing speed:** 0.3 rad/s, the default at Illini RoboMaster (UIUC)<sup>[14](https://github.com/illini-robomaster/Engineer2026_Control)</sup>.
- **Full assembly path (RMUC 2026):** insert 100 mm, lift 100 mm, rotate 90° up, then rotate to the target angle<sup>[19](https://bbs.robomaster.com/article/809871)</sup>. Check the current manual before coding it.

## Fix common problems

- **Arm sags or creeps:** add gravity feedforward. One IRobot (Xidian) joint needed over 13 Nm stretched out but under 1 Nm vertical<sup>[6](https://bbs.robomaster.com/wiki/36312070/1638379) [20](https://bbs.robomaster.com/wiki/9044052/581788)</sup>.
- **Arm jerks at startup:** wait for fresh motor feedback, then start from measured angles<sup>[21](https://bbs.robomaster.com/article/761042) [12](../translations/embedded/engineer-control/bit-dual-arm-control-2026/bit-dual-arm-control-2026.pdf)</sup>.
- **Joints jump when modes change:** one pose has several joint solutions, so recompute targets at each switch to avoid a jump<sup>[22](https://bbs.robomaster.com/wiki/24969388/874074) [23](https://bbs.robomaster.com/article/9342)</sup>.
- **Wrist speed spikes:** two wrist axes have lined up (a singularity). Reuse the previous values for those joints<sup>[1](https://bbs.robomaster.com/wiki/36756457/1645626) [4](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)</sup>.
- **Motors overheat pushing on the assembly core:** let the arm give way. WEILAI (Qingdao) shifts each joint's target using its leftover torque<sup>[24](https://bbs.robomaster.com/article/1892262)</sup>.

## When to use another control method

| Method | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Closed-form IK, six axes | Default for a first arm | DreamChaser: about 40 µs, under 1 cm bench error<sup>[7](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup> | Several solutions to filter<sup>[2](https://bbs.robomaster.com/wiki/36259839/1694648)</sup> |
| Closed-form IK, seven axes, one fixed | Your arm has seven axes | Taurus (SCAU): 91.78 µs<sup>[4](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)</sup> | Fits only that arm's geometry<sup>[25](https://github.com/hurry-debugger/TaurusArm)</sup> |
| Damped least squares (iterative IK) | Small seven-axis moves<sup>[12](../translations/embedded/engineer-control/bit-dual-arm-control-2026/bit-dual-arm-control-2026.pdf)</sup> | DreamChaser: 99.758% of wrist test targets solved<sup>[7](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup> | Can stick at a joint limit<sup>[12](../translations/embedded/engineer-control/bit-dual-arm-control-2026/bit-dual-arm-control-2026.pdf)</sup> |
| Custom controller drives joints directly | Little development time<sup>[26](https://bbs.robomaster.com/wiki/21484196/1184734)</sup> | None reported | Manual assembly overloaded ENTERPRIZE's (HKUST) operator<sup>[5](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup> |
| OMPL (path-planning library) | Avoiding obstacles<sup>[5](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup> | CONE (Dalian Maritime): under 1 s per plan<sup>[18](https://github.com/RoboMaster-DLMU-CONE/yandy-arm)</sup> | Random detours<sup>[16](https://bbs.robomaster.com/wiki/8628672/573085)</sup> |
| Drag teaching (record and replay) | Fixed pickup points | Alliance (NJUST): sequence in minutes, 2024<sup>[27](https://github.com/Smoaflie/2024_Alliance_Engineer)</sup> | Jerky; later dropped<sup>[27](https://github.com/Smoaflie/2024_Alliance_Engineer) [10](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf)</sup> |

Leave MoveIt (robot-arm planning software) for later. RobotPilots (Shenzhen University) planned it for 2026 but fell back to a simpler setup, citing too few people and no visual feedback<sup>[28](https://bbs.robomaster.com/article/1970326)</sup>.

## Read next

- **[Engineer Robot Embedded Control, South China Agricultural University Taurus (RM2026)](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf)** `EN`: Start here: English report on fast seven-axis IK, gravity feedforward and limited PID output, with timings.
- **[Illini RoboMaster 2026 engineer arm control (ROS 2, MoveIt2, AprilTag teleop)](https://github.com/illini-robomaster/Engineer2026_Control)** `EN`: English ROS 2 and MoveIt 2 arm code with homing, an emulator and a view-only mode for safe testing.
- **[Engineer-Components: C++ arm control library for engineer robots](https://github.com/GgbNnD/Engineer-Components)**: C++ arm control library with gravity compensation, IK and a measured cycle time.
- **[Gravity compensation fitting tool for 6-DOF arms, exports a C header](https://github.com/yagami-light7/gravity_identification)**: Fits gravity compensation for six-axis arms and exports a C header.
- **[RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)** `EN`: English report on semi-automatic assembly: path planning, recovery and manual insertion.
- **[Modern Robotics: free textbook, video lectures, Coursera courses and code library](https://hades.mech.northwestern.edu/index.php/Modern_Robotics)** `EN`: Free English textbook, videos and code for learning arm kinematics and control.

<details><summary>Sources (28)</summary>

1. [Engineer robot arm control and firmware design](https://bbs.robomaster.com/wiki/36756457/1645626), Nangong Xiaoying (Harbin Institute of Technology, Shenzhen), 2026
2. [Engineer firmware functions: swerve chassis, 120 W power limit and dual-arm control](https://bbs.robomaster.com/wiki/36259839/1694648), FYT (Central South University), 2026
3. [RM2026 engineer firmware architecture on STM32 and FreeRTOS (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638380), SuperPower (Tongji University), 2026
4. [Engineer Robot Embedded Control, South China Agricultural University Taurus (RM2026)](../translations/embedded/engineer-control/scau-taurus-engineer-control-2026/scau-taurus-engineer-control-2026.pdf), Taurus, 2026
5. [RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf), ENTERPRIZE, 2026
6. [RM2026 engineer arm control: dual-loop PID, feedforward and tuning](https://bbs.robomaster.com/wiki/36312070/1638379), SuperPower (Tongji University), 2026
7. [Team Knowledge Handover Analysis, Beijing Institute of Technology DreamChaser (RM2026)](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf), DreamChaser, 2026
8. [WDR 2027 heavy robot design (combined engineer and hero)](https://bbs.robomaster.com/wiki/86858058/2009420), WDR (Hefei University of Technology, Xuancheng), 2027
9. [GDUT DynamicX RM2022 Engineer Robot Technical Report](https://bbs.robomaster.com/article/9121), 2022
10. [Active Rocker-Arm Suspension Engineer Robot Technical Report, NJUST Alliance (2025)](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf), Alliance, 2025
11. [STM32 matrix and robotics library used on a 2023 engineer arm](https://github.com/SJTU-RoboMaster-Team/Matrix_and_Robotics_on_STM32), Jiaoloong (Shanghai Jiao Tong University), 2023
12. [BIT DreamChaser Humanoid 7-Axis Dual-Arm Control Technical Report (RM2026)](../translations/embedded/engineer-control/bit-dual-arm-control-2026/bit-dual-arm-control-2026.pdf), DreamChaser, 2026
13. [Control code for a humanoid dual arm with 7 axes per side](https://github.com/NomadJoeviolet/Double7RArm), DreamChaser, 2026
14. [Illini RoboMaster 2026 engineer arm control (ROS 2, MoveIt2, AprilTag teleop)](https://github.com/illini-robomaster/Engineer2026_Control), Illini RoboMaster (University of Illinois Urbana-Champaign), 2026
15. [Engineer Robot Technical Report, Harbin Institute of Technology Shenzhen (RM2023)](https://bbs.robomaster.com/article/9442), 2023
16. [Model-based gravity feedforward for an engineer robot arm](https://bbs.robomaster.com/wiki/8628672/573085), I Hiter (Harbin Institute of Technology), 2025
17. [Engineer-Components: C++ arm control library for engineer robots](https://github.com/GgbNnD/Engineer-Components), 2026
18. [Yandy-Arm: automatic ore handling for a 2026 engineer robot arm](https://github.com/RoboMaster-DLMU-CONE/yandy-arm), CONE (Dalian Maritime University), 2026
19. [RMUC 2026 Competition Rules Manual V2.1.0 (16 Jul 2026, latest)](https://bbs.robomaster.com/article/809871), 2025
20. [Model-based control of a 6-axis engineer arm (Xidian 2025)](https://bbs.robomaster.com/wiki/9044052/581788), IRobot (Xidian University), 2025
21. [Dongguan University of Technology ACE: 2025 Engineer Robot Technical Report](https://bbs.robomaster.com/article/761042), 2025
22. [Engineer robot design choices for 2026 energy units (Triple i)](https://bbs.robomaster.com/wiki/24969388/874074), Triple i (Civil Aviation University of China and Tiangong University), 2026
23. [SUSTech ARTINX RM2023 Engineer Robot Full Technical Report](https://bbs.robomaster.com/article/9342), 2023
24. [Linux control framework for a 7-axis engineer arm, with no main MCU](https://bbs.robomaster.com/article/1892262), WEILAI (Qingdao University), 2026
25. [RM2026 engineer robot arm: 7-DOF kinematics and gravity compensation code](https://github.com/hurry-debugger/TaurusArm), Taurus (South China Agricultural University), 2026
26. [RCIA RM2026 engineer: 7-DoF arm versus gantry](https://bbs.robomaster.com/wiki/21484196/1184734), RCIA (Shenzhen Polytechnic University), 2026
27. [RM2024 engineer robot firmware with arm teach mode and auto-refresh UI](https://github.com/Smoaflie/2024_Alliance_Engineer), Alliance (Nanjing University of Science and Technology), 2024
28. [RobotPilots handover review: people, technology and process](https://bbs.robomaster.com/article/1970326), RobotPilots (Shenzhen University), 2026

</details>

<sub>Written from 369 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
