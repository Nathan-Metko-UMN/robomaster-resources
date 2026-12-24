# IntelligentUAVChampionshipSimulator: official RMUA 2026 autonomous drone racing simulator

<!-- source: https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator -->
<!-- section: autonomy/simulation -->
<!-- about: Official RMUA 2026 drone racing simulator for ROS Noetic, with stereo front and rear cameras, LiDAR, IMU, GPS, and velocity or motor PWM control. -->

RoboMaster's official simulator for the RMUA 2026 season autonomous drone race. It publishes simulated camera, LiDAR, IMU and GPS data over ROS and accepts body velocity or motor PWM commands. This repository holds launch scripts, settings and one message file; the simulator itself is a separate zip download.

[Repository](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator) · Dockerfile · 2026 · license: see repository · last change 2026-04-21

## What you need

- Ubuntu 20.04 (official test system)
- ROS Noetic (`ros-noetic-desktop-full`) and `python3-catkin-tools`
- NVIDIA GPU with driver installed; tested on an RTX 3090 Ti
- Intel 12th gen i7 (official test CPU)
- Second GPU recommended if you also run neural networks
- Docker and `nvidia-container-toolkit` for Docker mode
- Simulator build `simulator_12.0.0.5.zip`, linked in the README

## Build and run

1. Install the NVIDIA driver and ROS Noetic. For Docker mode, also install Docker and `nvidia-container-toolkit`; the README lists the apt commands.
2. Download `simulator_12.0.0.5.zip` with the `wget` link in the README, then run `unzip simulator_12.0.0.5.zip`.
3. Put all files of this repository in the same directory as the extracted build folder, beside it and not inside it.
4. Start with rendering: `./run_simulator.sh 123`. The number is the random seed; different seeds give different configurations.
5. Or start without a window: `./run_simulator_offscreen.sh 123`.
6. Or use Docker (headless only): `docker build -t simulator01 .` then `./run_docker_simulator.sh 123`.
7. Check the topics: `source /opt/ros/noetic/setup.bash` then `rostopic list`.
8. Send velocity to `/airsim_node/drone_1/vel_body_cmd` (x, y, z speed, angular rate, acceleration, emergency stop: 1 = stop) or motor PWM to `/airsim_node/drone_1/rotor_pwm_cmd`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/README.md) | Setup steps, ROS topic list, drone parameters and Q&A, in Chinese |
| [`run_simulator.sh`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/run_simulator.sh) | Local start with rendering; takes the random seed |
| [`run_simulator_offscreen.sh`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/run_simulator_offscreen.sh) | Local start in background mode; takes the random seed |
| [`Dockerfile`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/Dockerfile) | Image definition for headless Docker mode |
| [`run_docker_simulator.sh`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/run_docker_simulator.sh) | Starts the Docker version; takes the random seed |
| [`settings.json`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/settings.json) | Camera configuration; delete a camera entry to turn that camera off |
| [`VelCmdmsg/VelCmd.msg`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/blob/RMUA2026-01/VelCmdmsg/VelCmd.msg) | ROS message definition needed for velocity control |
| [`docs/`](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/tree/RMUA2026-01/docs) | 5 files, not described in the file list |

## Good to know

- Topics under `/airsim_node/drone_1/`: `{front,back}_{left,right}/Scene` (four cameras), `imu/imu`, `lidar`, `gps` (pose with error), `debug/pose_gt` (true pose), `debug/wind`, `debug/rotor_pwm`. Start and goal: `/airsim_node/initial_pose`, `/airsim_node/end_goal`.
- Drone model: mass 0.9 kg, motor to body center 0.18 m, Ixx 0.0046890742, Iyy 0.0069312, Izz 0.010421166, lift coefficient 0.000367717, counter-torque coefficient 4.888486266072161e-06, maximum 11079.03 rpm. Units of inertia and coefficients are not given.
- PWM motor order: 0 front right, 1 rear left, 2 front left, 3 rear right. The calibration board has 8 x 11 inner corners and 0.06 m squares.
- Velocity control is basic: it hovers in still air, but attitude fluctuates on large speed changes. Acceleration is capped at 8 m/s2 and applies to x and y. Emergency stop zeroes velocity at once but disturbs attitude. The README advises PWM control for steadier flight.
- The race includes factory inspection: report meter values through the `/airsim_node/meter_report` service. Index 0 is the factory before the central hub on a route, index 1 the factory after it.
- For debugging, set `IgnoreAllHitCollision` or `IgnoreOverTime` to true so collisions or timeouts do not end the run. Both are in `Build/LinuxNoEditor/RMUA/Content/Configs/GameConfig.json` under the simulator folder.
- If frame rate fluctuates, use a faster GPU or delete unused cameras from `settings.json`; Docker users must then rebuild the image. The simulator clock differs from the local clock, so use IMU topic timestamps as the global clock.
- If ROS data types are missing, the README points to the `airsim_ros` package in `basic_dev`, on the RMUA2026 branch of RoboMaster/IntelligentUAVChampionshipBase.
- The file list shows no simulator source code. A `LICENSE` file exists, but GitHub does not recognize it as a standard license, so read it before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
