# Simulators and field models

[Home](../README.md) › [Comparison pages](README.md)

These tools run your code or robot model against a simulated target or field. Several warn that contact, handling or camera noise is not matched to a real robot, so treat good results as a first check. RMUC is the large field (28 x 15 m) and RMUL is the smaller league field (12 x 8 m); only Northstar's rig says it renders the ARC field. A first-time team should start with Origin's benchmark for auto-aim and PolarBear's Gazebo simulator for sentry navigation, then add a MuJoCo field once it has a robot model.

## Open first

1. **[Closed-loop auto-aim simulator and benchmark tool (Rust, Bevy)](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim)**: Works with any auto-aim program, runs on Ubuntu and Windows, and saves hit rates you can compare after each code change.
2. **[rmu_gazebo_simulator: ROS 2 Gazebo sim of the 2024 and 2025 RMUL and RMUC fields](https://github.com/SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator)**: Has a Docker image, four ready fields and a matching open sentry navigation stack to run in it.
3. **[RMUC 2026 and 2027 field builder for the MuJoCo simulator](https://github.com/ling37luo/rmuc-mujoco)**: Tests chassis and leg control on the 2026 or 2027 RMUC field. Start it once you have a robot model; it includes a controller template.

Jump to: [Auto-aim test benches](#auto-aim-test-benches) (10) · [Sentry navigation](#sentry-navigation) (7) · [MuJoCo physics simulators](#mujoco-physics-simulators) (5) · [Wheel-legged robot training and control](#wheel-legged-robot-training-and-control) (6) · [Drone, radar and engineer robots](#drone-radar-and-engineer-robots) (3) · [Match strategy and driver practice](#match-strategy-and-driver-practice) (3) · [Field and target models](#field-and-target-models) (8)

## Auto-aim test benches

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [Closed-loop auto-aim simulator and benchmark tool (Rust, Bevy)](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim) | Sweeps distance, spin and speed against a four-plate target and saves results to CSV. Your code must make the fire decision. | 80 conditions, 100 rounds each; 3 to 10 m; spin to 18.85 rad/s; target speed to 3 m/s | ROS code, docs | Origin (East China University of Science and Technology) · 2026 | MIT |
| [Daedalus: simulator for testing auto-aim and other vision code](https://github.com/Blackjack200/bevy_robomaster_simulator) | Models runes, outpost, armor and tech core. Its team wrote match-used anti-drone radar code in it. No build guide; lens distortion is not modeled yet. |  | ROS code | Actor&Thinker (Hebei University of Science and Technology) · 2026 | AGPL-3.0 |
| [Daedalus variant with public SDK, LiDAR navigation and auto-aim learning branches (3SE)](https://github.com/biqibao112212-bot/daedalus-simulator) | 3SE's version of Daedalus with a public SDK and separate navigation, auto-aim learning and contest branches. Pick a branch; main is only a baseline. | Main branch: 1440x1080 images; up to 200 Hz capture; 250 Hz physics; at most 20 Hz firing | ROS code, docs | 3SE · 2026 | AGPL-3.0 |
| [Auto-aim test simulator: Windows renderer, Linux aiming over ROS 2](https://github.com/MalzaharGeng/RM_rune_simulator) | Daedalus variant with a prebuilt Windows release. The simulator runs on Windows and your aiming code runs on Linux over ROS 2 Jazzy. Logs hits and sends ground truth. | Default target 4 m away at 7.5 rad/s; 5 spin modes | app | Combat (Nanjing University of Science and Technology, Jiangyin Campus) | AGPL-3.0 |
| [Closed-loop auto-aim test bench in Godot 4.7 with ground truth](https://github.com/striken-delta/RM_Aim_Test) | Replaces robot, control board and referee system over the same serial protocol, so vision code runs unchanged. Adds gimbal limits, ground truth and labeled image recording. | 1280x768 images at up to 50 Hz; 1 kHz control; gimbal limits 8 and 4 rad/s |  | 2027 | MIT |
| [RoboMaster Aim Lab: closed-loop auto-aim simulator in Godot](https://github.com/dengzhihang520/rm_aim_sim) | No ROS needed: C++ or Python code connects through shared memory on Linux. Targets are 2026 armor and outpost, and 2025 and 2027 runes. Omits air drag, spread and camera noise. |  |  |  | MIT |
| [Closed-loop auto-aim simulator for two open-source stacks (FYT2024, sp_vision_25)](https://github.com/Adam-algorithm/simulator) | Connects Daedalus to two open auto-aim stacks, FYT2024 and sp_vision_25. Run one at a time. Does not model CAN delay or camera noise. | At least 16 GB RAM; 30 GB free disk; hit rate over last 100 shots | ROS code, docs | 2026 | not stated |
| [Triton Robotics 2026 ROS 2 simulator for auto-aim and navigation (ManiSkill)](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026) `EN` | UC San Diego's English simulator with camera, lidar and keyboard driving, on CPU or GPU. The team built its vision and navigation code with it. | Up to 4 robots | ROS code, slides | Triton Robotics (UC San Diego) · 2026 | MIT |
| [northstar-sim: hardware-in-the-loop test rig for auto-aim](https://github.com/Northstar-Advanced-Robotics/northstar-sim) `EN` | Minnesota's test rig renders the ARC field and compares auto-aim with ground truth. Can run auto-aim on a real Jetson to measure its true delay. Bring your own vision code; theirs is private. | About 50 KB per frame; about 20 ms per frame with Docker Desktop; real camera rate 166 fps |  | Northstar (University of Minnesota Twin Cities) · 2027 | not stated |
| [PlugYourRM: auto-aim tracker training simulator](https://github.com/violett11/PlugYourRM-training-stage3) | Training exercise: new members write the pose solver, tracker and ballistics themselves. The solution folder is empty on purpose, with no reference answer. |  |  | 2027 | MIT |

## Sentry navigation

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [rmu_gazebo_simulator: ROS 2 Gazebo sim of the 2024 and 2025 RMUL and RMUC fields](https://github.com/SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator) | Base for several other simulators here. Drives, aims, shoots and hosts browser matches on ROS 2 Humble. Fine for navigation; the team got no steady armor detection in it. | 4 fields: RMUL and RMUC, 2024 and 2025 | ROS code, Docker image | PolarBear (Shenzhen MSU-BIT University) · 2025 | Apache-2.0 |
| [WUST sentry navigation simulator with 2027 RMUC and RMUL fields](https://github.com/WUST-RM/wust_nav_sim) | Has RMUC and RMUL fields for 2024, 2025 and 2027, a simulated Livox Mid-360 lidar, and a sentry you can test with its head folded or unfolded. | Lidar 200,000 points/s at 10 Hz; IMU 200 Hz | ROS code | Chongshi (Wuhan University of Science and Technology) · 2027 | BSD-3-Clause |
| [RMUL 2027 field and sentry navigation simulation in Docker (Gazebo, Nav2)](https://github.com/bombomdragon/rmul2027_simulation) | Docker setup that puts the RMUL 2027 field into PolarBear's simulator with its navigation stack. Static field, no hit detection. | 12 x 8 m field at 1:1; 1 sentry at start | ROS code | 2027 | Apache-2.0 |
| [Gazebo simulator with RMUC 2026 and RMUL 2026 fields](https://github.com/jiedong01/26rmu_gazebo_simulator) | Copy of PolarBear's simulator with RMUL 2026 and RMUC 2026 worlds added. Keeps the older fields and browser matches. |  | ROS code | 2026 | Apache-2.0 |
| [Sentry navigation workspace with RMUL 2026 and 2027 Gazebo fields](https://github.com/ZhuoruiYUN/Sentry-Navigation) `EN` | English workspace with mapping, localization, Nav2 (the ROS 2 navigation package) and RMUL 2026 and 2027 fields. Hardware guide stops at lidar tests and mapping. |  | ROS code, docs | 2027 | not stated |
| [Nav2 loopback simulator ported to ROS 2 Humble](https://github.com/qza36/COD_loopback_sim) `EN` | Checks Nav2 planners and decision trees without a physics engine. COD uses it before Gazebo. Included setup targets Apple Silicon Macs only. |  | ROS code, video | COD (University of Science and Technology Liaoning) · 2026 | Apache-2.0 (bundled Nav2 packages); none stated for the repo as a whole |
| [McMaster autonomy challenge 2026: path planning simulator and scorer](https://github.com/macrobomaster/autonomy_challenge_2026) `EN` | McMaster's path planning task in plain Python: write one agent that maps, plans and drives to a goal. Scores each run. A simple first exercise without ROS. | 12 x 8 m field; 12 scenarios; Python 3.12+ with no libraries |  | McMaster RoboMaster (McMaster University) · 2026 | not stated |

## MuJoCo physics simulators

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [RMUC 2026 and 2027 field builder for the MuJoCo simulator](https://github.com/ling37luo/rmuc-mujoco) `EN` | Builds RMUC 2026 or 2027 from official CAD, with slope, stair and tunnel tests. Overhangs are wrong; whole-field contact is not validated. | Field file 1.25 GB (2026) or 653 MB (2027); at least 5 GiB free disk; 2 ms field time step | STEP, docs, controller template | 2027 | MIT |
| [RMUC 2027 arena for MuJoCo with browser viewer](https://github.com/CosmosMount/rmuc2027_mjarena) `EN` | RMUC 2027 field as a Python library with a browser viewer and first-person camera. Bring your own robot model and controller. May run slower than real time. | Python 3.10+; MuJoCo 3.15+ | docs | 2027 | MIT |
| [RMLAB Studio: MuJoCo sim that runs the robot's own C controller](https://github.com/AuroraThorne/RMLAB) | Windows bench that reloads your C controller while running. Has a wheel-legged robot, a sentry, the RMUC 2027 map, a live signal plot and CSV logs. | 60 fps signal plot |  | 2027 | MIT |
| [MuJoCo sentry simulator that runs the full robot firmware](https://github.com/Wanqiq7/Mujoco_Sentry) | Runs a sentry's complete XRobot firmware app in step with the physics on Linux. Has an RMUC 2026 map and simulated lidar. Wheel contact is not calibrated. | 1 kHz | ROS code |  | MIT |
| [RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL) | NYU Shanghai's browser-based match simulator imports your annotated CAD and C/C++ chassis code. Handling is not calibrated against real robot logs. | 2 ms physics step; 1 to 16 rooms per server | docs | NYUSH Robotics Club (NYU Shanghai) · 2027 | not stated |

## Wheel-legged robot training and control

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [RMUC 2027 wheel-legged robot: RL policy for driving field routes (AME-2 method)](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion) `EN` | Learned policy that drives RMUC 2027 routes using lidar and a small distance sensor. Try it in a browser. No real-robot results shown. | 96 randomized trials over 6 routes; separate test with 75% of perception cells dropped | model weights, video, app | 2027 | CC BY-NC-SA 4.0 |
| [RM2026 wheel-legged infantry reinforcement learning: training and deployment code](https://bbs.robomaster.com/article/1942489) | South China Tiger's Isaac Lab training plus ROS 2 deployment code. Worked on real robots, including jumps on the national-contest robot. | Two GPUs for 9 months each, plus 500 card-hours on an RTX 4090 | ROS code, docs | South China Tiger (South China University of Technology) · 2026 | Post: CC BY-NC-SA 4.0. Deployment repo: MIT |
| [RM2026 reinforcement learning control for a wheel-legged infantry](https://bbs.robomaster.com/article/1940342) | Fudan's path from training to MuJoCo check to real robot, with a timeline. Known bug: the closed-chain model cannot turn in MuJoCo. | 25 observations per frame; 6 target angles out; 2 to 3 kg model mass error accepted | URDF, MuJoCo model, docs | EGA (Fudan University) · 2026 | CC BY-NC-SA 4.0 |
| [3SE SerialLeg wheel-legged robot: RL training framework and design report](https://github.com/3SE-Competitive-Robotics-Team/se3_rl) | Training framework for a serial-leg robot, with a script that builds the RMUC 2027 field in MuJoCo. Needs Linux and an NVIDIA GPU. | 6 degrees of freedom; CUDA 12.4+ | docs | 3SE Competitive Robotics Team · 2027 | not stated |
| [RP_Balance: five-bar wheel-legged robot modeling, LQR and Webots simulation](https://github.com/WilliamGwok/RP_Balance) `EN` | Classical control instead of learning: MATLAB models, balance gains (LQR) fitted to leg length, and Webots simulation code. Adds real-robot tuning notes and a motor failure log. |  | MATLAB code, docs, video | RobotPilots (Shenzhen University) · 2024 | MIT |
| [Desktop simulator running wheel-legged chassis C firmware against MuJoCo physics](https://github.com/1772631792/WheelLeg_LQR) | Runs your C control code against MuJoCo from a desktop window. Supports five-bar and serial legs; recomputes balance gains without MATLAB. | 1 kHz; 32 cm ramp; 4 cm step | firmware |  | not stated |

## Drone, radar and engineer robots

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [RM2027 autonomous drone simulator with visual-inertial odometry and armor detection](https://github.com/abing-coder/RM27_DRONE) | Drone on the RMUC 2027 field: takeoff, armor detection, ramming, return and landing. Runs on Ubuntu 22.04 or WSL2 with ROS 2 Humble. One drone only. | 420 s match, with 60 s reserved for return | ROS code, model weights | 2027 | MIT; bundled EGO-Planner and OpenVINS are GPL-3.0, default sim weights AGPL-3.0 |
| [RMUC 2026 radar station simulator (ROS 2 Humble, Ignition Gazebo Fortress)](https://github.com/renquan87/radar-simulation) | Radar station test world on the RMUC 2026 field, with simulated lidar and camera sent to ROS 2 Humble. Still being tuned. | 12 robots; lidar 10 Hz; camera 30 Hz | ROS code | 2026 | not stated |
| [RMUC 2027 tech core and energy unit assembly in MuJoCo](https://github.com/Petrichor930/rm2027-tech-core-sim) | Engineer robot practice in MuJoCo: a six-axis arm assembles energy units in the RMUC 2027 tech core. Built from official STEP parts. | 6 assembly steps; levels L1 to L3; L4 runs as L3 |  | 2027 | not stated |

## Match strategy and driver practice

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [Arena-1: RMUC strategy battle simulator for Python agents](https://github.com/RM-Arena/Arena-1) | Python strategies fight RMUC matches in a physics simulation, with replays, batch games and a reinforcement learning environment. Beta; non-commercial learning use only. | 2027 is 5v5; 2026 is 6v6; v0.8.0-beta.2 | app, docs, video | 2027 | Source-available, non-commercial learning use only |
| [rm-simulator: RMUC and RMUL 2027 field simulator in Rust](https://github.com/trident-rm/rm-simulator) `EN` | Open-source first-person game in English for RMUC and RMUL 2027. Plays over a LAN and can publish lidar data to ROS 2. No autonomous sentry firing. | 128 Hz multiplayer clock; can step at 1000 Hz without display | app, ROS code | Trident RoboMaster (linked to HKU Astar and DragoPass) · 2027 | MIT OR Apache-2.0 |
| [RMUL 2026 3v3 match simulator (2D, single-player or LAN)](https://github.com/T-DT-Algorithm-2026/rm_simulator) | Simple 2D tactics tool for RMUL 2026 3v3, solo or LAN. Robot stats and rules are editable in one config file. | Default hit rate 90%; 200 starting victory points | app | T-DT (Northeastern University, China) · 2026 | MIT |

## Field and target models

| Design | What stands out | Numbers | Files | Team · season | License |
|---|---|---|---|---|---|
| [ARC 3v3 field CAD, 2023 to 2027](https://cad.onshape.com/documents/1f7e045a8f2904789d7ddbf9/w/9ac60576ff185e7b74b8250f/e/eda3c670dd33159dacc6ef5c) `EN` | ARC 3v3 fields for 2023 to 2027. Use for practice field builds, simulators and sentry maps. 2027 is in Onshape; 2025 and 2026 are STEP. |  | CAD, STEP | 2027 | not stated |
| [RoboMaster 2027 official field models in STEP: RMUC, RMUL 3v3 and RMUL 1v1](https://bbs.robomaster.com/article/1970956) | Official 2027 RMUC, RMUL 3v3 and RMUL 1v1 fields plus the energy unit. The rule manual takes priority where they differ. | RMUC 653 MB; RMUL 3v3 2 MB; RMUL 1v1 1 MB | STEP | 2027 | CC BY-NC-SA 4.0 |
| [Official RMUC and RMUL 2026 field models and energy unit (STEP)](https://bbs.robomaster.com/article/814728) | Official RMUC 2026 field for three rule manual versions, plus the RMUL 3v3 field and energy unit. Use when testing against 2026 rules. | RMUC for V1.0.0, V1.2.0 and V2.0.0 | STEP | 2026 | not stated |
| [rm-map-tools: split RoboMaster arena CAD and export it for simulators](https://github.com/hxyulin/rm-map-tools) `EN` | Splits the huge official field file into parts and exports them in formats for Gazebo, MuJoCo or Isaac Sim. Releases hold prepared files, so try those first. | 1.25 GB file into 429 parts in 8.4 s on an M3 Pro | GLB, SDF, MJCF, URDF, USD, docs | 2027 | MIT / Apache-2.0 |
| [RMUL 2027 3V3 field map for Gazebo Harmonic](https://bbs.robomaster.com/article/1971078) | RMUL 2027 3v3 field ready for Gazebo Harmonic, on Ubuntu 24.04 or WSL2. Map only: no robot or referee system. | 2.5 MB download | SDF, DAE meshes | Courage (Oxbridge College, Kunming University of Science and Technology) · 2027 | CC BY-NC-SA 4.0 |
| [RMUC 2027 field 3D model: official STEP file and Isaac Sim USD](https://github.com/keilking66/RMUC2027-map) | RMUC 2027 field already converted for Isaac Sim, with collision meshes. Static only: outpost and base armor do not move. | 644 parts; 6.06M triangles; field.usdc about 104 MB | STEP, USD, rule PDFs | 2027 | CC BY-NC-SA 4.0 |
| [RMUC 2027 field: Unity 3D model and 2D radar map pack](https://github.com/diaofenyuan/RMUC_2027map_unity) | RMUC 2027 as a Unity project, plus 2D radar maps that work without Unity. Not checked on a real field. | 7,071,310 triangles; 2800 x 1500 px map | Unity project, FBX, PLY, docs | Ambition (Shenyang Ligong University) · 2027 | CC BY-NC 4.0 |
| [Armor module USD, STEP and OBJ models for Isaac Sim (RM2026)](https://github.com/jiushipanta/armor_module) `EN` | Small and large 2026 armor plates for Isaac Sim, with red and blue lights, number decals, and outpost and base targets. Based on official STEP files. |  | STEP, OBJ, USD | 2026 | MIT |

**All links on these topics:** [Simulators](../autonomy/simulation.md) · [Reinforcement learning](../autonomy/learning.md) · [Practice field and props](../mechanical/field-props.md)

*Compiled and checked by AI from the teams' own pages, December 2026. Numbers are the teams' claims. "Not stated" means no license was found: ask the team before you reuse the files.*
