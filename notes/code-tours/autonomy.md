<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Autonomy and simulation: code tours

[Home](../../README.md) › [Code tours](README.md)

## AI Challenge (RMUA / ICRA) code

- [I Hiter lidar localization and path planning, ICRA 2020 AI Challenge (Harbin IT)](mengxiangbo-icra2020-rm-ihiter-planning.md): ROS Kinetic waypoint planner (D* Lite), path follower and Gazebo demo for the ICRA 2020 AI Challenge, with a separate 2D lidar localization program.
- [ICRA 2024 Sim2Real baseline: RoboMaster EP block-sorting client, AIR-DISCOVER](air-discover-icra2024-sim2real-rm.md): ROS Noetic baseline for a RoboMaster EP that reads three digits, navigates with Cartographer and TEB, and grasps and places marked blocks in simulation or on the real robot.
- [ICRA2019: DJI RoboRTS stack with Python demos, Kinetic Robotics, 2019](yikanggu-icra2019.md): ROS Kinetic workspace for the 2019 ICRA AI Challenge: DJI RoboRTS navigation, armor plate detection and behavior tree, with a YDLIDAR driver and short team Python demos.
- [IntelligentUAVChampionshipBase: RMUA 2026 drone racing starter kit, by RoboMaster](robomaster-intelligentuavchampionshipbase.md): Official ROS Noetic starter code for the RMUA 2026 simulated drone race, with IMU/GPS fusion, a PD motor controller, stereo visual odometry and Docker packaging.
- [RMUA 2022 AI Challenge perception and decision ROS code, Critical HIT (HIT Shenzhen)](critical-hit-hitsz-rmua2022.md): ROS code for RMUA 2022 autonomous robots: armor plate auto-aim, four-camera robot detection, behavior-tree decisions, and arena sentry-post tracking with TensorRT.

## Decision making

- [DecisionNode: sentry behavior tree and serial link, HKU Astar, season 2026](hkuastar-decisionnode.md): ROS 1 sentry decision package from HKU Astar: an XML behavior tree picks goals and robot flags, and a serial node links to the embedded controller.
- [pb2025_sentry_behavior: sentry behavior tree on ROS 2, PolarBear (SMBU), 2025](smbu-polarbear-robotics-team-pb2025-sentry-behavior.md): ROS 2 Humble behavior tree server and node plugins that make a 2025 sentry's decisions from referee, vision and costmap data and send navigation, gimbal and chassis commands.
- [sentry_decision_RM27: ROS 2 sentry decision module, PnX (HKUST Guangzhou), season 2027](pnx-hkustgz-sentry-decision-rm27.md): ROS 2 Jazzy decision module for a 2027 sentry: picks tasks from referee data, sends Nav2 goals and ammo or respawn requests, and includes a referee simulator and web panel.
- [SentryWeave: sentry decision layer for ROS 2 and Nav2, Wei Lai, season 2027](yelle233-sentryweave.md): ROS 2 Jazzy sentry decision layer that fuses referee and radar data, picks goals, posture and spin rate, and sends goals to Nav2 through a safety gate.

## Drone autonomy

- [AutoUAV: self-localizing drone with ROS and ArduPilot, RoboMaster (DJI), RMUA 2023](robomaster-autouav.md): ROS 1 code for a DJI Avata based drone that localizes with a D430 camera and ORB-SLAM3, then flies hover, position and velocity tests through ArduPilot.
- [Fly me2the Moon (BIT): RMUA 2025-2026 AirSim drone racing stack, ROS Noetic](bit-fly-me2the-moon-intelligentuavchampionship2025-flm.md): ROS Noetic drone racing stack for DJI's AirSim simulator, with GPS, IMU and lidar fusion, SUPER and IPC planning, YOLOv8 detection and an acados MPC that outputs rotor PWM.
- [RM27_DRONE: ROS 2 and Gazebo simulator for an autonomous ramming drone (2027)](abing-coder-rm27-drone.md): ROS 2 Humble and Gazebo simulation of one autonomous drone that finds, rams and returns from enemy armor plates on the RMUC 2027 field.
- [rmua_rl: training and ROS deployment for fast drone flight, RMUA 2026](hitszcjh-rmua-rl.md): Code tour of an RMUA 2026 drone project: CUDA simulator, differentiable and PPO training, and a ROS 1 workspace that flies an AirSim drone with MPC and a learned policy.

