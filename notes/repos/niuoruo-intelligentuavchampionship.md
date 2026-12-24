# IntelligentUAVChampionship: RMUA 2025 simulated drone race code (team not known)

<!-- source: https://github.com/niuoruo/IntelligentUAVChampionship -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS Noetic workspace for the RMUA 2025 simulated drone race, with EGO-Planner and FAST_LIO; the README covers only setup, simulator topics and drone parameters. -->

ROS Noetic workspace in C++ for an autonomous drone race flown in an AirSim-based simulator. It is indexed as holding EGO-Planner, FAST_LIO, IMU/GPS odometry and path sender packages. The README is a basic setup tutorial and does not describe the planner or localization code. Author's team is not stated.

[Repository](https://github.com/niuoruo/IntelligentUAVChampionship) · C++ · 2025 · license: see repository · last change 2025-03-10

## What you need

- Ubuntu with ROS Noetic (`ros-noetic-desktop-full`)
- `python3-catkin-tools`
- NVIDIA GPU driver, installed beforehand
- Docker (`docker-ce`) and `nvidia-container-toolkit`
- RoboMaster/IntelligentUAVChampionshipSimulator, a separate GitHub repository

## Build and run

1. Set up and start the simulator from https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator.
2. Install Docker and `nvidia-container-toolkit`, then run `sudo systemctl restart docker`.
3. Allow Docker without sudo: `sudo groupadd docker`, `sudo gpasswd -a $USER docker`, log out and back in, then `sudo service docker restart`.
4. Install ROS: `sudo apt install ros-noetic-desktop-full` and `sudo apt install python3-catkin-tools` (add the ROS apt source first, as listed in the README).
5. Enter `basic_dev` in your clone (the README path says `IntelligentUAVChampionshipBase`), edit the Dockerfile if needed, and build: `docker build -t basic_dev .`
6. Start the container: `./run_basic_dev.sh`. The README shows a picture of the expected output when simulator data arrives.
7. Export the image for submission: `docker image save [image:TAG] > test.tar`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/niuoruo/IntelligentUAVChampionship/blob/main/README.md) | Setup tutorial in Chinese: Docker, ROS, simulator topics and services, drone parameters |
| [`basic_dev/`](https://github.com/niuoruo/IntelligentUAVChampionship/tree/main/basic_dev) | Development example: Docker build folder and the `run_basic_dev.sh` start script |
| [`docs/`](https://github.com/niuoruo/IntelligentUAVChampionship/tree/main/docs) | Contents not described in the README |
| [`LICENSE`](https://github.com/niuoruo/IntelligentUAVChampionship/blob/main/LICENSE) | License text; GitHub does not match it to a standard license |

## Good to know

- The README does not mention the EGO-Planner and FAST_LIO packages, and gives no launch order, tuning values or race results. Expect to read the source to use them.
- Sensor topics under `/airsim_node/drone_1/`: `front_left/Scene`, `front_right/Scene`, `back_left/Scene`, `back_right/Scene`, `imu/imu`, `lidar`, `gps` (pose includes error). Start and goal: `/airsim_node/initial_pose`, `/airsim_node/end_goal`.
- Control the drone by body-frame velocity on `/airsim_node/drone_1/vel_cmd_body_frame` or by motor PWM on `/airsim_node/drone_1/rotor_pwm_cmd`. Motor order: 0 front right, 1 rear left, 2 front left, 3 rear right.
- Services: `/airsim_node/drone_1/takeoff`, `/airsim_node/drone_1/land`, `/airsim_node/reset`.
- The competition server exposes only the topics named in the rules manual. Others are for debugging, so check the manual before relying on a topic such as the ground-truth pose `/airsim_node/drone_1/debug/pose_gt`.
- Submitted images must start their program automatically, must not use a GUI such as X11, and must not set `ROS_IP` or `ROS_MASTER_URI`, or the server cannot connect to the container.
- Simulated drone: mass 0.9 kg, motor to body center 0.18 m, maximum motor speed 11079.03 rpm, inertia Ixx 0.0046890742, Iyy 0.0069312, Izz 0.010421166 (units not given).
- Motor lift coefficient 0.000367717, reaction torque coefficient 4.888486266072161e-06 (units not given). Calibration board: 8 rows x 11 columns of inner corners, 0.06 m squares.
- GitHub reports the license as NOASSERTION, so read `LICENSE` before reusing code. The last recorded change is 2025-03-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
