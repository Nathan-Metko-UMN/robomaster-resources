# robomaster_gui: strategy-game style control screen for UWB-tracked robots (MohismLab)

<!-- source: https://github.com/MohismLab/robomaster_gui -->
<!-- section: s1-ep/ros -->
<!-- about: Godot 4.5 and ROS 2 Humble control screen that shows UWB-tracked S1 robots, quadrupeds and drones in 3D and moves selected robots in formation. -->

A Godot 4.5 and ROS 2 desktop program by MohismLab that shows robots and UWB (ultra-wideband) anchors in 3D and drives selected robots by publishing cmd_vel. It supports the RoboMaster S1, a quadruped and Iris drones. It is a lab multi-robot tool, not competition robot code.

[Repository](https://github.com/MohismLab/robomaster_gui) · GDScript · MohismLab · license: not stated · last change 2026-10-04

## What you need

- Linux x86_64 computer (the build paths and library names are Linux ones)
- ROS 2 Humble
- Godot 4.5 editor binary
- godot-cpp, prebuilt with SCons as `template_debug`
- LinkTrack UWB anchors and tags, with a ROS node publishing `/uwb/anchors` and robot poses
- Pose filter node publishing `/uwb_ekf/<robot>/pose` (topic can be changed)
- Robots that accept `/<robot>/cmd_vel` and publish IMU heading on `/<robot>/odometry/filtered`
- Optional: `uwb_goal_nav.py` for ROS-side navigation

## Build and run

1. Place the Godot binary at `<ws>/src/godot/bin/godot.linuxbsd.editor.x86_64`, godot-cpp at `<ws>/src/godot-cpp/` and this repository at `<ws>/src/robomaster_gui_node/`. CMake variables `GODOT_BIN` and `GODOT_CPP_DIR` override the first two.
2. Build godot-cpp once: `cd <ws>/src/godot-cpp && scons platform=linux target=template_debug`
3. Keep colcon out of the Godot folders: `touch <ws>/src/godot/COLCON_IGNORE <ws>/src/godot-cpp/COLCON_IGNORE`
4. Build the package: `cd <ws> && colcon build --packages-select robomaster_gui_node`
5. Load the workspace: `source <ws>/install/setup.bash`
6. Try it without robots: `ros2 run robomaster_gui_node robomaster_gui --demo`. The first start imports the model files before the window opens.
7. Start with real robots: `ros2 launch robomaster_gui_node robomaster_gui.launch.py`. Add `fullscreen:=true` if wanted.
8. Set launch arguments for your site: `robots`, `pose_topic`, `cmd_topic`, `floor_z` (default -1.75), `cmd_domains` (default `dog=78`), `spacing` (default 0.5 m). Press `F1` in the program for the controls.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MohismLab/robomaster_gui/blob/master/README.md) | Topic table, coordinate frames, build steps, launch arguments and key bindings (Chinese) |
| [`launch/`](https://github.com/MohismLab/robomaster_gui/tree/master/launch) | `robomaster_gui.launch.py`, the launch file with all site settings |
| [`src/`](https://github.com/MohismLab/robomaster_gui/tree/master/src) | C++ bridge between ROS 2 and Godot: `ros_bridge.h`, `ros_bridge.cpp`, `register_types.cpp` |
| [`godot_project/`](https://github.com/MohismLab/robomaster_gui/tree/master/godot_project) | Godot project with scenes, scripts, shaders and robot models |
| `godot_project/scripts/` | GDScript code, including `robot_registry.gd`, which maps name prefixes to robot types |
| `godot_project/assets/models/` | Robot meshes |
| [`tools/`](https://github.com/MohismLab/robomaster_gui/tree/master/tools) | Start script template `robomaster_gui.in` and mesh converter `decimate_obj.py` |
| [`images/`](https://github.com/MohismLab/robomaster_gui/tree/master/images) | Screenshots |
| [`CMakeLists.txt`](https://github.com/MohismLab/robomaster_gui/blob/master/CMakeLists.txt) | Build file, with the Godot and godot-cpp path variables |

## Good to know

- Navigation runs inside Godot at 20 Hz: proportional control, a 0.3 m/s speed limit, an acceleration limit and repulsion between robots. Robots translate in any direction without turning, so the drive must be able to move sideways.
- The UWB frame is mirrored (left-handed) and its anchors sit 1.75 m above the floor. The program converts to an east-north-up display frame, but goals and navigation stay in the UWB frame. Other nodes that read the poses must allow for this.
- Heading comes from the pose filter when valid, otherwise from the magnetic IMU plus a learned offset. With neither, the robot first drives 0.25 m to calibrate. The initial offset can be wrong by a few degrees and is corrected while moving.
- If commanded and observed motion differ by more than 100 degrees for a sustained time, the robot stops and recalibrates.
- Drones only receive a 3D goal on `/uwb_nav/<fly>/goal_pose`, which a node on the drone side must carry out. Quadruped `cmd_vel` goes to DDS domain 78 by default, for the Go2's `go2_sport_bridge`. Change this with `cmd_domains`.
- Robot type is set by name prefix: `rm_`, `dog_` or `fly_`. To add a type, write a script that extends `RobotUnit` and add its prefix to `KINDS` in `robot_registry.gd`. Godot cannot read STL, so convert meshes with `tools/decimate_obj.py`.
- When a UWB tag loses power, the robot is frozen at its last trusted position and marked SIGNAL LOST. It is hidden after more than 5 s offline.
- The README relies on `nlink_parser2`, `uwb_ekf_adapter` and `uwb_goal_nav.py`, but does not link to them, and they are not in its folder list. Without a source of UWB poses, only demo mode is useful.
- No license is stated. The README reports that Godot 4.5 RC crashes on exit with the separate render thread mode, so that mode is left off.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
