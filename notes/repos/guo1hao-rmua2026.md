# RMUA2026: ROS Noetic workspace for the 2026 RoboMaster AI Challenge drone simulator

<!-- source: https://github.com/guo1hao/RMUA2026 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS Noetic workspace for the RMUA 2026 drone simulator with sensor republishing, a PWM hover controller and an official-style estimator and PD chain for comparison. -->

Local ROS 1 workspace by GitHub user guo1hao for the simulated drone of the 2026 RoboMaster AI Challenge. It republishes simulator sensor data, flies a basic PWM hover controller and path mission, and runs an official-style estimator and PD controller for comparison. It is a base, not a full competition solution.

[Repository](https://github.com/guo1hao/RMUA2026) · C++ · 2026 · license: not stated · last change 2026-04-18

## What you need

- ROS Noetic with catkin
- RMUA 2026 simulator, version 12.0.0.5 (`simulator_12.0.0.5`), obtained separately

## Build and run

1. Build: run `source /opt/ros/noetic/setup.bash`, then `catkin_make` in the workspace root. The README uses the author's path `/home/hao/workspace-RosNoetic/rmua2026`; use your own.
2. Point the scripts at your simulator: `export RMUA_SIM_ROOT=/path/to/simulator_12.0.0.5`.
3. Start the simulator and sensor stack: `./scripts/start_stack.sh 123`. For background rendering use `./scripts/start_stack_offscreen.sh 123`.
4. Start the stack with the PWM hover controller: `./scripts/start_pwm_stack.sh 123 1.0`, or `./scripts/start_pwm_stack_offscreen.sh 123 1.0`. The controller begins in standby.
5. Once the simulator is stable and sensors are publishing, run `./scripts/enable_pwm_controller.sh`. Stop control with `./scripts/disable_pwm_controller.sh`.
6. To move the drone, publish a `geometry_msgs/PoseStamped` to `/rmua/control/basic/pose_setpoint` (world NED frame, position and yaw).
7. To fly the path mission with the official-style estimator and PD controller: `./scripts/start_official_path_mission.sh 123 69`, or `./scripts/start_official_path_mission_offscreen.sh 123 69`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/guo1hao/RMUA2026/blob/main/README.md) | Build and launch commands, topic lists and controller interface (Chinese) |
| [`src/`](https://github.com/guo1hao/RMUA2026/tree/main/src) | ROS source folder; the README names four packages: `airsim_ros`, `rmua_msgs`, `rmua_sensor_hub`, `rmua_flight_control` |
| [`scripts/`](https://github.com/guo1hao/RMUA2026/tree/main/scripts) | Shell scripts to start the stacks, with or without a display, and to enable or disable the PWM controller |
| [`doc/`](https://github.com/guo1hao/RMUA2026/tree/main/doc) | Documentation folder; contents not described in the README |
| [`drone_path.csv`](https://github.com/guo1hao/RMUA2026/blob/main/drone_path.csv) | By its name, drone path data; the README does not explain its format or use |

## Good to know

- The sensor hub republishes everything under `/rmua/sensors/drone_1/`: four camera views, IMU, LiDAR, GPS, ground-truth pose, wind, rotor PWM, initial pose and end goal. The `status` topic shows which sensors have delivered data and when.
- The basic PWM controller reads `pose_gt`, the ground-truth pose, plus IMU and initial pose. It therefore does not show flight on estimated position; the official-style chain does use an estimated pose.
- With no external setpoint, the controller records the drone's stable pose when enabled and hovers `hover_altitude_m` meters above it. Motor commands go to `/airsim_node/drone_1/rotor_pwm_cmd`.
- `official_eskf_node` is ported from the official `imu_gps_odometry`. It takes GPS, IMU and initial pose, and publishes `/rmua/control/official/eskf_odom` and `eskf_pose`.
- `official_pwm_controller_node` keeps the official PD law and motor mixing but drops the example's hard-coded target and demo limits. It uses the same setpoint topic as the basic controller, so both can be compared on one path mission.
- `airsim_ros` holds only the minimal message definitions needed to match the simulator, currently just `RotorPWM`.
- The README does not explain the script arguments `123`, `1.0` and `69`. Read the scripts before changing them.
- The README gives no simulator download link, dependency list, controller gains, flight results or comparison data. It describes no obstacle avoidance or path planner.
- No license is stated, so reuse terms are unclear. The repository was created 2026-04-16 and last changed 2026-04-18. The author's team is not named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
