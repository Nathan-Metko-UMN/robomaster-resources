# rm_uav_simulator: RMUA 2023 autonomous drone racing simulator with Docker setup

<!-- source: https://github.com/EnderMandS/rm_uav_simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Setup guide, Dockerfile and launch scripts for the RMUA 2023 autonomous drone racing simulator, with ROS Noetic topics for cameras, IMU, ground truth and motor control. -->

Setup files and launch scripts for the simulator of the RMUA 2023 planning and control track, where an autonomous drone flies through ring obstacles. It exposes AirSim-style ROS topics for cameras, IMU, ground truth and motor commands. The simulator program is a separate zip download.

[Repository](https://github.com/EnderMandS/rm_uav_simulator) · Dockerfile · 2023 · license: see repository · last change 2023-11-09

## What you need

- Ubuntu 20.04 (official test system)
- ROS Noetic, `ros-noetic-desktop-full`
- `python3-catkin-tools`
- NVIDIA GPU with driver; official test used an RTX 3060 Ti
- 12th generation Intel i7 CPU (official test system)
- Docker and `nvidia-container-toolkit`, listed as the first setup step
- Simulator archive `uasim_2302_student_231101_r1_shipping.zip`
- `airsim_ros` package from RoboMaster/IntelligentUAVChampionshipBase, for the message types

## Build and run

1. Install the NVIDIA driver, Docker, `nvidia-container-toolkit` and ROS Noetic. The README lists the apt commands.
2. Native: in the repository folder, download `https://stg-robomasters-hz-q0o2.oss-cn-hangzhou.aliyuncs.com/uasim_2302_student_231101_r1_shipping.zip` with `wget`, then `unzip` it.
3. Native: run `mkdir ~/Documents/AirSim` and `cp settings.json ~/Documents/AirSim`.
4. Native: start with `./run_simulator.sh` for a rendered view or `./run_simulator_offscreen.sh` for background mode. Edit the `seed` parameter in the script to change the random seed.
5. Docker alternative: run `docker build -t simulator02 .`, then `./run_docker_simulator.sh 123`, where 123 is the random seed.
6. Check it: run `source /opt/ros/noetic/setup.bash`, then `rostopic list`.
7. Call the service `/airsim_node/drone_1/takeoff`, then publish to `/airsim_node/drone_1/angle_rate_throttle_frame` (angular rate and thrust) or `/airsim_node/drone_1/rotor_pwm_cmd` (motor PWM).
8. Land with the service `/airsim_node/drone_1/land`; reset with `/airsim_node/reset`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/README.md) | Chinese setup guide, ROS topic and service list, and Q&A |
| [`settings.json`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/settings.json) | AirSim settings, including the camera configuration |
| [`run_simulator.sh`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/run_simulator.sh) | Native start with rendering; contains the random seed |
| [`run_simulator_offscreen.sh`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/run_simulator_offscreen.sh) | Native start in background mode |
| [`Dockerfile`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/Dockerfile) | Builds the simulator image |
| [`run_docker_simulator.sh`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/run_docker_simulator.sh) | Starts the container; first argument is the random seed |
| [`start.bash`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/start.bash) | Start script; the README does not explain it |
| [`docs/`](https://github.com/EnderMandS/rm_uav_simulator/tree/main/docs) | Documentation folder; contents not listed |
| [`LICENSE`](https://github.com/EnderMandS/rm_uav_simulator/blob/main/LICENSE) | License text; GitHub does not recognize it as a standard license |

## Good to know

- The simulator program is not among the listed files. The native setup downloads it from an Alibaba Cloud link, which was not checked for this note.
- Docker supports background mode only, so use the native start if you need the rendered view.
- Sensor topics under `/airsim_node/drone_1/`: `front_center/Scene` (camera), `front_left/DepthPlanar` (depth), `imu/imu`. Ground truth: `pose_gt` (drone) and `circle_poses_gt` (rings).
- Motor order on `/airsim_node/drone_1/rotor_pwm`: 0 right front, 1 left rear, 2 left front, 3 right rear.
- The simulator clock differs from the local clock. The README advises using the IMU topic timestamps as the global clock.
- If the frame rate fluctuates, use a faster GPU or delete unused cameras. Native: edit `~/Documents/AirSim/settings.json`. Docker: edit the repository's `settings.json` and rebuild the image. A one-hour RTX 3090 test kept fluctuation below 0.5%.
- The README recommends two GPUs if you also run a neural network, to protect simulator performance.
- If `rqt_topic` reports missing data types, source the `airsim_ros` package from `basic_dev` in https://github.com/RoboMaster/IntelligentUAVChampionshipBase.
- The latest release note is 2023-11-03. The README paths use the folder name `IntelligentUAVChampionshipSimulator`, so this may be a copy of another repository. No flight control or planning code is described.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
