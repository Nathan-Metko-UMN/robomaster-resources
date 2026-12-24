# rmoss_gazebo: Gazebo simulation plugins and interfaces for RoboMaster (RoboMaster OSS)

<!-- source: https://github.com/robomaster-oss/rmoss_gazebo -->
<!-- section: autonomy/simulation -->
<!-- about: Gazebo Harmonic plugins, robot base interface and camera interface for simulating RoboMaster robots in ROS 2 Jazzy; models are in a separate repository. -->

ROS 2 packages from the RoboMaster OSS project that add Gazebo simulation support: simulator plugins, a robot base interface that stands in for part of the embedded controller, and a simulated camera interface. It is a base layer for testing robot software, not a full robot program.

[Repository](https://github.com/robomaster-oss/rmoss_gazebo) · C++ · RoboMaster OSS (RMOSS) · license: Apache-2.0 · last change 2026-01-25

## What you need

- ROS 2 Jazzy (`jazzy` branch)
- Gazebo Harmonic (Gazebo Sim 8)
- Ubuntu or another apt-based system (install steps use `apt-get`)
- `rmoss_interfaces`, `jazzy` branch, built from source
- `rmoss_gz_resources`, `jazzy` branch, built from source
- `rosdep` and `colcon`

## Build and run

1. Run `sudo apt-get install curl lsb-release gnupg`, then add the packages.osrfoundation.org key and apt source with the two commands in `README.md`.
2. Run `sudo apt-get update` and `sudo apt-get install gz-harmonic`.
3. In the `src` folder of your ROS 2 workspace: `git clone https://github.com/robomaster-oss/rmoss_gazebo.git -b jazzy`
4. In the same folder: `git clone https://github.com/robomaster-oss/rmoss_interfaces.git -b jazzy`
5. In the same folder: `git clone https://github.com/robomaster-oss/rmoss_gz_resources.git -b jazzy --depth=1`
6. From the workspace root: `rosdep install -y -r -q --from-paths src --ignore-src --rosdistro jazzy`
7. Build with `colcon build`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/robomaster-oss/rmoss_gazebo/blob/jazzy/README.md) | Module table, dependencies and install commands (Chinese) |
| [`rmoss_gz_plugins/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/rmoss_gz_plugins) | RoboMaster plugins for the Gazebo simulator |
| [`rmoss_gz_base/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/rmoss_gz_base) | Basic robot interface for Gazebo; counterpart of `rmoss_base`, simulates some embedded controller functions |
| [`rmoss_gz_cam/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/rmoss_gz_cam) | Gazebo camera interface; counterpart of `rmoss_cam` |
| [`rmoss_gz_bridge/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/rmoss_gz_bridge) | Bridge package, judging by its name; the README does not describe it |
| [`tools/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/tools) | Tools folder; contents not described in the README |
| [`.github/`](https://github.com/robomaster-oss/rmoss_gazebo/tree/jazzy/.github) | GitHub configuration; the README links a CI workflow, `ci.yml` |

## Good to know

- The SDF models of official robots and core arena fields are in the separate `rmoss_gz_resources` repository because of their size. Clone it as well.
- The README gives no launch command or example world. After `colcon build`, it refers readers to the README of each package for usage.
- It targets the new Gazebo (Gazebo Sim 8). The README warns that classic Gazebo and the transitional Ignition releases differ considerably, and that namespaces here have been migrated.
- The library index lists a `humble` branch for ROS 2 Humble with Gazebo Fortress. The README covers only Jazzy with Harmonic.
- `rmoss_gz_base` and `rmoss_gz_cam` correspond to `rmoss_base` and `rmoss_cam`, the non-simulation RMOSS packages. `rmoss_gz_base` reproduces only part of the embedded controller's functions.
- The README does not list the individual plugins, the supported robot types, or any measured simulation accuracy or speed.
- The design is explained on a separate page: https://robomaster-oss.github.io/rmoss_tutorials/#/design/rmoss_ign_design
- License: Apache-2.0. Created 2020-11-23, last change 2026-01-25. The README names Zhenpeng Ge as maintainer.

## Known problems and fixes

- **Build on ROS 2 Humble fails: "fatal error: ros_ign_bridge/convert.hpp: No such file or directory"** A bug in the repository: ros-ign was renamed to ros-gz. The fix is in pull request 9 (https://github.com/robomaster-oss/rmoss_gazebo/pull/9), so update to a version that includes it. ([issue 8](https://github.com/robomaster-oss/rmoss_gazebo/issues/8))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
