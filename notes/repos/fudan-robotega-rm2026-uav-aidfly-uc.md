# ega-uav-slam: drone SLAM to PX4 deployment stack, RobotEGA (Fudan University), 2026

<!-- source: https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Docker-based ROS 2 Humble stack from Fudan's RobotEGA that feeds ODIN1 or Livox/Velodyne LiDAR SLAM poses through a patched mavros into PX4 EKF2 on a RoboMaster drone. -->

Onboard software for the RoboMaster drone by Fudan's RobotEGA. It takes LiDAR SLAM poses, passes them through mavros into PX4 EKF2 vision fusion, and starts at power-on. It covers localization and deployment only; the README describes no aiming or shooter code.

[Repository](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC) · C++ · EGA (Fudan University) · 2026 · license: not stated · last change 2026-07-15

## What you need

- ODIN1 LiDAR sensor on USB (vendor ID 2207:0019), the default pose source
- Optional instead of ODIN1: Livox Mid-360 or Velodyne with FAST-LIO (Point-LIO also named)
- Flight controller running PX4 with EKF2, connected over MAVLink
- arm64 onboard computer; docs cover Jetson Orin Nano and Pi 5
- arm64 development machine for the listed build commands
- Docker, plus Docker Compose for the debug container
- ROS 2 Humble with mavros (patched mavros_extras)
- GeographicLib datasets (in `dockerfiles/geographiclib-datasets/`)
- Python 3 for the sync and verify scripts (sync uses paramiko)

## Build and run

1. On the arm64 development machine, build the runtime image: `bash scripts/build_native.sh --tag ega-uav:runtime-v1.0`.
2. Build the ROS workspace into `install/`: `bash scripts/build_install.sh`.
3. Push image, `install/` and source: `bash scripts/deploy_to_drone.sh <user>@<drone-ip>`. After later Python edits, push code only: `python3 scripts/sync_to_drone.py <user>@<drone-ip> -k` (`-r -k` for launch or setup.py edits).
4. Work through the PX4 setup and pre-flight checklist in `docs/UAV_DEPLOY.md`.
5. On the drone, check the service: `sudo systemctl status rm_dep.service`.
6. Check that poses reach mavros: `docker exec rm_dep bash -c "ros2 topic hz /mavros/vision_pose/pose"`.
7. Run the 8 autostart checks: `python3 scripts/verify_autostart.py <user>@<drone-ip>`.
8. To debug on the development machine, copy `.env.example` to `.env`, set LiDAR, FCU_URL and IP, then run `docker compose -f docker-compose.dev.yml up -d`.

## Where things are

| Path | What is there |
|---|---|
| `docs/UAV_DEPLOY.md` | Deployment manual: PX4 side and pre-flight checklist |
| `src/slam_to_mavros/` | The team's own bridge node from SLAM odometry to mavros vision_pose |
| `dockerfiles/mavros-patch.diff` | Patch that makes the mavros vision_pose subscription work on Humble |
| `docs/PX4_ONLY_TEST.md` | How to test the PX4 link without a LiDAR |
| `docs/ODIN_INTEGRATION_TEST.md` | Test procedure with the real ODIN1 sensor |
| `docs/AUTOSTART.md` | systemd autostart and watchdog details |
| `docs/ARM64_BUILD.md` | Build guide for Jetson Orin Nano and Pi 5 |
| [`scripts/`](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC/tree/master/scripts) | Build, deploy, sync, autostart and verification scripts |
| [`docker-compose.dev.yml`](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC/blob/master/docker-compose.dev.yml) | Debug container with mounts, devices, network and ROS environment |
| [`Dockerfile.uav`](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC/blob/master/Dockerfile.uav) | Runtime image for the drone |
| [`Dockerfile.uav.build`](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC/blob/master/Dockerfile.uav.build) | Build image, based on the runtime image, with build tools added |
| [`paras_setting.md`](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC/blob/master/paras_setting.md) | By its name, parameter settings; the README does not describe it |

## Good to know

- PX4 EKF2 rejected vision poses because ODIN1 timestamps drift. The fix is `force_ros_stamp=true` in `slam_to_mavros_node`.
- On ROS 2 Humble the mavros vision_pose callback did not fire, which the team attributes to an rclcpp bug. Their patch creates the subscription directly in the constructor.
- Do not install mavros-extras with apt. That version lacks the patch and conflicts with the source-built one.
- The runtime image has no compiler. If `install/` is missing, the container exits with a fatal error, so build the workspace first.
- The Tegra kernel lacks iptable_raw, so Docker build and run need `--network=host`. When running colcon by hand, set `--build-base` and `--install-base` to folders under `/opt/uav_ws`, or output stays inside the container.
- CI builds both images and pushes them to ghcr.io. The pull commands use an owner placeholder, and the README does not confirm that the images are public.
- The README tells readers to start with `HANDOVER.md` for progress and blockers, and also lists `tests/`. Neither appears in the top-level file list.
- The README gives no flight results, localization accuracy, airframe details or PX4 version. It calls `src/mavros` a git submodule, but the file list shows no `.gitmodules`, so check that the folder is filled after cloning.
- No license is stated. The repository was created 2026-07-14 and last changed 2026-07-15, so it shows little public history.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
