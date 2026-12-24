# rm27-uav-swarm: four-drone swarm simulation workspace, ROS 2 and PX4, 2027 season

<!-- source: https://github.com/PingTIKES/rm27-uav-swarm -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS 2 Humble and PX4 simulation of four drones that search the RMUC 2025 field, regroup on a simulated target and return, with A* and VFH+ avoidance. -->

ROS 2 workspace by GitHub user PingTIKES that simulates four small drones searching a RoboMaster field, regrouping on a target, returning and landing. The simulation chain is documented in detail. Real-aircraft use is a checklist, and the YOLO detector is a stub.

[Repository](https://github.com/PingTIKES/rm27-uav-swarm) · Python · 2027 · license: not stated · last change 2026-09-15

## What you need

- x86 PC with Ubuntu 22.04, at least 8 GB RAM and 20 GB disk
- ROS 2 Humble with CycloneDDS
- PX4-Autopilot v1.15.4 SITL with Gazebo Garden (gz-garden)
- Micro-XRCE-DDS-Agent v2.4.3 (v2.4.2 no longer builds)
- px4_msgs, px4_ros_com, BehaviorTree.CPP (cloned by the setup script)
- Optional visual odometry test: OpenVINS and `ros-humble-ros-gzgarden`
- Real drones: LubanCat-3 (RK3576) onboard computer on each
- Real drones: Intel RealSense D435i camera, PX4 flight controller, ET08 remote control

## Build and run

1. Clone the repository, `cd rm27-uav-swarm`, then `chmod +x setup_env.sh scripts/*.sh` and `./setup_env.sh`. This one-time install takes about 30 to 60 minutes per the README.
2. Build: `source /opt/ros/humble/setup.bash`, then `colcon build --packages-up-to uav_bringup uav_swarm`. Run `source install/setup.bash` afterwards.
3. Terminal A: `./scripts/start_sim_4uav.sh`. The first run needs internet and numpy because it downloads the field mesh and regenerates the A* grid.
4. Check the bridge: `ros2 topic list | grep px4_` should show topic groups `/px4_1` to `/px4_4`.
5. Terminal B, full mission: `./scripts/run_swarm.sh`. The drones take off, search, circle the target for 15 s, return and land.
6. Or, instead of the mission, click goals in RViz: `source /tmp/rm27_gz_env.sh`, then `ros2 launch uav_bringup goal_nav.launch.py cam_uavs:="1 3"`. Do not run it together with `run_swarm.sh`.
7. Tune search area, altitude layers, collision distances and target position in `config/params.yaml` of `uav_bringup`, then rebuild and source again.
8. Stop with Ctrl+C in terminal A or `./scripts/stop_sim.sh`. After each simulation restart, source `/tmp/rm27_gz_env.sh` again and restart `run_openvins_sim.sh` if used, because the Gazebo partition changes.

## Where things are

| Path | What is there |
|---|---|
| [`setup_env.sh`](https://github.com/PingTIKES/rm27-uav-swarm/blob/main/setup_env.sh) | One-time install of ROS 2 dependencies, PX4 SITL, the DDS agent and third-party packages |
| [`scripts/`](https://github.com/PingTIKES/rm27-uav-swarm/tree/main/scripts) | Start and stop the simulation, run the swarm, run the OpenVINS test, fetch the field mesh |
| `src/uav_bringup` | Launch files, `config/params.yaml` and the RViz layout |
| `src/uav_control` | PX4 offboard bridge: one state machine per drone for arming, takeoff, waypoints and landing |
| `src/uav_swarm` | Swarm coordinator: search strips, regroup, return, landing |
| `src/uav_planning` | Field grid with A*, RViz goal planner, VFH+ local avoidance, collision monitor |
| `src/uav_perception` | Simulated target detector, YOLO stub, D435i depth image to obstacle points |
| `src/uav_localization` | OpenVINS configuration and a script that compares its track with PX4 position |
| `src/uav_mission` | Behavior tree XML for the real-aircraft mission layer |
| `src/uav_msgs` | Detection messages and the mission service definition |
| [`worlds/`](https://github.com/PingTIKES/rm27-uav-swarm/tree/main/worlds) | RMUC 2025 field world, a simpler field, and x500 and D435i models |
| [`deploy/`](https://github.com/PingTIKES/rm27-uav-swarm/tree/main/deploy) | CycloneDDS configuration, network setup guide in Chinese, and per-board start script |

## Good to know

- Target detection is simulated: true position plus Gaussian noise, published at 5 Hz within 8 m. `yolo_detector.py` only marks where RK3576 NPU inference with `yolov5s.rknn` should go.
- The README gives no real flight results and no measured localization or avoidance figures. Its real-aircraft checklist is entirely unchecked.
- The full mission plans with A* on a prior map of the RMUC 2025 field. RViz goal mode defaults to no prior map, which the README says matches competition rules, and relies on VFH+ depth avoidance.
- In RViz goal mode, only drones listed in `cam_uavs` avoid obstacles. The default is drone 1 only; the others fly straight at the goal.
- Drones search at 2.0, 2.5, 3.0 and 3.5 m to stay apart. The collision monitor warns below 1.5 m and, below 0.8 m, moves each of the two drones 1 m away from the other.
- Changing spawn points means editing three places: `SPAWN_POSES` in the start script (ENU), `spawn_offsets` in `params.yaml` (NED) and `SPAWN_OFFSETS_NED` in the launch file.
- PX4 topics must use BEST_EFFORT and VOLATILE QoS. TRANSIENT_LOCAL subscriptions silently receive nothing, leaving every drone stuck in INIT.
- By default all four drones carry cameras, adding 12 rendered streams by the README's count. On 8 GB or integrated-graphics PCs, try `HEADLESS=1`, or `ALL_STEREO=0 VIO_UAV=1` for one camera drone.
- No license is stated. The field mesh comes from SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator, so check that project's terms too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
