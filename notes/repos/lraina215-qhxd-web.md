# QHXD: RK3588 robot backend, web dashboard, voice commands and Nav2 missions

<!-- source: https://github.com/LRaina215/QHXD_Web -->
<!-- section: tools/other -->
<!-- about: RK3588 vehicle robot software with a FastAPI backend, Vue 3 dashboard, voice and LLM commands, YOLO26 detection, WebRTC video and Nav2 missions; navigation code is in a separate repository. -->

Software for the Qionghai Xindong (QHXD) vehicle robot. A FastAPI backend on an RK3588 links a Vue 3 dashboard, voice/LLM input, YOLO26 detection, live video and Nav2 missions. The README (2026-07-14) says navigation, web bridge and missions meet demo goals; obstacle, emergency-stop and endurance tests remain.

[Repository](https://github.com/LRaina215/QHXD_Web) · Python · license: not stated · last change 2026-11-04

## What you need

- RK3588 computer with ROS 2 Humble and systemd
- Livox MID360 lidar on wired port `eth1` (lidar 192.168.1.3, host 192.168.1.50)
- C board (embedded controller) on USB serial `/dev/ttyCBoard`, 115200 baud
- Hik MV-CS020-10UC USB camera with the MVS SDK, or a USB/UVC camera
- USB microphone and ES8388 onboard speaker output
- Separate navigation workspace `~/livox_ws` (GitHub: LRaina215/QHXD_NAV)
- FunASR SenseVoiceSmall and FSMN VAD models, run on CPU
- API keys for DeepSeek (LLM) and Xiaomi MiMo V2.5 (speech output)
- For public access: cloud server with Nginx, Cloud Gateway and MediaMTX, linked by Tailscale

## Build and run

1. Put the repository at `/home/robomaster/QHXD` (the documented paths assume this) and set up `~/livox_ws` from QHXD_NAV using its own README.
2. Create the root `.env` (`.env.example` is provided): API keys, audio device, lidar route, camera stream URL and `QHXD_BOOT_NAV_MODE`.
3. Run `./scripts/install_backend_service.sh`, then `./scripts/configure_robot_audio.sh`.
4. Run `sudo install -m 0644 systemd/qhxd-boot.service /etc/systemd/system/qhxd-boot.service`, `sudo systemctl daemon-reload`, then `sudo systemctl enable --now qhxd-boot.service`.
5. To map a new site, run `./scripts/stop_navigation_mode.sh`, then `./scripts/start_navigation_mode.sh mapping`. Use `bringup` later for AMCL plus Nav2.
6. Set map poses in `backend/app/config/waypoints.json`, source the ROS workspaces, run `python3 scripts/nav2_mission_executor.py --check-config`, then restart `qhxd-nav-mission`.
7. Check with `./scripts/status_public_robot.sh` and `curl http://127.0.0.1:8000/health`.
8. For local development, `./scripts/start_all.sh` starts the backend, Vite and USB camera detection; `./scripts/start_hik_web.sh` does the same with the Hik camera.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LRaina215/QHXD_Web/blob/master/README.md) | Main manual: architecture, configuration, API list, acceptance checks |
| [`backend/`](https://github.com/LRaina215/QHXD_Web/tree/master/backend) | FastAPI backend for the RK3588; `app/config/` holds waypoints, patrol routes, voice commands and robot profile |
| [`frontend/`](https://github.com/LRaina215/QHXD_Web/tree/master/frontend) | Vue 3 dashboard |
| [`cloud_gateway/`](https://github.com/LRaina215/QHXD_Web/tree/master/cloud_gateway) | Public relay with token checks, rate limits and a route allowlist |
| `experiments/rknn_yolo/` | YOLO26 on RKNN, camera detection, camera config files and its own README |
| [`standard_robot_pp_ros2/`](https://github.com/LRaina215/QHXD_Web/tree/master/standard_robot_pp_ros2) | Current ROS 2 serial package for the C board; includes the Point-LIO config |
| [`navigation_web_bridge/`](https://github.com/LRaina215/QHXD_Web/tree/master/navigation_web_bridge) | Read-only bridge that sends map, pose and paths to the dashboard |
| [`scripts/`](https://github.com/LRaina215/QHXD_Web/tree/master/scripts) | Start, stop, status and device setup scripts, plus the Nav2 mission executor |
| [`systemd/`](https://github.com/LRaina215/QHXD_Web/tree/master/systemd) | Service templates for the RK3588 |
| [`streaming/`](https://github.com/LRaina215/QHXD_Web/tree/master/streaming) | MediaMTX, Nginx and video configuration |
| [`docs/`](https://github.com/LRaina215/QHXD_Web/tree/master/docs) | Protocol and development phase documents |
| [`rtt_nav_bridge/`](https://github.com/LRaina215/QHXD_Web/tree/master/rtt_nav_bridge) | Old serial bridge, kept for reference only |

## Good to know

- The README describes waypoint trips, patrols and voice queries. It mentions no referee system, auto-aim or shooter, so its use for a team is as a reference for dashboards, Nav2 missions and video.
- Navigation is not in this repository. The chain is MID360, Point-LIO, slam_toolbox or AMCL, then Nav2 with Theta* and Omni PID Pursuit, kept in LRaina215/QHXD_NAV.
- Vision and the LLM never drive the chassis directly. Movement commands need a second confirmation, public writes need a token, and public mission control also needs `PUBLIC_CONTROL_ENABLED=true`.
- Only one node may publish each transform. The Point-LIO config turns off C board `/odom` and `odom -> base_link`. Do not run mapping and localization together.
- Known problem: after the C board serial node stops, the USB cable must be replugged or the board power cycled before it can start again. Never run `rtt_nav_bridge` at the same time.
- Video: hardware H.264 at 1280x720, 10 fps target, 1.2 Mbit/s, by WebRTC with HLS and MJPEG fallback. YOLO26n takes 640x640 input and runs separately at a configured 5 fps.
- Reported CPU load: about 2% for the C++ IMU bridge at 20 Hz and 0 to 2% of one core for the idle mission executor. Startup can take minutes because of a 90 s uptime wait and slow Point-LIO start.
- Boot sets the AMCL pose to `home`. If the robot starts elsewhere, set `QHXD_NAV_INITIAL_POSE_ENABLED=false` and set the pose in RViz. For another robot, also change paths, IP addresses, audio devices and waypoints.
- No license is stated, so ask the author before reusing code. The README text supplied was cut near the end, and it gave no full dependency list or `colcon` build steps.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
