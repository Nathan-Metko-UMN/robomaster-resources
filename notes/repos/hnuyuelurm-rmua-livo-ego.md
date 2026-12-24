# RMUA-livo-ego: Docker setup for the RMUA 2026 drone simulator, YueLu (Hunan University)

<!-- source: https://github.com/HNUYueLuRM/RMUA-livo-ego -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Docker Compose setup and step-by-step guide from YueLu (Hunan University) for running the official RMUA 2026 drone simulator with ROS Noetic on Ubuntu 22.04. -->

Docker Compose setup and long beginner guide for running the official RMUA 2026 drone simulator (UE4, AirSim topics, ROS1 Noetic) on an Ubuntu 22.04 PC, windowed or offscreen. By YueLu, Hunan University. The README covers the simulator setup in full; it does not describe the team's own flight algorithm in the part read.

[Repository](https://github.com/HNUYueLuRM/RMUA-livo-ego) · C++ · YueLu (Hunan University) · 2026 · license: not stated · last change 2026-08-09

## What you need

- Ubuntu 22.04.5 with an X11 desktop (author's host)
- NVIDIA GPU with working driver; tested on RTX 5070 Laptop, 8 GB, driver 580.173.02
- Docker 29.6.2 and Docker Compose 5.3.1 (author's versions)
- NVIDIA Container Toolkit 1.19.1
- Official RMUA 2026 simulator build, `simulator_12.0.0.5`, about 2 GB
- Base image `adamrehn/ue4-runtime:noaudio`; ROS1 Noetic is installed inside the container
- CPU with 16 or more cores for the default `0-15` pinning, or set `SIM_CPUSET`
- Optional: VS Code with the Dev Containers extension

## Build and run

1. Check the GPU and Docker first: `nvidia-smi`, `docker ps`, then `docker run --rm --gpus all nvidia/cuda:12.2.0-base-ubuntu22.04 nvidia-smi`.
2. Put the official build in `simulator/Build/LinuxNoEditor` and run `chmod +x` on `RMUA/Binaries/Linux/RMUA-Linux-Shipping` inside it.
3. Inside `LinuxNoEditor`, create the folder `RMUA/Saved` and copy `simulator/settings.json` to `RMUA/Binaries/Linux/settings.json`. Without both, the read-only mount fails.
4. If `XAUTHORITY` is empty: `export XAUTHORITY="/run/user/$(id -u)/gdm/Xauthority"`. Validate the setup with `docker compose config`.
5. Build the runtime image from the folder that holds `compose.yaml`: `docker compose build simulator`.
6. Start with a window: `SEED=123 RENDER_MODE=window docker compose up simulator`. Use `RENDER_MODE=offscreen` for no window.
7. Check topics: `docker compose exec simulator bash -lc 'source /opt/ros/noetic/setup.bash && rostopic list'`. Expect IMU 100 Hz, lidar 10 Hz, cameras 20 Hz.
8. Stop with Ctrl+C, then `docker compose down`. The build files and the image are kept.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HNUYueLuRM/RMUA-livo-ego/blob/main/README.md) | Full guide: setup, daily use, algorithm container, competition rules, troubleshooting |
| [`compose.yaml`](https://github.com/HNUYueLuRM/RMUA-livo-ego/blob/main/compose.yaml) | Simulator service: GPU, host network, mounts, seed, render mode, CPU pinning |
| [`simulator/`](https://github.com/HNUYueLuRM/RMUA-livo-ego/tree/main/simulator) | Per the README: `Dockerfile.sim-runtime`, `settings.json` for cameras and lidar, and the place for the official `Build/` |
| [`algorithm/`](https://github.com/HNUYueLuRM/RMUA-livo-ego/tree/main/algorithm) | Algorithm code; the README places the official base repository here, with `basic_dev` as the development folder |
| [`scripts/`](https://github.com/HNUYueLuRM/RMUA-livo-ego/tree/main/scripts) | Top-level scripts, not described in the part of the README read |
| [`auto_start.sh`](https://github.com/HNUYueLuRM/RMUA-livo-ego/blob/main/auto_start.sh) | Start script, not described in the part of the README read |
| [`docs/`](https://github.com/HNUYueLuRM/RMUA-livo-ego/tree/main/docs) | Documents, contents not listed |

## Good to know

- The name suggests lidar-inertial-visual odometry plus an EGO-type planner, but the README part read explains neither. Inspect `algorithm/` before counting on a working autonomy stack.
- The guide is written for one laptop. Change the `/home/rainple/RMUA` paths, the proxy at `127.0.0.1:10808`, the user ID 1000 and the CPU range `0-15` for your machine.
- The simulator build is mounted read-only, not copied into the image. Changing the build, `settings.json`, seed or render mode needs only a restart; changing the Dockerfile or its start script needs a rebuild.
- Submit only the algorithm image, not the simulator image. Limits cited from rules V1.0.0: under 15 GB, no GUI, must not exit, and the drone must leave the start area within 30 s of deployment.
- The first control message fixes the mode for the whole run: body velocity or motor PWM. Do not publish test messages to the other topic. Both accept up to 100 Hz.
- GPS reads 0 inside the factory area, so the drone needs its own localization there. World coordinates are NED (Z down), not the ENU frame common in ROS.
- Simulated sensors: front and rear stereo pairs (960x720, 60 degree FOV, 20 Hz, 300 mm baseline), MID360 lidar (30 m, 10 Hz, 20,000 points per frame), 100 Hz IMU, 10 Hz GPS, 50 Hz wind sensor.
- Do not hard-code `ROS_IP`, `ROS_HOSTNAME` or `ROS_MASTER_URI` in the submitted image; the competition server assigns its own network. The official base code is `RoboMaster/IntelligentUAVChampionshipBase`, branch `RMUA2026`.
- No license is stated. The end of the README was cut off, so later troubleshooting entries are not covered here. Offscreen mode still needs the GPU for camera rendering.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