## Reinforcement learning

- [RMUC-Perceptive-Locomotion: RL driving policy for a wheel-legged robot, RMUC 2027](liuskywalkerjskd-rmuc-perceptive-locomotion.md): Python code to train, test and drive a simulated wheel-legged robot over RMUC 2027 terrain using MID-360 and ToF data. Includes ONNX export and test scripts for Isaac Sim and MotrixSim.
- [RoboMaster AI Challenge with RL: 2D simulator and self-play PPO, I Hiter, 2022](luo-li-ba-suo-robomaster-university-ai-challenge-with-rl.md): 2D AI Challenge match simulator with self-play PPO training (LSTM, 1D convolution), a store of past opponents and a C++ path planner for scripted enemies.
- [SE3 wheel-legged RL training in MJLab (PPO), 3SE Competitive Robotics Team, season 2027](3se-competitive-robotics-team-se3-rl.md): PPO training code in MJLab for a 6-DOF wheel-legged robot with serial legs, with flat, rough, jump and crawl tasks, ONNX export and MuJoCo checks.
- [Wheel-Legged-Gym: RL training for wheel-legged robots (SUSTech CLEAR Lab, 2024)](clearlab-sustech-wheel-legged-gym.md): Isaac Gym and PPO training code for wheel-legged balancing robots, with end-to-end and leg-length/leg-angle (VMC) tasks, playback and actor export; no real-robot code.

## Localization and mapping

- [sentry_localization: ROS 2 map, AMCL, SLAM and EKF localization, Thornbots sentry 2026](thornbots-sentry-localization.md): ROS 2 package that locates a sentry on the field from wheel odometry and a 2D lidar, using rf2o, an EKF and AMCL or slam_toolbox, with map saving and a CAD-to-map tool.
- [small_gicp_relocalization: ROS 2 map-to-odom correction from lidar, Polar Bear (SMBU)](smbu-polarbear-robotics-team-small-gicp-relocalization.md): ROS 2 Humble C++ node that matches live registered lidar clouds to a prior PCD map with small_gicp and publishes the map-to-odom transform.

## Path planning and motion control

- [tdt-nav-kit: A*, kinodynamic A* and minimum-snap planning in C++, T-DT 2026 sentry](t-dt-algorithm-2026-tdt-nav-kit.md): C++ library that plans sentry paths on a 2D grid map with A* or kinodynamic A* and smooths them with minimum snap, with an OpenCV demo and no ROS.

## Sentry navigation stacks

