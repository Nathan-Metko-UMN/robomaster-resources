# RoboRTS-Sukuna: DJI RoboRTS ported to ROS Noetic with the RMUA 2022 map

<!-- source: https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna -->
<!-- section: autonomy/ai-challenge -->
<!-- about: DJI's RoboRTS stack ported to Ubuntu 20.04, ROS Noetic and OpenCV 4, with the RMUA 2022 map, messages and base package and a localization startup fix; no match code. -->

A modified copy of DJI's open-source RoboRTS robot stack that builds on Ubuntu 20.04 with ROS Noetic and OpenCV 4. It updates the map, Stage world, message and base packages to RMUA 2022. It is a base for further development; the RMUA 2022 match code is not included.

[Repository](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna) · C++ · 2022 · license: not stated · last change 2024-05-07

## What you need

- Ubuntu 20.04
- ROS Noetic with catkin
- OpenCV 4 (ships with ROS Noetic; 4.2.0 libraries in the README)
- Optional: OpenCV 3 built from source (README example 3.4.16)
- Stage simulator for debugging with the supplied world file

## Build and run

1. Put the packages in a catkin workspace on Ubuntu 20.04 with ROS Noetic. The README assumes this step and does not describe it.
2. Build with `catkin_make -DCATKIN_WHITELIST_PACKAGES=""`.
3. After the build, start the planning test. The README gives `roslaunch roborts_bring_up test_plan.launch`, but the folder is named `roborts_bringup`, so try that package name if the first is not found.
4. Only if you want OpenCV 3: install the listed apt packages, then build the OpenCV 3.4.x source with `cmake ..`, `make -j4` and `sudo make install`.
5. OpenCV 3 only: edit `/opt/ros/noetic/share/cv_bridge/cmake/cv_bridgeConfig.cmake` near line 90 so the include path and the `set(libraries ...)` list point to your OpenCV 3 install.
6. OpenCV 3 only: set `find_package(OpenCV 3 REQUIRED)` in the `CMakeLists` files, then rebuild.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/blob/main/README.md) | Build and launch commands, list of changes, map notes, OpenCV 3 instructions |
| [`roborts_bringup/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_bringup) | Bringup package; look here first for the launch file named in the README |
| [`roborts_base/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_base) | Base package, updated to the RMUA 2022 version |
| [`roborts_msgs/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_msgs) | ROS message package, updated to the RMUA 2022 version |
| [`roborts_localization/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_localization) | Localization package; the startup failure of this node was fixed |
| [`roborts_planning/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_planning) | Planning package |
| [`roborts_costmap/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_costmap) | Costmap package |
| [`roborts_decision/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_decision) | Decision package; the team's RMUA 2022 match code is not included |
| [`roborts_camera/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_camera) | Camera package, some OpenCV calls changed for OpenCV 4 |
| [`roborts_tracking/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_tracking) | Tracking package, some OpenCV calls changed for OpenCV 4 |
| [`roborts_detection/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_detection) | Detection package |
| [`roborts_dwa/`](https://github.com/SukunaShinmyoumaru-hust/RoboRTS-Sukuna/tree/main/roborts_dwa) | Separate package; the name suggests a DWA local planner, but the README does not describe it |

## Good to know

- The localization node failed to start. The README blames the C++ compiler combined with non-standard code in some functions, in files such as `amcl.cpp` and `teb_local_planner.cpp`. This port fixes it.
- The map follows the RMUA 2022 rules at a stated 20:1 scale and includes the 30 cm wide fence on all four sides. Localization coordinates are referenced to the outer edge of the fence, not the inner field edge.
- The Stage world file now marks the front of each robot, which makes heading visible in simulation.
- The map, messages and base package are specific to RMUA 2022. Another field or robot will need its own map and probably changes to the base and message packages.
- The OpenCV 3 route edits a system-wide ROS file, so it can affect other workspaces on the same computer. Back up the file first.
- The README's replacement `cv_bridge` snippet misspells a variable as `cv_brideg_INCLUDE_DIRS`. Use `cv_bridge_INCLUDE_DIRS`, and replace the parenthesized example path with your own.
- The README does not list robot hardware, sensors, onboard computer, embedded firmware, a full ROS dependency list or measured performance.
- No license is stated for this repository. It is based on https://github.com/RoboMaster/RoboRTS, so check the license there and ask the author before reuse.
- The last change was on 2024-05-07. The team is not named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
