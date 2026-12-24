# Simulators

[Home](../README.md) › [Guides](README.md)

**In short:** Pick the simulator by the job: Gazebo for navigation, Daedalus for auto-aim, MuJoCo or Isaac Sim for legs. If you are new, install PolarBear's Gazebo simulator for the sentry (autonomous robot) first, because the team's open navigation stack is made to run in it. Use WUST's if you need the 2027 fields. Add another tool only when a job needs it. Run the same code in simulation and on the robot: DynamicX (GDUT) did, and its 2022 omni-wheel robot needed under one day of testing after assembly<sup>[1](https://bbs.robomaster.com/wiki/4571/9449)</sup>.

## Which simulator for which job

| Tool | Choose it for | Setup | Watch out for |
|---|---|---|---|
| Gazebo | Sentry navigation | [PolarBear's](https://github.com/SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator) (2024 and 2025 fields) or WUST's (Wuhan; also 2027 fields). Both: Ubuntu 22.04, ROS 2 Humble, Gazebo Fortress<sup>[2](https://github.com/WUST-RM/wust_nav_sim)</sup> | Weak for vision: glowing armor plates render poorly and two detectors lost track<sup>[3](https://bbs.robomaster.com/wiki/4577/714072)</sup> |
| Daedalus | Auto-aim code | Connects through ROS 2 or, for C++, shared memory<sup>[4](https://github.com/Blackjack200/bevy_robomaster_simulator)</sup> | Exposure, distortion and varied lighting are only planned<sup>[4](https://github.com/Blackjack200/bevy_robomaster_simulator)</sup> |
| MuJoCo | Wheel-legs, arms | rmuc-mujoco field: 1.25 GB download, 5 GiB free disk<sup>[5](https://github.com/ling37luo/rmuc-mujoco)</sup> | Do not load the 2027 field as one collision body; openings get filled in<sup>[6](https://github.com/keilking66/RMUC2027-map)</sup> |
| Isaac Sim | Training leg controllers | Load `field.usdc` (104 MB), not `field.usda` (726 MB)<sup>[6](https://github.com/keilking66/RMUC2027-map)</sup> | On a 6 GB GPU, use CPU physics and the performance preset<sup>[6](https://github.com/keilking66/RMUC2027-map)</sup> |
| Unity | 3D field scenes | 2027 field: Unity 2022.3.62f1, 382 MB through Git LFS (large-file download tool)<sup>[7](https://bbs.robomaster.com/article/1971528)</sup> | Its origin is not the rulebook's; match anchor points first<sup>[8](https://github.com/diaofenyuan/RMUC_2027map_unity)</sup> |
| Webots | First balance tests | Free, imports SolidWorks models<sup>[9](https://bbs.robomaster.com/article/55220)</sup> | Tuned control gains may fail on the real robot<sup>[9](https://bbs.robomaster.com/article/55220)</sup> |

PolarBear (Shenzhen MSU-BIT) compared Gazebo, Webots, MuJoCo and Isaac, then chose Gazebo for its 2025 sentry<sup>[3](https://bbs.robomaster.com/wiki/4577/714072)</sup>. DeusEXE (Zhejiang University of Technology) chose MuJoCo for 2027 wheel-legs because Simulink connects poorly to Python libraries<sup>[10](https://bbs.robomaster.com/wiki/84423720/1986415)</sup>.

## First steps, in order

1. Install the simulator with the exact versions above. In PolarBear's, `world` in `gz_world.yaml` selects the field. WUST's opens the 2027 RMUC field by default; `world:=` selects another<sup>[2](https://github.com/WUST-RM/wust_nav_sim)</sup>.
2. Before mapping, check that the robot, controllers, LiDAR (laser scanner), odometry (motion estimate) and coordinate frames all work<sup>[11](https://github.com/tianbot/tianracer)</sup>.
3. Test a new path planner in the Nav2 loopback simulator first. It has no physics, so any failure comes from the algorithm<sup>[12](https://github.com/qza36/COD_loopback_sim)</sup>.
4. Let your code see only camera feedback, joint feedback and motor commands. ENTERPRIZE (HKUST) then runs the same code in MuJoCo and on hardware<sup>[13](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup>.
5. Add your own robot last. Merge parts that never move relative to each other, and use boxes, cylinders and spheres for collisions<sup>[14](https://bbs.robomaster.com/article/810105) [15](https://github.com/robomaster-oss/rmoss_gz_resources)</sup>.
6. Before each test, fix the scene, controller version and pass limits. Record the first failure<sup>[16](https://github.com/MalzaharGeng/RM27_drone_sim)</sup>.

## What you must still test on the real robot

- **Hit rate:** the hk_sim aiming simulator omits real camera noise, communication delay, gear play and air disturbance<sup>[17](https://github.com/Adam-algorithm/simulator)</sup>. At YueLu (Hunan University), fixing the simulator's own hit detection moved the score from 64.74% to 90.97%<sup>[18](https://github.com/minsuhnu/hnurmvision_edu-private)</sup>.
- **Terrain crossing:** rmuc-mujoco's friction values are not measured, and its height map gets overhangs wrong<sup>[5](https://github.com/ling37luo/rmuc-mujoco)</sup>. The chassis in Courage's RMUL 2027 Gazebo map has gravity off<sup>[19](https://bbs.robomaster.com/article/1971078)</sup>.
- **Driving feel:** RM Sim 2027 (NYU Shanghai) is not calibrated with real robot logs<sup>[20](https://github.com/NYUSH-Robotics-Club/field_RL)</sup>.

Fields change by season, so check the current manual before trusting a model's dimensions.

## Numbers to aim for

- **Localization:** Foray (Zhaoqing University) requires a position lock within 10 s, with error under 0.30 m and 5 degrees<sup>[21](https://github.com/ZQU-Foray/diesel_localization)</sup>.
- **Leg physics:** if leg linkages separate in Isaac Sim, raise the simulation rate first. Going from 200 Hz to 500 Hz helped Huanan Tiger (SCUT) more than extra solver iterations<sup>[22](https://bbs.robomaster.com/article/1942489)</sup>.
- **Projectiles:** start with a 0.5 ms step, at which a 22 m/s ball moves 11 mm. Thin, fast targets need a smaller step<sup>[23](https://github.com/LC-RoboMaster/RM_auto_aim_sim)</sup>.

## If something breaks

- **Black screen in WSL2 (Linux inside Windows) or a virtual machine:** for WUST, set `LIBGL_ALWAYS_SOFTWARE=1`, `MESA_GL_VERSION_OVERRIDE=3.3` and `render_backend:=system`<sup>[2](https://github.com/WUST-RM/wust_nav_sim)</sup>.
- **Robot spins wildly or the clock jumps:** close other simulations, or give each its own `ROS_DOMAIN_ID`<sup>[2](https://github.com/WUST-RM/wust_nav_sim)</sup>.
- **Point-LIO (LiDAR odometry) fails in Gazebo:** add the missing time field with `ign_sim_pointcloud_tool`<sup>[24](https://github.com/jiedong01/26_rmuc_nav)</sup>.
- **Auto-aim never fires in Daedalus:** check the frame rate. WSL2 without a GPU gave only 1.0 to 4.5 Hz<sup>[25](https://github.com/Yakap168/rm-vision-autoaim)</sup>.
- **Unity model files are about 130 bytes:** install Git LFS and run `git lfs pull`<sup>[7](https://bbs.robomaster.com/article/1971528)</sup>.
- **MuJoCo legs settle in the wrong position after an impact:** reset the model<sup>[26](https://bbs.robomaster.com/article/1940342)</sup>.

## Read next

- **[WUST sentry simulator with RMUC and RMUL 2027 fields](https://github.com/WUST-RM/wust_nav_sim)**: Gazebo sentry simulator with 2024, 2025 and 2027 fields, launch options and fixes (Chinese README).
- **[Sentry navigation workspace with RMUL 2026 and 2027 Gazebo fields](https://github.com/ZhuoruiYUN/Sentry-Navigation)** `EN`: English workspace for a Mid-360 with mapping, localization and Nav2. No license is stated, so ask before reuse.
- **[Closed-loop auto-aim simulator for ROS 2 with FYT2024 and sp_vision_25](https://github.com/Adam-algorithm/simulator)**: Closed-loop auto-aim simulator for two open vision stacks, with hardware needs and a list of what it omits.
- **[RMUC 2026 and 2027 field builder for the MuJoCo simulator](https://github.com/ling37luo/rmuc-mujoco)** `EN`: English guide to building RMUC 2026 or 2027 fields in MuJoCo, with clearly stated limits.
- **[RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)** `EN`: English report on running the same engineer robot planning code in MuJoCo and on hardware.
- **[RMUC 2027 field 3D model: official STEP file and Isaac Sim USD](https://github.com/keilking66/RMUC2027-map)**: Ready-made RMUC 2027 field for Isaac Sim, with the official STEP file, load checks and known limits.
- **[rm-map-tools: split RoboMaster arena CAD and export it for simulators](https://github.com/hxyulin/rm-map-tools)** `EN`: English tool that splits official arena CAD and exports it for simulators.

<details><summary>Sources (26)</summary>

1. [GDUT DynamicX: Infantry Robot Technical Report with Bottom-Feed Design (RM2022)](https://bbs.robomaster.com/wiki/4571/9449), 2023
2. [WUST sentry simulator with RMUC and RMUL 2027 fields](https://github.com/WUST-RM/wust_nav_sim), ChongShi (Wuhan University of Science and Technology), 2027
3. [PolarBear 2025 sentry navigation stack with Gazebo simulation (ROS 2, Nav2)](https://bbs.robomaster.com/wiki/4577/714072), PolarBear (Shenzhen MSU-BIT University), 2025
4. [Daedalus: simulator for testing auto-aim and other vision code](https://github.com/Blackjack200/bevy_robomaster_simulator), Actor&Thinker (Hebei University of Science and Technology), 2026
5. [RMUC 2026 and 2027 field builder for the MuJoCo simulator](https://github.com/ling37luo/rmuc-mujoco), 2027
6. [RMUC 2027 field 3D model: official STEP file and Isaac Sim USD](https://github.com/keilking66/RMUC2027-map), 2027
7. [RMUC 2027 field: Unity scene and 2D radar station map](https://bbs.robomaster.com/article/1971528), Ambition (Shenyang Ligong University), 2027
8. [RMUC 2027 field: Unity 3D model and 2D radar map pack](https://github.com/diaofenyuan/RMUC_2027map_unity), 2027
9. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
10. [RM2027 infantry design: omni-wheel and serial wheel-legged robots](https://bbs.robomaster.com/wiki/84423720/1986415), DeusEXE (Zhejiang University of Technology), 2027
11. [Tianracer: ROS autonomous race car stack with Gazebo simulation](https://github.com/tianbot/tianracer), 2026
12. [Nav2 loopback simulator ported to ROS 2 Humble](https://github.com/qza36/COD_loopback_sim), COD (University of Science and Technology Liaoning), 2026
13. [RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf), ENTERPRIZE, 2026
14. [How to export a robot URDF from CAD with Onshape](https://bbs.robomaster.com/article/810105), AIM (University of Nottingham Ningbo China), 2026
15. [RMOSS Gazebo models: armor plates, referee modules, projectiles, robot](https://github.com/robomaster-oss/rmoss_gz_resources), RoboMaster OSS (RMOSS), 2026
16. [RM2027 drone navigation simulation with PX4, Gazebo and stereo VIO](https://github.com/MalzaharGeng/RM27_drone_sim), 2027
17. [Closed-loop auto-aim simulator for ROS 2 with FYT2024 and sp_vision_25](https://github.com/Adam-algorithm/simulator), 2026
18. [HNU YueLu two-track auto-aim training project (OpenCV and hybrid neural net)](https://github.com/minsuhnu/hnurmvision_edu-private), YueLu (Hunan University), 2026
19. [RMUL 2027 3V3 field map for Gazebo Harmonic](https://bbs.robomaster.com/article/1971078), Courage (Oxbridge College, Kunming University of Science and Technology), 2027
20. [RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL), NYUSH Robotics Club (NYU Shanghai), 2027
21. [Foray prior-map LiDAR localization for sentry and infantry](https://github.com/ZQU-Foray/diesel_localization), Foray (Zhaoqing University), 2027
22. [RM2026 wheel-legged infantry reinforcement learning: training and deployment code](https://bbs.robomaster.com/article/1942489), SouthChinaTiger (South China University of Technology), 2026
23. [MuJoCo and ROS2 auto-aim simulator with gimbal, camera and projectiles](https://github.com/LC-RoboMaster/RM_auto_aim_sim), 2026
24. [RMUC 2026 sentry navigation with elevation map and slope costs](https://github.com/jiedong01/26_rmuc_nav), 2026
25. [Auto-aim and power rune pipeline tested in the Daedalus simulator](https://github.com/Yakap168/rm-vision-autoaim), 2026
26. [RM2026 reinforcement learning control for a wheel-legged infantry](https://bbs.robomaster.com/article/1940342), EGA (Fudan University), 2026

</details>

<sub>Written from 448 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