- [HWSentryNav26: ROS 2 navigation for a wheel-legged sentry (Hello World, ZJU, 2026)](polyacetone-hwsentrynav26.md): ROS 2 Jazzy navigation stack for a wheel-legged sentry: Mid-360 odometry, map localization, obstacle prediction, step-aware planning and MPC chassis control.
- [navi_minco_bit: ROS 2 sentry navigation and decision stack, BIT Zhuimeng, 2026](walker152-navi-minco-bit.md): BIT's 2026 ROS 2 sentry stack: two-lidar Point-LIO odometry, ROGMap mapping, MINCO planning, 100 Hz MPC tracking, behavior trees and the STM32 serial link.
- [NEXTE_Sentry_Nav: 2D sentry navigation with Livox Mid-360 on ROS Noetic, season 2024](66lau-nexte-sentry-nav.md): ROS Noetic 2D navigation for a sentry with a Livox Mid-360: FAST-LIO mapping, relocalization, grid map conversion, move_base planning and serial velocity output.
- [NYU Shanghai sentry LiDAR navigation: SLAM, Nav2 and serial chassis link, 2026](alanzhu2006-nyu-robotics-sentry-lidar.md): ROS 2 Humble sentry navigation from NYU Shanghai: Livox or Unitree LiDAR SLAM, Nav2 settings, a dual-LiDAR merge node and a serial link to an STM32 chassis.
- [nyush_rm_sentry: ROS 2 sentry navigation, decision, auto-aim; NYU Shanghai, 2026](nyush-robotics-club-nyush-rm-sentry.md): NYU Shanghai's 2026 sentry stack in ROS 2 Humble: Mid-360 localization, Nav2, behavior tree strategy, auto-aim and a Gazebo RMUL 2026 field.
- [pb2025_sentry_ws: ROS 2 sentry bringup workspace, PolarBear (Shenzhen MSU-BIT), 2025](smbu-polarbear-robotics-team-pb2025-sentry-ws.md): ROS 2 Humble workspace that fetches PolarBear's 2025 sentry modules and starts serial, vision, navigation, behavior tree and rosbag recording from one launch file.
- [RCS 2026 sentry: Nav2 navigation, auto-aim and behavior tree (Xiamen University)](rcs-sentry-rcs-sentry-vision2026.md): ROS 2 Humble sentry code from RCS (Xiamen University), 2026: YOLO auto-aim, PB2025/Nav2 navigation, scripted missions and a behavior tree with a simulator.
- [rm2023_auto_sentry_ws: Taurus 2023 sentry navigation with 2D LiDAR ICP localization](scau-rm-nav-rm2023-auto-sentry-ws.md): ROS Noetic sentry navigation from Taurus (2023): 2D LiDAR ICP localization with an EKF, a path follower that works while the chassis spins, and a Gazebo RMUC field.
- [SCURM_Nav_Tutorial: ROS 2 sentry navigation, Hot Pot (Sichuan University), 2024](polarisxq-scurm-nav-tutorial.md): ROS 2 sentry navigation workspace with FAST-LIO mapping, ICP relocalization, terrain analysis, Nav2, behavior tree decisions and a Gazebo simulation of the 2024 RMUC and RMUL fields.
- [SCURM_SentryNavigation: ROS 2 sentry navigation, SCURM (Sichuan University), 2025](polarisxq-scurm-sentrynavigation.md): ROS 2 sentry navigation with a modified FAST-LIO2, ICP start-up relocalization, terrain analysis, Nav2 MPPI control and a behavior-tree decision package.
- [Sentry Nav 26: ROS 2 sentry navigation stack, Aurora (Jiangsu University), season 2026](aurora-ujs-sentry-nav-26.md): ROS 2 Jazzy sentry navigation: live distance-field mapping, JPS and kinodynamic A* planning, quintic trajectory optimization, 50 Hz MPC tracking and an RMUC 2025 simulation.
- [sentry-mid360-navigation: MID360 mapping and low-speed Nav2 navigation for a sentry](zaht2-sentry-mid360-navigation.md): ROS 2 Humble workspace for a sentry with a MID360 LiDAR: Point-LIO odometry, small_gicp relocalization, Nav2 planning and a serial bridge to an A-board chassis.
- [sentry26: ROS 2 Nav2 navigation for a swerve sentry, RPS team, season 2026](xiix666-sentry26.md): ROS 2 Humble navigation stack for a swerve sentry with two MID-360 lidars: Point-LIO, small_gicp relocalization, Theta* planning, and PID or MPC path tracking.
- [sentry_navgation_RM27: sentry navigation on Nav2 and Point-LIO, PnX, season 2027](pnx-hkustgz-sentry-navgation-rm27.md): PnX's 2027 sentry navigation workspace for ROS 2 Humble: Livox Mid360, Point-LIO, small_gicp relocalization, terrain maps and Nav2, with a Gazebo Classic simulation of the RMUC 2026 field.
- [sentry_navigation: ROS 1 lidar navigation for the IRobot (Xidian) sentry, 2024 season](irobot-algorithm-sentry-navigation.md): ROS Noetic navigation for IRobot's 2024 sentry: Faster-LIO on a Livox MID360, GICP map matching, FAR Planner, CMU local planner and a USB link to the embedded controller.
- [SentryNav2026_XDU: sentry navigation and decision stack, IRobot (Xidian), 2026](xdu-irobot-sentrynav2026-xdu.md): ROS 2 Humble sentry stack from Xidian University (2026): LiDAR localization, Nav2 with slope and target tracking plugins, behavior tree, CAN and referee system links, and Gazebo simulation.

