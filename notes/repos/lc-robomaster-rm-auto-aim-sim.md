# RM_auto_aim_sim: MuJoCo and ROS2 auto-aim simulator (team and season not stated)

<!-- source: https://github.com/LC-RoboMaster/RM_auto_aim_sim -->
<!-- section: autonomy/simulation -->
<!-- about: MuJoCo 3.3.7 and ROS2 Humble simulator for auto-aim code, with a two-axis gimbal, 120 FPS camera setting and 17 mm projectiles, but no armor plate target yet. -->

C++17 desktop simulator for testing auto-aim code without a robot. It models a two-axis gimbal with an RGB camera and 17 mm projectiles, and exchanges images, TF, angles and fire commands over ROS2. It is a first version: there is no spinning armor plate target yet.

[Repository](https://github.com/LC-RoboMaster/RM_auto_aim_sim) · C++ · license: Apache-2.0 · last change 2026-10-17

## What you need

- Ubuntu 22.04
- ROS2 Humble, with the message, tf2 and rqt-image-view packages listed in the README
- MuJoCo exactly 3.3.7, installed with pip
- Conda environment with Python 3.10 (the README's setup)
- build-essential, CMake, Ninja, colcon
- GLFW3, yaml-cpp and OpenGL development packages
- GPU able to render 640x480 at the requested 100 to 150 FPS; no minimum model is given
- Linux EGL driver, only for the optional offscreen render test

## Build and run

1. Install the apt packages from README section 1, then `conda create -n rm_auto_aim_sim python=3.10 -y`, `conda activate rm_auto_aim_sim` and `python -m pip install mujoco==3.3.7`.
2. In the repository root, with the Conda environment active, run `source /opt/ros/humble/setup.bash`, then `bash build.sh`. The script stops if a test fails.
3. Start it with `source install/setup.bash` and `ros2 launch rm_auto_aim_sim sim.launch.py`. Add `config:=/absolute/path/sim.yaml` to use your own configuration.
4. For manual control, set `Control mode` to `MANUAL` and `View` to `Gimbal` in the `Auto Aim` menu. WASD and E/Q move the base, arrow keys or right-drag aim, holding the left button fires, F switches camera.
5. For ROS2 control, select `AUTO (ROS2)` or set `initial_mode: "auto"`. Publish Float64 angles in radians to `/gimbal/target_pitch` and `/gimbal/target_yaw`, and a Bool to `/gimbal/fire`.
6. Try the demo with `ros2 run rm_auto_aim_sim auto_control_demo.py --fire`, and view the camera with `ros2 run rqt_image_view rqt_image_view`.
7. Check the real frame rate on your computer with `ros2 run rm_auto_aim_sim check_ros.py --seconds 10 --min-fps 100`.
8. To run without ROS2, use `bash build.sh --standalone`, then `bash run_standalone.sh`. This keeps manual control, the camera view and firing.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LC-RoboMaster/RM_auto_aim_sim/blob/main/README.md) | Setup, controls, ROS2 topic table, coordinate frames and limits (Chinese) |
| `src/rm_auto_aim_sim/config/sim.yaml` | All startup settings: scene path, topics, camera, firing and timeouts |
| `src/rm_auto_aim_sim/docs/ARCHITECTURE.md` | Architecture, threads and modules |
| `src/rm_auto_aim_sim/docs/MODELS.md` | How to convert a URDF and replace the models |
| `scenes/arena.xml` | MuJoCo arena model; path as written in the README, parent folder not stated |
| `scenes/gimbal.xml` | MuJoCo gimbal model; path as written in the README, parent folder not stated |
| `src/rm_auto_aim_sim/tests/run_render_test.py` | Optional offscreen camera render check |
| [`build.sh`](https://github.com/LC-RoboMaster/RM_auto_aim_sim/blob/main/build.sh) | Build script for the ROS2 version, or standalone with `--standalone` |
| [`run_standalone.sh`](https://github.com/LC-RoboMaster/RM_auto_aim_sim/blob/main/run_standalone.sh) | Starts the version without ROS2 |
| [`TEST_RESULTS.md`](https://github.com/LC-RoboMaster/RM_auto_aim_sim/blob/main/TEST_RESULTS.md) | What has been verified for this release |
| [`THIRD_PARTY.md`](https://github.com/LC-RoboMaster/RM_auto_aim_sim/blob/main/THIRD_PARTY.md) | Sources and changes for the MuJoCo viewer and lodepng code |

## Good to know

- No armor plate target or hit scoring exists yet. `/sim/projectile_hit` reports only each projectile's first contact as JSON, so you must add a target scene and hit logic to measure auto-aim accuracy.
- Default projectiles are 17 mm, 3.2 g, 22 m/s and 15 Hz. Gravity, contact and friction are simulated; air drag, projectile spin, spread and recoil are not.
- The gimbal is an ideal position servo limited to 8 rad/s, with pitch from -30 to 45 degrees and yaw within +/-pi. Motor current, torque and chassis contact are not modeled, so it cannot validate motor tuning.
- The camera defaults to 640x480 RGB8 at 120 FPS, with 100 and 150 also supported. These are requested rates. The README gives no measured ROS2 frame rate and asks users to run the check script on their own computer.
- A single `true` on `/gimbal/fire` keeps firing until `false`, a mode change or a reset. The default `fire_command_timeout: 0.0` means no timeout. A value such as 0.5 stops firing if your node disconnects, but you must then keep resending the command.
- Yaw commands do not take the shortest path across +/-pi. Targets beyond the limits are clamped, so an auto-aim node that wraps its yaw angle needs to handle this.
- The camera and muzzle are at different positions. Your code must correct for that offset and for projectile drop. Images use simulation time, so set `use_sim_time:=true` and look up TF with the image timestamp.
- Physics runs at 0.5 ms steps, or 11 mm of projectile travel per step at 22 m/s. Thin, fast targets may need a smaller step or swept collision detection.
- Licensed under Apache-2.0; see `THIRD_PARTY.md` for the bundled viewer and lodepng code. The viewer integration follows the project Spaaaace-yyj/RM_Dron_mujoco_sim.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
