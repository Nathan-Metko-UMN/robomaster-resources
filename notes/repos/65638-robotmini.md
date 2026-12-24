# robotmini: power rune detection, prediction and aiming in Gazebo (2027 contest mid-term)

<!-- source: https://github.com/65638/robotmini -->
<!-- section: vision/energy-rune -->
<!-- about: C++ power rune detection, pose solving, prediction and aiming for a ROS 2 Jazzy and Gazebo simulation, with 20 of 20 hits in one recorded run; model weights not included. -->

C++ vision node that finds power rune targets, solves their pose, predicts motion and commands a simulated gimbal to shoot. Written by GitHub user 65638 for the mid-term review of a 2027 student robot contest. All four simulation stages were completed in one recorded run; no real-robot firing is shown.

[Repository](https://github.com/65638/robotmini) · C# · 2027 · license: not stated · last change 2026-12-20

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Harmonic 8.15
- OpenCV 4.6
- ONNX Runtime 1.32.0 (CPU inference), not included
- `yolos.hpp` YOLO header, not included
- Three-class YOLO model `best.onnx` (inactive, active, hit), not included
- Simulator `tianze-dev/robomini_sim` at commit `7cb65610682e4e8ed74bf958864138d2b225c704`
- Python 3 for the shot-table export script

## Build and run

1. Create a `DEPS` folder outside the repository with `include/yolos/yolos.hpp`, `ort/include/onnxruntime_cxx_api.h`, `ort/lib/libonnxruntime.so*` and `best.onnx`. Set `REPO`, `DEPS`, `SIM` and `RUN` as in README section 3.
2. Get the simulator: `git clone https://github.com/tianze-dev/robomini_sim.git "$SIM"`, then `git -C "$SIM" checkout 7cb65610682e4e8ed74bf958864138d2b225c704`.
3. Build the simulator: `source /opt/ros/jazzy/setup.bash`, `bash "$SIM/scripts/build.sh"`, then `source "$SIM/ros2_ws/install/setup.bash"`.
4. Configure the vision node: run `cmake -S` on the `gazebo` folder inside the code folder (03) with `-B "$RUN/build" -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$DEPS;$DEPS/ort"`.
5. Compile it: `cmake --build "$RUN/build" -j4`.
6. Run `cd "$RUN"`, then `ros2 launch robomini_sim sim.launch.py gui:=true >sim.log 2>&1 &`. Wait until the arena has loaded.
7. Start vision: `./build/rune_gazebo "$DEPS/best.onnx" <path to classes.txt> &`. Watch the score with `ros2 topic echo /score --flow-style`.
8. After the four stages, stop both processes with `kill -INT`, then run `python3 <path to gazebo/export.py> "$RUN" "$RUN"` to export the per-shot table.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/65638/robotmini/blob/main/README.md) | Task checklist, stage scores, build and run commands (Chinese) |
| Folder 01 (videos and screenshots) | Gazebo run video, per-shot CSV, real-camera test video and screenshot, early Unity records |
| Folder 02 (technical document) | One Markdown document on algorithms, module structure, problems met and real-robot plans, plus an `images` folder |
| Folder 03: include/robomini/ | 10 header-only auto-aim files shared by the Gazebo and offline programs |
| Folder 03: include/robomini/vision.hpp | Detection and image input, including the live camera mode `InputMode::CAMERA` |
| Folder 03: include/robomini/pose.hpp, aim.hpp | Target pose solving and aiming angles |
| Folder 03: include/robomini/orbit.hpp, predictor.hpp | Orbit fitting and motion prediction |
| Folder 03: gazebo/ | ROS 2 node `node.cpp`, `solution.hpp`, `CMakeLists.txt` and `export.py` |
| Folder 03: autoaim_learn.cpp | Debug program for offline video or a real camera |
| Folder 03: classes.txt | Labels for the three YOLO classes |
| Folder 03: unity_legacy/ | Older Windows Unity test scripts and bridge, kept as a backup |

## Good to know

- The author reports 20 hits from 20 shots, 900 points and 0 penalty in one 35.10 s recorded run: 5 of 5 each on fixed targets, random fixed targets, constant-speed small rune and variable-speed big rune. No repeat-run statistics are given.
- Model weights and third-party libraries are not in the repository, and the README gives no download link or training steps for `best.onnx`. You need your own model with the same three classes.
- The node subscribes to `/camera/image_raw`, `/camera/camera_info` and `/gimbal_to_vision`. It publishes absolute angles and fire commands to `/vision_to_gimbal`.
- The README says the node does not read the referee's score, mode or target number, so aiming relies on the camera and gimbal feedback.
- The only real-hardware evidence listed is a separate camera test with a ChArUco board. Real-robot work appears as a future plan in the technical document.
- An earlier Windows Unity version hit 20 of 21 shots; big rune shot 18 grazed an obstruction and shot 19 made up for it. It needs `ROBOMINI_PROJECT`, `ROBOMINI_MODEL`, `ROBOMINI_PLAYER` and `UNITY_DOTNET_SDK` set.
- The README gives no steps for moving the code to a real robot. The Gazebo node is tied to the simulator's topics, so another robot would need its own interface.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- GitHub lists C# as the main language, but the auto-aim code described in the README is C++ headers and a ROS 2 node.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
