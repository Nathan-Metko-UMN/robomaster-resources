# Path planning and tracking

[Home](../README.md) › [Guides](README.md)

**In short:** Start with Nav2 (the ROS 2 navigation framework), A* path search, and a simple PID path follower on your sentry, the team's autonomous robot. RoboPioneers (China University of Petroleum) built a more advanced tracker too, but uses PID or proportional control in 2026 matches because error was already small<sup>[1](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)</sup>. Several 2026 teams go further: they smooth the path with MINCO (an optimizer for path shape and timing) and follow it with MPC (a controller that predicts ahead within limits)<sup>[2](https://github.com/LiuJinbo1027/HERO_2026_Sentry_NAV) [3](https://github.com/normaldreammaker/YH_Sentry_nav_2026)</sup>. Upgrade only when tunnels, sharp turns, or speed cause errors that tuning cannot remove.

## Start with PID, upgrade when it fails

| Tracker | Choose it when | Reported result | Watch out for |
|---|---|---|---|
| PID or pure pursuit (steers toward a point ahead) | First version, little computing power | Used in 2026 matches<sup>[1](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)</sup> | Overshoot in sharp turns, retuning for each speed<sup>[4](https://bbs.robomaster.com/wiki/8552994/648413)</sup> |
| MPPI (scores many sampled motions) | Nav2 robot in narrow spaces | FJUT, 2026: better avoidance there<sup>[5](https://github.com/loong55/sentry_nav)</sup> | Circling at the goal; switch to a simple controller there<sup>[6](https://bbs.robomaster.com/article/1882897)</sup> |
| MINCO plus MPC | Tunnels, sharp turns, speed | RoboWalker (USTC), 2025: MPC averaged under 1 ms<sup>[7](https://bbs.robomaster.com/article/803727)</sup> | Cannot repair a path that starts through a wall<sup>[8](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> |
| DWB or TEB (Nav2 options) | Fallback only | One team chose DWB in 2024 simulation<sup>[9](https://bbs.robomaster.com/article/9569)</sup> | DWB can oscillate; TEB is hard to tune<sup>[10](https://bbs.robomaster.com/wiki/4577/714072) [11](https://bbs.robomaster.com/wiki/23121970/872461)</sup> |

## Build and test in this order

1. **Fix the frames.** Plan in field coordinates, then rotate velocity to the chassis with fast gyro yaw. On a spinning robot, Aurora (Jiangsu University) found LiDAR yaw 50 to 70 ms old<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
2. **Widen obstacles on the map.** This setting is called inflation. One 2023 team improved paths that scraped obstacles by raising it and replacing TEB with A*<sup>[13](https://bbs.robomaster.com/article/9414)</sup>.
3. **Add the PID tracker.** Limit speed using the curvature ahead and a maximum sideways acceleration<sup>[1](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)</sup>.
4. **Replan only when needed.** HIT's 2023 sentry moved jerkily with timed replanning. It now replans for a new obstacle on the path or a large error<sup>[14](https://bbs.robomaster.com/article/9461)</sup>.
5. **Test it.** Drive a figure eight, slowly first. If error stays within your target, stop here.
6. **Add MINCO if needed.** Minimize jerk, the rate of change of acceleration. Minimizing acceleration gave HERO (HIT Weihai) sharp corners and collisions<sup>[15](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.
7. **Then add MPC.** Let it control acceleration, not velocity, so commands cannot jump past the chassis limit<sup>[8](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup>.

## Numbers to aim for

- **Tracking error:** AIM (University of Nottingham Ningbo China) targets under 10 cm RMS (a typical error) at up to 3 m/s<sup>[16](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
- **Map cell:** 0.05 m at T-DT (Northeastern University, China), 0.1 m at RoboWalker<sup>[17](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit) [7](https://bbs.robomaster.com/article/803727)</sup>.
- **A\* time:** T-DT averaged 5.4 ms, 14.8 ms worst, on the 2026 RMUC (university championship) map<sup>[17](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit)</sup>.
- **Rates:** Aurora checks for replanning at 10 Hz and controls at 50 Hz<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
- **Acceleration limit:** Aurora's sentry tipped over at 3.0 while spinning at 3 rad/s, so the limit is now 2.0<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
- **Clearance:** Aurora slows at 0.20 m and brakes at 0.15 m, after two violations in a row<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.

## Stop spinning for slopes and narrow passages

Field layouts change each season, so check the current manual.

- **Slopes:** Stop spinning and align first; a wrong angle can lift two omni wheels<sup>[18](https://github.com/PolarisXQ/SCURM_SentryNavigation)</sup>. Aurora aligns at 7 degrees of body tilt and releases at 4<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
- **Narrow passages:** Aurora stops spinning when both sides are within 0.30 m and resumes at 0.80 m<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
- **One-way steps:** Store a direction in the map cell. Allow travel only within 90 degrees of it<sup>[19](https://bbs.robomaster.com/article/716360)</sup>.
- **Tunnels:** RoboWalker and HERO plan with an ESDF, a map of distance to the nearest obstacle<sup>[7](https://bbs.robomaster.com/article/803727) [20](https://bbs.robomaster.com/wiki/36827278/1647281)</sup>. Treat tunnels as a late goal: HERO finished no tunnel-capable sentry in 2026<sup>[2](https://github.com/LiuJinbo1027/HERO_2026_Sentry_NAV)</sup>.

## Fix common faults

- **Path flips between routes:** Switch only when the new path is better by a set threshold<sup>[1](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)</sup>.
- **Steady offset from the path:** Synchronize the timestamps of odometry (position estimate) and velocity commands<sup>[10](https://bbs.robomaster.com/wiki/4577/714072)</sup>.
- **Repeated braking along the path:** Give the local goal a non-zero end speed; Aurora uses 1.5 m/s<sup>[12](https://github.com/Aurora-UJS/sentry_nav_26)</sup>.
- **Robot is stuck:** If speed stays low despite the command, back out and replan<sup>[21](../translations/autonomy/planning-control/hit-sentry-planning-2024/hit-sentry-planning-2024.pdf)</sup>.
- **Robot stalls at a new obstacle:** Add a box to the route in simulation. DWB stalled in this test at RCS (Xiamen University), while PolarBear's PID tracker finished the detour<sup>[22](https://bbs.robomaster.com/wiki/79252748/1990235) [10](https://bbs.robomaster.com/wiki/4577/714072)</sup>.

## Read next

- **[China University of Petroleum RoboPioneers Swerve Sentry Navigation Document (RM2026)](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)** `EN`: Read first. English translation of the simple design to start with: Theta* search, PID tracking, curvature speed limits, and stable path switching.
- **[Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)**: Beginner's guide that explains why optimizers fail, why MPC commands jump, and how to cross steps.
- **[Sentry Nav 26: ROS 2 Jazzy sentry navigation stack with MINCO and MPC](https://github.com/Aurora-UJS/sentry_nav_26)**: MINCO and MPC sentry code with a parameter table that gives the reason for each limit.
- **[T-DT 2026 sentry path planner in plain C++ (A* and minimum snap)](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit)**: Plain C++ planner to reuse, with settings and average and worst-case times on the RMUC 2026 map.
- **[Harbin Institute of Technology Sentry Navigation and Planning Technical Document, 2024 Season](../translations/autonomy/planning-control/hit-sentry-planning-2024/hit-sentry-planning-2024.pdf)** `EN`: English translation of HIT's 2024 planning document, including the anti-stuck mode.
- **[USTC RoboWalker Sentry Navigation Technical Report (RM2025)](https://bbs.robomaster.com/article/803727)**: Chinese report for teams that need tunnels: why ESDF replaced corridors, plus MPC design, delay handling, and solve time.

<details><summary>Sources (22)</summary>

1. [China University of Petroleum RoboPioneers Swerve Sentry Navigation Document (RM2026)](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf), RoboPioneers, 2026
2. [HERO 2026 sentry navigation and decision code (MINCO + MPC)](https://github.com/LiuJinbo1027/HERO_2026_Sentry_NAV), HERO (Harbin Institute of Technology, Weihai), 2026
3. [RM2026 sentry navigation: Point-LIO, A* with MINCO, and MPC (Yiheng)](https://github.com/normaldreammaker/YH_Sentry_nav_2026), Yiheng (Beijing Institute of Technology, Zhuhai), 2026
4. [Sentry behavior-tree pursuit and algorithm design (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/648413), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
5. [FJUT RM2026 sentry navigation with mapless exploration (Nav2)](https://github.com/loong55/sentry_nav), Fujian University of Technology (FJUT), 2026
6. [Complete sentry code for RMUL 2026: navigation, decisions, auto-aim and firmware](https://bbs.robomaster.com/article/1882897), COD (University of Science and Technology Liaoning), 2026
7. [USTC RoboWalker Sentry Navigation Technical Report (RM2025)](https://bbs.robomaster.com/article/803727), 2025
8. [Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md), Hello World (Zhejiang University), 2026
9. [SMBU and CUHK-Shenzhen Beiji (Arctic): RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9569), 2023
10. [PolarBear 2025 sentry navigation stack with Gazebo simulation (ROS 2, Nav2)](https://bbs.robomaster.com/wiki/4577/714072), PolarBear (Shenzhen MSU-BIT University), 2025
11. [Sentry design choices: chassis type and dual-yaw gimbal](https://bbs.robomaster.com/wiki/23121970/872461), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2026
12. [Sentry Nav 26: ROS 2 Jazzy sentry navigation stack with MINCO and MPC](https://github.com/Aurora-UJS/sentry_nav_26), Aurora (Jiangsu University), 2026
13. [RM2023 Technical Report, Taiyuan University of Science and Technology NewMaker](https://bbs.robomaster.com/article/9414), 2023
14. [Harbin Institute of Technology I Hiter RMUC 2023 Sentry Technical Report](https://bbs.robomaster.com/article/9461), 2023
15. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
16. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
17. [T-DT 2026 sentry path planner in plain C++ (A* and minimum snap)](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit), T-DT (Northeastern University, China), 2026
18. [Sichuan University SCURM: Sentry Navigation Technical Solution (2025)](https://github.com/PolarisXQ/SCURM_SentryNavigation), 2025
19. [NJUST Alliance: ALPlanner Sentry Pathfinding System Technical Details (2024)](https://bbs.robomaster.com/article/716360), 2025
20. [HIT Weihai 2026 sentry: LiDAR-inertial localization and algorithms](https://bbs.robomaster.com/wiki/36827278/1647281), HERO (Harbin Institute of Technology, Weihai), 2026
21. [Harbin Institute of Technology Sentry Navigation and Planning Technical Document, 2024 Season](../translations/autonomy/planning-control/hit-sentry-planning-2024/hit-sentry-planning-2024.pdf), 2025
22. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027

</details>

<sub>Written from 250 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
