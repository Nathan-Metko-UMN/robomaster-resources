# dora-nav: LiDAR mapping, localization and path following on the dora framework

<!-- source: https://github.com/dora-rs/dora-nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS-free C++ navigation stack on dora with Livox and RoboSense drivers, LiDAR-inertial odometry, SLAM, NDT localization, A* and pure pursuit; not RoboMaster-specific. -->

A C++ navigation stack for ground robots that runs on dora instead of ROS: LiDAR drivers, odometry, mapping, localization, A* planning and pure pursuit tracking. It is not RoboMaster-specific. Two real vehicles serve as worked examples, Tracer Mini and Hunter SE.

[Repository](https://github.com/dora-rs/dora-nav) · C++ · license: not stated · last change 2026-12-17

## What you need

- Computer: x86 with Ubuntu 22.04, Jetson AGX Orin with Ubuntu 20.04, or Ascend 310P with OpenEuler (each has an install guide)
- Also listed as supported, no guide linked: Radxa Orion O6 (Linux, OpenHarmony) and RK3588 (OpenHarmony)
- LiDAR with IMU data: Livox MID360 or a RoboSense unit; the Hunter SE example uses a Helios-16P plus a WitMotion IMU
- Chassis: Tracer Mini (differential), Hunter SE (Ackermann) or Ranger Mini V3; MickRobot X4 driver is off by default
- dora 1.1.0 according to the integration guide reference (the install section still says 1.0)
- Libraries: Livox-SDK2, ndt_omp, serial, g2o, nlohmann-json
- Rerun SDK 0.31.2 for visualization
- Python 3 for the profile and check tools (CI uses 3.10 and 3.11)

## Build and run

1. Follow the guide for your platform: `docs/INSTALL_x86.md`, `docs/INSTALL_Orin.md` or `docs/INSTALL_310P.md`. Create the empty folders by hand, such as `maps/pcd` and `maps/pgm`.
2. Build: `mkdir build && cd build`, then `cmake .. && make -j$(nproc)`. Switches such as `-DBUILD_MAPPING=OFF` leave out module groups.
3. Describe the robot in `robots/<robot>/robot.yaml` and the map and start pose in `sites/<site>/site.yaml`.
4. Generate the dataflow and node configs: `python3 tools/profile/render.py --robot tracer_mini --site garage_20261121`
5. Static check: `python3 tools/conformance/run.py check --robot tracer_mini --site garage_20261121 --level 0 --work /tmp/conf`
6. Start: `dora up`, then `(cd apps/tracer && dora start tracer-nav.gen.yml --name tracer-nav --detach)`. The chassis does not move yet.
7. With a person beside the robot confirming the area is safe, run `python3 tools/nav_ctl.py arm`.
8. Send a goal in map meters and heading in degrees: `python3 tools/nav_ctl.py goal 1.0 0.5 0`. Stop with `python3 tools/nav_ctl.py disarm`.

## Where things are

| Path | What is there |
|---|---|
| `docs/INTEGRATION.md` | How to run from a robot profile and add a new robot; reference for the dora version |
| `docs/ROBOT_PROFILE.md` | Explains the robot and site profile files |
| `docs/NAV_API.md` | Navigation interface v1: send goals, cancel, read status |
| [`robots/`](https://github.com/dora-rs/dora-nav/tree/main/robots) | Robot profiles; sensor and chassis driver descriptions are in robots/_drivers/ |
| [`sites/`](https://github.com/dora-rs/dora-nav/tree/main/sites) | Site profiles with map and start pose |
| [`apps/`](https://github.com/dora-rs/dora-nav/tree/main/apps) | dora dataflows, including older handwritten ones; apps/common/autostart.sh starts navigation at boot |
| `modules/localization/` | NDT localization with LiDAR and IMU, and the pose fuser that combines map pose with odometry |
| `modules/mapping/` | hdl_graph_slam port, lightning-lm with loop closure, and NDT mapping (not built by default) |
| `modules/planner/` | A* global planner, pure pursuit and DWA local planners (DWA not built by default) |
| [`tools/`](https://github.com/dora-rs/dora-nav/tree/main/tools) | Profile generator, conformance checks, nav_ctl.py, PCD to PGM map converter and PGM map editor |
| [`tests/`](https://github.com/dora-rs/dora-nav/tree/main/tests) | Test suite; tests/runtime_v2/README.md covers tests run on Orin and Xavier |
| `docs/CHANGELOG.md` | Development problems and design trade-offs |

## Good to know

- The default local planner, pure pursuit, only follows a path. The DWA planner, which does obstacle avoidance, is not built by default.
- The README mentions no RoboMaster chassis, referee system or game logic. A team would need its own chassis driver description and robot profile. Mecanum or omni wheel support is not stated.
- Dataflows and node configs are generated from the profiles and should not be edited by hand. Changing LiDAR, IMU or chassis means editing the `sensors` or `chassis` section and generating again.
- The pose fuser combines map localization with odometry and outputs the robot pose in the map at the odometry rate.
- No repository-wide license is stated. The README marks the Super-LIO odometry module as GPLv3. Check the terms of each module before reusing code.
- The README gives two dora versions: 1.0 in the install section and 1.1.0 at the top of the quick start, which says the integration guide decides. CI also uses the 1.1.0 C API.
- The older handwritten dataflows still run with `dora run apps/xxx.yml`, but they do not use the robot profiles.
- CI runs Python tests, static checks on four profiles (`tracer_mini`, `hunter_se`, `ref_ackermann`, `go2_mid360`) and a core C++ build on Ubuntu 24.04. It does not build drivers, chassis, mapping or visualization, and uses no hardware.
- The README gives no localization accuracy, speed or CPU load figures. It links an indoor navigation video: https://www.bilibili.com/video/BV199KJ6bEwj

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
