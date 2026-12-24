# RoboMaster Aim Lab: closed-loop auto-aim training simulator (Godot + ROS 2)

<!-- source: https://github.com/dengzhihang520/rm_aim_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Godot simulator with a C++ ROS 2 bridge for practicing auto-aim: it sends 3D armor corners and takes aim angles and fire permission, without air drag or shot spread. -->

Desktop simulator for practicing auto-aim code without a robot. Godot handles the scene, gimbal, trajectory and hit detection; a C++ ROS 2 bridge publishes visible armor corners in 3D and accepts aim angles and fire permission. Trainees write the aiming node. Team not stated.

[Repository](https://github.com/dengzhihang520/rm_aim_sim) · GDScript · license: MIT · last change 2026-11-25

## What you need

- Ubuntu 24.04 on Linux x86_64 (tested setup)
- ROS 2 Jazzy (Humble not yet tested)
- Godot 4.7.2, fetched by the repository's setup script
- Git, C++17 compiler, CMake, colcon, rosdep
- Python 3 for the engine download and maintenance tools
- Desktop session with an OpenGL driver, unless run headless
- Simulator and bridge on the same computer under the same user

## Build and run

1. Clone the repository, then run `python3 tools/setup_godot.py` in its root to download the pinned Godot version.
2. Import assets: `./run.sh --sim-only --headless --editor --import --quit`
3. Install tools: `sudo apt install build-essential cmake python3-colcon-common-extensions python3-rosdep`, then `source /opt/ros/jazzy/setup.bash`. Run `sudo rosdep init` if never done.
4. Install dependencies: `rosdep update`, then `rosdep install --from-paths ros2_ws/src --ignore-src --rosdistro jazzy -r -y`
5. Build the bridge: `cd ros2_ws`, `colcon build --packages-select rm_aim_sim_bridge`, `cd ..`
6. Start simulator and bridge with `./run.sh`. Add `--headless` for no window, or `--config=res://configs/combined.cfg` for a moving, spinning target.
7. In a second terminal, source ROS and `ros2_ws/install/setup.bash`, then build your own package, which must depend on `rm_aim_sim_bridge`.
8. Source your workspace and start your node with `--ros-args -p use_sim_time:=true`. Test a fixed angle without firing first.

## Where things are

| Path | What is there |
|---|---|
| `docs/student_guide.md` | Interface guide: message fields, coordinate conventions, sessions, scoring, C++ command example |
| [`run.sh`](https://github.com/dengzhihang520/rm_aim_sim/blob/main/run.sh) | Launcher for simulator plus bridge; `--sim-only` as first argument skips ROS |
| [`configs/`](https://github.com/dengzhihang520/rm_aim_sim/tree/main/configs) | Scenario presets: default, ideal gimbal, translation, spinning, combined |
| `ros2_ws/src/rm_aim_sim_bridge/msg/` | ROS 2 message definitions for armor corners, gimbal state, telemetry and aim command |
| `ros2_ws/src/rm_aim_sim_bridge/src/bridge_node.cpp` | C++ bridge node source |
| `scripts/simulation.gd` | Simulation script in GDScript |
| `scripts/settings.gd` | Settings script |
| [`tests/`](https://github.com/dengzhihang520/rm_aim_sim/tree/main/tests) | Godot tests, UI smoke test and `integration.py` shared-memory loop check |
| `tools/setup_godot.py` | Downloads the pinned Godot engine |

## Good to know

- No air drag, shot spread, full occlusion or motion of your own chassis is modeled. The README says hit rate checks algorithms and interfaces and does not equal hit rate on a real robot.
- The gimbal will not track or fire by itself. Your node must supply target selection, gravity compensation, fire timing and, for moving targets, motion prediction.
- Your node reads `/aim_sim/armors`, `/aim_sim/gimbal` and `/aim_sim/telemetry`, and publishes `/aim_sim/command`. Commands must keep updating with `enable=true` and a correct `session_id`.
- The armor topic gives 3D corners in the odom frame, so the documented exercise starts after detection and pose estimation. Headless mode renders no camera images.
- Defaults are easy: stationary target, 10 Hz fire rate and an ideal gimbal that reaches commands instantly. For servo response, turn the ideal gimbal off in the UI or set `ideal=false` under `[gimbal]`.
- Armor size, height offsets and hit area are hidden from the UI but can be set in a Godot ConfigFile scenario. Omitted fields inherit defaults.
- Run only one simulator and bridge per channel. An old instance or another control client can cause startup failure.
- After changing a `.msg` file, rebuild both the bridge and every package that uses the messages.
- Original work is MIT licensed. Armor stickers come from LabelMaster (`tff345/label-robomaster`), also MIT, with its license file included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
