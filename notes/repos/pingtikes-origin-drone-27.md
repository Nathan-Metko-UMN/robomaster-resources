# origin_drone_27: ROS 2 and PX4 drone autonomy workspace, RoboMaster 2027 (team not stated)

<!-- source: https://github.com/PingTIKES/origin_drone_27 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: RoboMaster 2027 drone workspace on ROS 2 and PX4 1.14.3 with OpenVINS localization, local obstacle avoidance and four-drone simulation; target detection is unfinished. -->

ROS 2 workspace for the RoboMaster 2027 drone: stereo-inertial localization, depth obstacle mapping, local planning, PX4 Offboard control and four-drone coordination. One launch file serves Gazebo and the real aircraft. Target detection is unfinished and real multi-drone alignment is not yet validated.

[Repository](https://github.com/PingTIKES/origin_drone_27) · Python · 2027 · license: not stated · last change 2026-09-26

## What you need

- Ubuntu 22.04 with ROS 2 Humble (stated for the simulation host)
- PX4 1.14.3, pinned commit `08310a5e8ac6...` for the simulator build
- `px4_msgs` branch `release/1.14`
- OpenVINS, pinned commit, sourced from `~/catkin_ws_ov`
- Gazebo and MicroXRCEAgent
- Real drone: MicoAir743v2-AIO-35A flight controller with Bluejay ESC firmware
- Real drone: D430i stereo camera with IMU, plus a separate RGB camera
- Real drone: onboard computer with a serial link to the flight controller (model not stated)
- Kalibr in a separate environment for camera and IMU calibration

## Build and run

1. Clone to a path with only English characters, `~/origin_drone_27`, then run `./setup_env.sh sim`. Use `./setup_env.sh onboard` on the drone; it does not build the PX4 simulator or change flight controller firmware.
2. Simulation, terminal A: `PX4_DIR=~/PX4-Autopilot-1.14.3 ./scripts/start_algorithm_sim.sh 1`. This starts Gazebo, simulated PX4 and MicroXRCEAgent.
3. Terminal B: source ROS 2 Humble, `~/catkin_ws_ov/install/setup.bash`, `~/origin_drone_27/install/setup.bash` and `/tmp/origin_drone_27_gz_env.sh`, after terminal A has written the last file.
4. Terminal B: `PYTHONNOUSERSITE=1 ros2 launch uav_bringup algorithm.launch.py sim:=true uav_id:=1 depth_source:=software rviz:=true`
5. Check that `/uav1/vio_health` stays `VALID`, PX4 is fusing vision, and `/uav1/obstacles`, `/uav1/local_map` and `/tf` keep updating. Run each `ros2 topic hz` check separately.
6. Take off: `ros2 service call /uav1/start_mission std_srvs/srv/Trigger '{}'`. Set goals with 2D Goal in RViz. Land: `ros2 topic pub --once /uav1/command std_msgs/msg/String "{data: land}"`
7. Real drone: run `python3 tools/probe_camera.py`, calibrate with Kalibr, fill a copy of `deploy/calibration/body.example.yaml` with measured values, then create the calibration folder with `tools/import_kalibr.py`.
8. Real drone: start the camera driver first, then run `./deploy/start_onboard.sh 1` with `CALIBRATION_DIR`, `TARGET_SYSTEM`, `SERIAL_DEV`, `SERIAL_BAUD`, the camera and IMU topics and `DEPTH_SOURCE` set. Do bench checks with propellers off.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PingTIKES/origin_drone_27/blob/main/README.md) | Main guide in Chinese: packages, topics, simulation, calibration, real-drone startup and fault checks |
| [`ALGORITHM_PIPELINE.md`](https://github.com/PingTIKES/origin_drone_27/blob/main/ALGORITHM_PIPELINE.md) | Algorithm chain and its limits |
| [`SWARM_SIMULATION.md`](https://github.com/PingTIKES/origin_drone_27/blob/main/SWARM_SIMULATION.md) | Four-drone simulation: startup, clock bridge and mission commands |
| `deploy/px4_1_14_3_vision.md` | PX4 settings for vision fusion, link-loss actions, speed limits and heading without an onboard compass |
| `src/uav_bringup/` | Launch package with the shared `algorithm.launch.py` |
| `src/uav_localization/` | OpenVINS setup and the bridge that sends visual odometry to PX4 |
| `src/uav_perception/` | Software stereo depth, obstacle point cloud, camera relay and the placeholder `yolo_detector.py` |
| `src/uav_mapping/` | Rolling local map, reference field map and map-to-odom calibration |
| `src/uav_planning/config/params.yaml` | Planner speed, step, braking, turning and timeout settings |
| `src/uav_control/` | Offboard control: arming, takeoff, waypoints, landing and hold states |
| `src/uav_swarm/` | Four-drone task assignment, status and collision avoidance |
| [`tools/`](https://github.com/PingTIKES/origin_drone_27/tree/main/tools) | Camera probe, Kalibr import, field map generator, localization fault replay and offline tests |

## Good to know

- No license is stated, so ask the author about reuse terms before copying code. The team is not named either.
- `yolo_detector.py` is only a placeholder interface. The README also lists real RGB recognition, multi-drone coordinate alignment, total weight and onboard real-time performance as still needing validation.
- The planner uses a 0.1 m grid with obstacles inflated by 0.35 m. It flies straight if the line is clear, otherwise uses A*, with VFH only if planning times out. Each waypoint is at most 0.4 m away.
- There is one forward camera, and unobserved cells are published as 0, the same as clear cells. Walls outside the view can be missed. The README says to confirm this strategy in simulation before real flight.
- Simulated flight is slow: `MPC_XY_VEL_MAX` and `MPC_XY_CRUISE` are both 0.5 m/s. The drone stops to turn when the path is more than 30 degrees off its heading.
- After a localization jump the drone holds position. If tracking stays healthy for 1 s, call `start_mission` again and set a new goal. If the loss outlasts the hold timeout (5 s by default), it enters `FAULT`. The real drone has no backup localization.
- Raising the OpenVINS `track_frequency` limit from 30 to 40 Hz raised accepted frames in a 3226-frame recording from 1871 (17.57 Hz) to all (30.30 Hz), by calculation. The author does not claim this removes every jump.
- The simulated field is a RMUC 2025 model with walls about 3 m high and 6 added high-contrast columns for visual tracking. Its reference map is for RViz only; the planner does not use it. The real drone has no global position reference on the field.
- For another airframe, measure the camera IMU-to-body transform, calibrate each drone, and configure a body mask. The existing mask fits only the simulated x500. All four drones share the parameter files, so do not hard-code `uav_id` there.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
