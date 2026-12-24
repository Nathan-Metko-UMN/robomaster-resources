<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Autonomy and simulation: notes on documents

[Home](../../README.md) › [English notes on Chinese documents](README.md)

## AI Challenge (RMUA / ICRA) code

- [2018 RoboMaster Summer Camp, Group 3: technical report on autonomous 2v2 ground robots](autonomy/2018-robomaster-summer-camp-group-3-technical-report-on-autonomous-2v2.md): Group 3's 2018 summer camp report on autonomous 2v2 robots: ammo box claw, AMCL navigation, armor detection, YOLOv3 and lessons from failures.
- [2018 RoboMaster University Summer Camp, Group 1 (champion group): technical report](autonomy/2018-robomaster-university-summer-camp-group-1-champion-group-technica.md): Champion group's 2018 summer camp report on two autonomous robots: ammo box gripper, motion profiles, barrel heat control, box detection and behavior trees.
- [2022 IEEE CoG RoboMaster Sim2Real Challenge Rules V1.4 (CASIA)](autonomy/2022-ieee-cog-robomaster-sim2real-challenge-rules-v1-4-casia.md): Rules of a 2022 sim-to-real AI contest on RoboMaster EP robots: tasks, tracks, sensor noise, scoring and schedule.
- [DJI RoboMaster AI Robot 2019 (standard version) user manual v1.0](autonomy/dji-robomaster-ai-robot-2019-standard-version-user-manual-v1-0.md): Official DJI manual for the 2019 AI Challenge robot: modules, motors, wiring links, battery, remote control modes and full specs.
- [DJI RoboMaster AI Robot 2020 Standard Edition: User Manual V2.0 (December 2020)](autonomy/dji-robomaster-ai-robot-2020-standard-edition-user-manual-v2-0-decembe.md): DJI's official manual for the RoboMaster AI Robot 2020 Standard Edition: specifications, motors, wiring topology, battery, remote control and parts list.
- [DJI RoboMaster ICRA 2019 AI Challenge: AI Robot User Manual V1.0](autonomy/dji-robomaster-icra-2019-ai-challenge-ai-robot-user-manual-v1-0.md): Official manual for DJI's 2019 AI Challenge robot, with specs, motor choices, gimbal wiring, battery care and remote control modes.
- [Group 2 embedded report: drone and ground robot handoff, 2017 summer camp](autonomy/group-2-embedded-report-drone-and-ground-robot-handoff-2017-summer-cam.md): Short 2017 summer camp report on STM32 and ROS software for a drone that lands on a ground robot to hand over toys.
- [I Hiter (Harbin Institute of Technology) ICRA 2018 AI Challenge technical report](autonomy/i-hiter-harbin-institute-of-technology-icra-2018-ai-challenge-technica.md): 2018 AI Challenge report from Harbin Institute of Technology covering armor detection, target prediction, LiDAR localization, gimbal control, path planning and decision making.
- [RoboMaster 2018 Summer Camp Group 2 technical report: autonomous ammo-box robot](autonomy/robomaster-2018-summer-camp-group-2-technical-report-autonomous-ammo-b.md): 2018 summer camp report on an autonomous infantry that finds, grabs and unloads ammo boxes, with candid notes on gripper, vision and navigation failures.
- [Xi'an Jiaotong University Duxing team: RMUA 2021 AI Challenge technical proposal](autonomy/xi-an-jiaotong-university-duxing-team-rmua-2021-ai-challenge-technical.md): Xi'an Jiaotong University's RMUA 2021 proposal covering detection, localization, path planning, decision making, gimbal control and sensor choices.

## Decision making

- [Report: LLM-assisted task planning for a simulated RoboMaster robot with checked skills (2026)](autonomy/report-llm-assisted-task-planning-for-a-simulated-robomaster-robot-wit.md): Short report on an LLM planner that drives a simulated RoboMaster robot through validated skills, A* navigation and capped failure recovery.
- [Target attack priority with a fuzzy wavelet neural network (Seafood-SIMIT, fwnn-matlab)](autonomy/target-attack-priority-with-a-fuzzy-wavelet-neural-network-seafood-sim.md): Short paper on scoring enemy targets by attack priority with a fuzzy wavelet neural network in Matlab, using five inputs; simulation only.
- [Technical Report, Group 9 (Champion Group), RM2019 High School Winter Camp](autonomy/technical-report-group-9-champion-group-rm2019-high-school-winter-camp.md): Champion group's short report from the RM2019 high school winter camp on an automatic block-collecting robot: route planning, A*, sensor fusion and a QR decoding robot.

## Drone autonomy

- [Design of a Micro Quadrotor Under 20 cm (Tsinghua University paper, CGNCC 2012)](autonomy/design-of-a-micro-quadrotor-under-20-cm-tsinghua-university-paper-cgnc.md): Short 2012 Tsinghua paper on a 30 g micro quadrotor: parts, thrust data, Kalman attitude filter, and a rubber-band mount that cut vibration noise.
- [Group 8 algorithm report: autonomous ball-carrying drone, RoboMaster 2015 summer camp](autonomy/group-8-algorithm-report-autonomous-ball-carrying-drone-robomaster-201.md): 2015 summer camp report on an autonomous M100 drone that localizes by white grid lines and Guidance optical flow, with OpenCV code.
- [Quadcopter obstacle avoidance with one camera and fused optical flow (Shenyang, 2014)](autonomy/quadcopter-obstacle-avoidance-with-one-camera-and-fused-optical-flow-s.md): 2014 paper on single-camera obstacle avoidance for a quadcopter, comparing measured optical flow with flow predicted from camera motion.
- [RoboMaster 2016 summer camp, Group 10 report: M100 drone and ground robot pick-and-place](autonomy/robomaster-2016-summer-camp-group-10-report-m100-drone-and-ground-robo.md): 2016 summer camp report on an M100 drone and ground robot that cooperate to deliver dolls, covering positioning, tag detection, visual servoing and electronics.
- [RoboMaster Summer Camp 2015, Group 1: Vision and Flight Control Report for a Ball-Carrying Drone](autonomy/robomaster-summer-camp-2015-group-1-vision-and-flight-control-report-f.md): Short outline of the thread structure, mission sequence and arm logic of an autonomous ball-carrying drone from the 2015 RoboMaster summer camp.

## Reinforcement learning

- [EP Robot Navigation and Confrontation with Deep RL: COG Sim2Real Student Report (June 2022)](autonomy/ep-robot-navigation-and-confrontation-with-deep-rl-cog-sim2real-studen.md): Student report on training a simulated EP robot to find five targets and duel a defender with DQN and DPG, with fixes for getting stuck and 20-run scores.
- [Quadcopter altitude control with PPO reinforcement learning, Taitung University student project](autonomy/quadcopter-altitude-control-with-ppo-reinforcement-learning-taitung-un.md): Student report comparing PPO reinforcement learning, PID and fuzzy logic for quadcopter altitude control in Simulink, with PPO settings and test results.

## Localization and mapping

- [Cartographer source code walkthrough (2D SLAM, Chinese notes)](autonomy/cartographer-source-code-walkthrough-2d-slam-chinese-notes.md): Chinese line-by-line reading of Google Cartographer's 2D SLAM code, from the ROS node down to the pose graph.
- [Livox prism-scanning lidar and open-source algorithms V2.0, RM2021 official livestream 8](autonomy/livox-prism-scanning-lidar-and-open-source-algorithms-v2-0-rm2021-offi.md): Livox slides from an RM2021 livestream on prism-scanning lidar, its open-source mapping and detection code, and how to choose a matching method.
- [Localization and Navigation Handbook: odometry, SLAM, LIO, Nav2 (C-ONE team)](autonomy/localization-and-navigation-handbook-odometry-slam-lio-nav2-c-one-team.md): Full Chinese textbook on robot localization, SLAM, LiDAR-inertial odometry and Nav2, with calibration, tuning and RoboMaster field advice.
- [Point-LIWO: LiDAR-IMU-wheel odometry thesis, USTC RoboWalker sentry, 2025](autonomy/point-liwo-lidar-imu-wheel-odometry-thesis-ustc-robowalker-sentry-2025.md): Thesis on fusing LiDAR, IMU and wheel speed for sentry localization, with slip handling, chassis observer math and tests on an RM2025 field.

## Path planning and motion control

- [Final presentation slides, Group 2, RoboMaster 2019 high school winter camp](autonomy/final-presentation-slides-group-2-robomaster-2019-high-school-winter-c.md): Short 2019 high school camp slides; the useful part is a gravity-style path-finding method for collecting blocks on a grid.
- [Group 7 technical report, RoboMaster 2019 High School Winter Camp: maze robots](autonomy/group-7-technical-report-robomaster-2019-high-school-winter-camp-maze.md): Short 2019 high school camp report on line following, HSV box detection and maze path planning with timed revolving doors.
- [Sentry path planner design notes (ALPlanner), NJUST Alliance, 2024 season](autonomy/sentry-path-planner-design-notes-alplanner-njust-alliance-2024-season.md): Design notes for NJUST Alliance's 2024 sentry planner: Hybrid A*, ESDF maps, B-spline trajectory optimization and time reallocation, with formulas and MATLAB code.
- [Sentry path planning with safe corridors and 4th-order B-spline optimization (RM2025)](autonomy/sentry-path-planning-with-safe-corridors-and-4th-order-b-spline-optimi.md): How a 2025 sentry planner combines A*, safe corridors and 4th-order B-spline optimization, with C# excerpts and tuning advice.
- [Winter Camp 2019 (High School) Group 9 Defense Slides: Autonomous Block-Collecting Robot](autonomy/winter-camp-2019-high-school-group-9-defense-slides-autonomous-block-c.md): Champion group slides from the 2019 high school winter camp, covering time-aware A*, pickup-order planning, arm kinematics and line-count localization.

## Sentry navigation stacks

- [Nanhaisha (HNU) Sentry Navigation Debugging Guide v1.0.5](autonomy/nanhaisha-hnu-sentry-navigation-debugging-guide-v1-0-5.md): Sentry navigation tuning notes covering ROS 1 2D navigation, a Mid-360 and Point-LIO Nav2 stack, annotated parameters and a math appendix.
- [Sentry Navigation Technical Plan, SCURM (Sichuan University), 2024 season](autonomy/sentry-navigation-technical-plan-scurm-sichuan-university-2024-season.md): 2024 sentry navigation report covering Fast-LIO-SAM mapping, prior-map localization, ramp handling, Theta* with MPPI, and behavior-tree decisions, with test results.
- [USTC RoboWalker 2025 sentry technical report: navigation, chassis control and auto-aim](autonomy/ustc-robowalker-2025-sentry-technical-report-navigation-chassis-contro.md): USTC RoboWalker's 2025 sentry report: LiDAR-wheel odometry, mapping, MINCO planning, MPC tracking, chassis force control and auto-aim lessons.

## Simulators

- [2022 IEEE CoG RoboMaster Sim2Real Challenge: Rules Manual V2.0](autonomy/2022-ieee-cog-robomaster-sim2real-challenge-rules-manual-v2-0.md): Rules of a 2022 contest that moved AI navigation and combat from a Unity simulator to a real RoboMaster EP, with useful notes on sim-to-real gaps.
- [RMUA 2023-2024 Elite Competition drone simulator: sample usage guide (RoboMaster organizers)](autonomy/rmua-2023-2024-elite-competition-drone-simulator-sample-usage-guide-ro.md): Organizer guide to installing and controlling the RMUA 2023-2024 Elite Competition drone simulator through ROS Noetic, with topics, axes and calibration board sizes.
