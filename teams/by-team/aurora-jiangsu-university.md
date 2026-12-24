<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# AURORA (Jiangsu University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 15 links · China

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Aurora RM2026 engineer robot firmware (STM32H723)](https://github.com/Aurora-UJS/Engineer_26) | code | C firmware for a 2026 engineer robot on an STM32H723 (CMake, CubeMX, FreeRTOS). Built on Henan University of Science and Technology's dx_framework for the Damiao MC02 board, with docs for CAN, IMU, motor, referee and supercap modules. | AURORA (Jiangsu University) · 2026 · MIT | [dx_framework readme and module docs](https://github.com/Aurora-UJS/Engineer_26/blob/Master/dx_framework_readme.md) |
| [Aurora RM2026 hero custom client with dual video feeds](https://bbs.robomaster.com/article/1936344) | code | Linux client in Go, Wails and Vue 3 showing official H.265 video, a 0x0310 H.264 camera feed and an editable HUD. Verified only on Debian 13, needs X11/XWayland. A backup view, not a replacement for the official client; never proven in a match. | AURORA (Jiangsu University) · 2026 · CC BY-NC-SA 4.0 | [Repo notes: Pacific_doorlock_sniper](../../notes/repos/astershining-pacific-doorlock-sniper.md) · [Repo notes: custom_image_bridge_arch](../../notes/repos/astershining-custom-image-bridge-arch.md) · [Custom client (GitHub)](https://github.com/asterShining/Robomaster_Aurora_Client) · [Onboard low-bitrate video code (GitHub)](https://github.com/asterShining/Pacific_doorlock_sniper) · [Custom image bridge (GitHub)](https://github.com/asterShining/custom_image_bridge_arch) |
| [RM2026 sentry firmware based on HNU basic_framework (Jiangsu University)](https://github.com/suegery-ws/sjl-2026shaobing-continue-update) | code | STM32F407 sentry control code in C, adapted from Hunan University YueLu's 2022-2023 framework. Has CMake and Makefile builds, J-Link and ST-Link scripts, and the author's notes on lessons learned and open problems. | AURORA (Jiangsu University) · 2026 · MIT |  |
| [Aurora nav_serial: ROS 2 serial link between NUC and C-Board](https://github.com/Aurora-UJS/nav_serial) | code | C++ ROS 2 node that links a NUC to the C-Board over serial. Subscribes to cmd_vel and publishes gimbal state. Has a launch file and config. Needs the separate rm_interfaces package, which is not included. | AURORA (Jiangsu University) · 2026 |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RoboMaster vision textbook for new members (Aurora UJS)](https://github.com/Aurora-UJS/RMCV_Tutorial) | course | Free Chinese textbook for new vision members, from Linux and toolchain basics through math theory and practical techniques to whole-robot applications. Read online or download the PDF; Typst source and CI build included. Last updated August 2026. | AURORA (Jiangsu University) · 2026 · GPL-3.0 | [**English PDF**](../../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf) · [Repo notes](../../notes/repos/aurora-ujs-rmcv-tutorial.md) · [Online reader](https://aurora-ujs.github.io/RMCV_Tutorial/) · [Full book (PDF)](https://aurora-ujs.github.io/RMCV_Tutorial/main.pdf) |
| ⭐ [Dart guide-light vision in C++20 without ROS](https://github.com/Aurora-UJS/dart_vision) | code | Green-light detection, Kalman tracking, PnP and 1 kHz serial output in one process. Builds for x86 and 32-bit ARM such as RV1106. Includes video replay without hardware, a calibration tool, unit tests and systemd scripts. | AURORA (Jiangsu University) · Apache-2.0 | [Repo notes](../../notes/repos/aurora-ujs-dart-vision.md) · [Repo notes: rmvision_dart](../../notes/repos/pnx-hkustgz-rmvision-dart.md) · [Code tour: rmvision_dart](../../notes/code-tours/pnx-hkustgz-rmvision-dart.md) · [Reference: rmvision_dart](https://github.com/PnX-HKUSTGZ/rmvision_dart) · [Reference: wust_dart_vision](https://github.com/WUST-RM/wust_dart_vision) · [Reference: wust_dart_rack](https://github.com/WUST-RM/wust_dart_rack) · [Reference: WMJ RM2025 dart technical report](https://bbs.robomaster.com/article/809863) |
| [Aurora RM2026 sentry armor detection code in C++20](https://github.com/Aurora-UJS/sentry_aim_26) | code | Early C++20 code with an armor detector, models, ONNX Runtime and tests. The README also plans PnP, tracker and serial modules, which are not in the source folders yet. Built with clang 19, CMake, Ninja and vcpkg. | AURORA (Jiangsu University) · 2026 | [Repo notes](../../notes/repos/aurora-ujs-sentry-aim-26.md) |
| [Jiangsu University AURORA 2025 ROS 2 auto-aim and power rune code](https://github.com/Aurora-UJS/aurora_aim25) | code | ROS 2 Humble stack; README closely follows Central South University's FYT2024 project. Has g2o yaw refinement, OpenVINO rune detection, Ceres curve fitting and an autostart watchdog. Navigation packages are not included. | AURORA (Jiangsu University) · 2025 · Apache-2.0 | [CSU-RM-Sentry (navigation modules)](https://github.com/baiyeweiguang/CSU-RM-Sentry) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Sentry Nav 26: ROS 2 Jazzy sentry navigation stack with MINCO and MPC](https://github.com/Aurora-UJS/sentry_nav_26) | code | Full sentry stack: Small Point-LIO, online ESDF mapping, JPS global planner, kinodynamic A*, MINCO trajectories and 50 Hz MPC tracking. Adds stuck recovery, a traversability labeling plugin and an RMUC 2025 Gazebo Harmonic world. | AURORA (Jiangsu University) · 2026 | [Repo notes](../../notes/repos/aurora-ujs-sentry-nav-26.md) · [Repo notes: rm_sim_26](../../notes/repos/neomelt-rm-sim-26.md) · [Code tour](../../notes/code-tours/aurora-ujs-sentry-nav-26.md) · [RMUC 2025 Gazebo world (rm_sim_26)](https://github.com/Neomelt/rm_sim_26) · [Small Point-LIO (LiDAR-inertial odometry)](https://github.com/Aurora-UJS/small_point_lio) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Aurora team website and source (Jiangsu University)](https://aurora-ujs.github.io/Aurora_UJS_website/) | website | Official team site with pages for members, awards, projects, patents, events, news and a blog. Source is open: Astro 5 and Tailwind CSS 4, with content in Markdown files and automatic GitHub Pages deployment. | AURORA (Jiangsu University) · BSD-3-Clause | [Website source code](https://github.com/Aurora-UJS/Aurora_UJS_website) |
| [Jiangsu University Aurora team Bilibili channel](https://space.bilibili.com/690755074) | community | Team video channel with 27 uploads when checked, including recruiting talks and clips of a wheel-legged robot. | AURORA (Jiangsu University) |  |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [C++20 robot software project template with dev container](https://github.com/Aurora-UJS/cpp_dev_template_repository) | template | GitHub template for starting robot software modules. Sets up an Ubuntu 22.04 dev container, Clang 20, LLD, Ninja, CMake, Conan 2.0 with fmt and spdlog, and a pre-commit hook that pins clang-format 20.1.0. | AURORA (Jiangsu University) |  |
| [robomaster-monitor: Feishu (Lark) alerts for new RoboMaster forum posts](https://github.com/Aurora-UJS/robomaster-monitor) | tool | Go program that logs in to the RoboMaster forum with headless Chrome (chromedp), skips pinned posts, stores articles in SQLite and sends Feishu bot cards for new ones. README suggests a 5-minute interval. | AURORA (Jiangsu University) | [Repo notes](../../notes/repos/aurora-ujs-robomaster-monitor.md) · site blocks some visitors |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Wheel-legged infantry and motor control blog by a Jiangsu University Aurora member](https://github.com/keil101er/my-blog) | article | Balancing infantry notes (STM32F407, DM-8009 joints): LQR with leg-length gain scheduling, five-bar kinematics, virtual model control. Season review traces jump-landing power cuts to the battery. Also FOC. No firmware. | AURORA (Jiangsu University) · 2026 | [Repo notes](../../notes/repos/keil101er-my-blog.md) · [Blog site (best for formulas and video)](https://keil101er.github.io/my-blog/) · [Wheel-legged control overview](https://github.com/keil101er/my-blog/blob/main/notes/projects/WheelLeggedControlOverview.md) · [2026 season review](https://github.com/keil101er/my-blog/blob/main/notes/competition/RoboMasterReview.md) |
| [Jiangsu University Aurora team on GitHub](https://github.com/Aurora-UJS) | code | 24 repos. RMCV_Tutorial is a vision textbook for new members, readable online or as a PDF. robomaster-monitor sends new RoboMaster forum posts to the chat app Feishu. Also 2026 sentry navigation and engineer firmware. | AURORA (Jiangsu University) | [Repo notes: robomaster-monitor](../../notes/repos/aurora-ujs-robomaster-monitor.md) · [Repo notes: sentry_nav_26](../../notes/repos/aurora-ujs-sentry-nav-26.md) · [Code tour: sentry_nav_26](../../notes/code-tours/aurora-ujs-sentry-nav-26.md) · [Vision textbook (read online)](https://aurora-ujs.github.io/RMCV_Tutorial/) · [Vision textbook PDF](https://aurora-ujs.github.io/RMCV_Tutorial/main.pdf) · [robomaster-monitor](https://github.com/Aurora-UJS/robomaster-monitor) · [2026 sentry navigation](https://github.com/Aurora-UJS/sentry_nav_26) · [2026 engineer firmware](https://github.com/Aurora-UJS/Engineer_26) |