## Simulators

- [Arena-1: RMUC match simulator for Python strategy agents, seasons 2027 and 2026](rm-arena-arena-1.md): PC simulator for RMUC 2027 and 2026 matches where Python strategies control the robots, with a Rust physics engine, browser viewer, replays and practice tools.
- [COD_loopback_sim: Nav2 loopback simulator for ROS 2 Humble (COD, 2026 season)](qza36-cod-loopback-sim.md): Lightweight ROS 2 Humble simulator that tests Nav2 planners and controllers without Gazebo by turning velocity commands into odometry and a map-based laser scan.
- [Daedalus: Bevy simulator for testing auto-aim, Actor&Thinker, season 2026](blackjack200-bevy-robomaster-simulator.md): Rust and Bevy simulator that sends camera images and poses to auto-aim code over ROS2 or shared memory, adds lidar points over ROS2, and takes gimbal commands back.
- [hk_sim: Daedalus closed-loop auto-aim simulator for FYT2024 and sp_vision_25 (2026)](adam-algorithm-simulator.md): ROS 2 simulator that feeds rendered camera images to the FYT2024 or sp_vision_25 auto-aim stack, fires simulated 17 mm projectiles and reports the hit rate.
- [northstar-sim: hardware-in-the-loop test rig for auto-aim, Northstar (UMN), season 2027](northstar-advanced-robotics-northstar-sim.md): Python test rig that simulates the camera, control board and enemy robots for Northstar's auto-aim code and measures its errors against ground truth.
- [rm-map-tools: split and export RoboMaster arena CAD (team not known, season 2027)](hxyulin-rm-map-tools.md): Rust and Python tools that split the official RoboMaster arena STEP file into parts and export them as GLB, SDF, URDF, MJCF or USD for simulators.
- [rm_aim_benchmark_sim: closed-loop auto-aim simulator, Origin (ECUST), season 2026](ecust-origin-vision-rm-aim-benchmark-sim.md): Rust simulator that tests an external auto-aim program against a spinning, moving 4-plate target and exports hit rate, DPS and kill time to CSV.
- [RMLAB Studio: MuJoCo test bench for C robot controllers, with the RMUC 2027 map](aurorathorne-rmlab.md): Windows MuJoCo test bench that runs and hot reloads C controllers for a wheel-legged robot and a tunnel-crossing sentry, with the RMUC 2027 map.
- [rmuc-mujoco: RMUC 2026 and 2027 field builder and robot test runs for MuJoCo](ling37luo-rmuc-mujoco.md): Python tool that builds the RMUC 2026 or 2027 field from DJI's STEP file and runs your robot model and controller on it in MuJoCo.
- [rmuc2027_mjarena: RMUC 2027 field in MuJoCo with browser viewer (team not known)](cosmosmount-rmuc2027-mjarena.md): Python library with the RMUC 2027 field for MuJoCo: attach your own robot MJCF, step physics, view and send input in a browser, and read camera images.
- [RoboMaster Aim Lab (rm_aim_sim): closed-loop auto-aim simulator in Godot](dengzhihang520-rm-aim-sim.md): Godot simulator for Linux that sends camera frames and gimbal state to your own C++ or Python auto-aim through shared memory, then scores the shots.
- [SimulatorX: multiplayer RMUC 2023 match simulator in Unity, South China Tiger (SCUT)](scutrobotlab-simulatorx.md): Unity multiplayer game that simulates RoboMaster 2023 matches, with server-run rules, robot driving, auto-aim and replay, by South China Tiger.
- [TR-Simulation-ARCTIC-2026: ROS 2 ManiSkill simulator, Triton Robotics (UCSD), 2026](triton-robotics-tr-simulation-arctic-2026.md): ROS 2 Humble simulator on ManiSkill with one infantry (camera and lidar), three target robots and the 2026 ARC 3v3 field, for testing auto-aim and navigation.
- [WheelLeg_LQR: MuJoCo simulator for wheel-legged chassis firmware, team not known](1772631792-wheelleg-lqr.md): Python and MuJoCo desktop simulator that runs wheel-legged chassis C control code, with the STM32F407 reference firmware, LQR gain design and C code export.
