# assignment3-ROS2: training scaffold for a Hikrobot camera node (team not known)

<!-- source: https://github.com/ZeroHour-Z/assignment3-ROS2 -->
<!-- section: team-admin/training -->
<!-- about: Training assignment with a minimal ROS 2 Humble C++ package in which trainees write their own Hikrobot camera node; not a working driver. -->

A RoboMaster training assignment in C++ for ROS 2 Humble. Trainees fork it and write a camera package on the Hikrobot MVS SDK. It ships only a minimal node, launch file and config; connecting the camera, publishing images, parameters and reconnect are left to the trainee.

[Repository](https://github.com/ZeroHour-Z/assignment3-ROS2) · C++ · license: not stated · last change 2026-09-24

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- `colcon` and `rosdep`
- Hikrobot MVS SDK for your system architecture, downloaded separately (version not stated)
- Hikrobot industrial camera to finish the task (model not stated)

## Build and run

1. Fork the repository on GitHub, clone your fork and enter its root folder. The root is already a colcon workspace.
2. Run `source /opt/ros/humble/setup.bash`. If rosdep was never initialized on this machine, run `sudo rosdep init` once.
3. Install dependencies: `rosdep update`, then `rosdep install --from-paths src --ignore-src -r -y --rosdistro humble`.
4. Build: `colcon build --symlink-install --packages-select hikrobot_camera`.
5. In a new terminal at the root, run `source /opt/ros/humble/setup.bash` and `source install/setup.bash`. For Zsh use the `.zsh` files.
6. Start: `ros2 launch hikrobot_camera camera.launch.py`. The unmodified node prints `Training scaffold only` and runs until Ctrl+C.
7. Optional: add `params_file:=/absolute/path/to/camera.yaml` to the launch command to use your own parameter file.
8. To do the assignment, install the MVS SDK, add it to the build, then start from the TODO in `camera_node.cpp`.

## Where things are

| Path | What is there |
|---|---|
| `docs/assignment.md` | Assignment requirements |
| `docs/ROS2Tutorial.md` | ROS 2 tutorial to read before starting |
| [`AGENTS.md`](https://github.com/ZeroHour-Z/assignment3-ROS2/blob/main/AGENTS.md) | Rules limiting what AI assistants may help with |
| `src/hikrobot_camera/src/camera_node.cpp` | Node source with the TODO where trainees start |
| `src/hikrobot_camera/include/hikrobot_camera/camera_node.hpp` | Node declaration |
| `src/hikrobot_camera/src/main.cpp` | Program entry point |
| `src/hikrobot_camera/launch/camera.launch.py` | Launch file, accepts `params_file` |
| `src/hikrobot_camera/config/camera.yaml` | Parameter file, currently only `use_sim_time` |
| `src/hikrobot_camera/CMakeLists.txt` | Build and install setup; MVS SDK not linked yet |
| `src/hikrobot_camera/cmake/` | Optional place for a module that finds the SDK |
| `src/hikrobot_camera/test/` | Optional place for tests |

## Good to know

- This is not a working camera driver. The starting code publishes no image topic, and the README says that is expected.
- The MVS SDK is not included or connected to the build. rosdep installs only ROS and system dependencies, so the SDK must be set up by hand.
- Camera parameters must be declared and implemented in code before they are added to `camera.yaml`.
- To use an existing ROS 2 workspace, copy only `src/hikrobot_camera` into its `src` folder.
- `AGENTS.md` lets trainees use AI to understand concepts and analyze problems, but they must write the core implementation themselves.
- The README's clone example enters `robomaster-camera-assignment`, but this repository is named `assignment3-ROS2`. Use the folder name your clone creates.
- The submission steps, which ask for a repository link by email, are for the original team's trainees. Replace them if you reuse the assignment.
- No license is stated, so ask the author before reusing or redistributing the material.
- This note is based on the README and file list. The assignment, tutorial and source files were not read; the README does not name the team or camera model.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
