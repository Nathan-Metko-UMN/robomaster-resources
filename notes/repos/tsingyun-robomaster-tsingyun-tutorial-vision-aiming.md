# TsingYun Vision Aiming Tutorial: auto-aim training homework with a Unity simulator, 2027

<!-- source: https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming -->
<!-- section: learning/vision-courses -->
<!-- about: TsingYun's 2027 auto-aim homework: ArUco calibration, target detection with PnP, and a C++ EKF tracker, tested in a prebuilt Unity simulator. -->

Homework repository from the TsingYun team for training new vision group members in auto-aim. Students fill in code for camera calibration, target detection and tracking, then test it against a simplified Unity shooting simulator. It is a course, not robot code.

[Repository](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming) · ASP.NET · TsingYun · 2027 · license: MIT · last change 2026-05-18

## What you need

- Windows, Linux or macOS computer
- `uv` for Python dependencies
- CMake with `ctest`
- Windows: Ninja generator
- Linux: `build-essential`
- Unity simulator, supplied prebuilt for all three systems

## Build and run

1. Install the tools. Windows: `uv`, CMake and Ninja (README gives `winget` commands for the last two). macOS: `brew install uv cmake`. Linux: `uv` install script, then `sudo apt install -y cmake build-essential`.
2. Install Python packages: `uv sync --extra vision --extra train --extra dev`
3. Build the C++ part on Windows: `cmake -S . -B build/hw-ninja -G Ninja -DHW_BUILD_TESTS=ON`, then `cmake --build build/hw-ninja`
4. Build the C++ part on macOS or Linux: `cmake -S . -B build/hw -DHW_BUILD_TESTS=ON`, then `cmake --build build/hw`
5. Complete the code in the three folders under `tasks/`, then run `uv run pytest`. Add `--run-task2-training` to include the real MNIST training test, which is skipped by default.
6. Start the simulator: `simulator/Windows/AutoAim.exe`, `simulator/Linux/AutoAim.x86_64` or `simulator/MacOS.app`. On Linux and macOS, `chmod +x` the executable first.
7. Start the client: `uv run python simulator/runner.py`. Add `--seed 12345` for a repeatable run.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/blob/main/README.md) | Setup, workflow and homework rules, in Chinese |
| `tasks/task1-aruco` | Camera calibration and ArUco pose estimation; independent of the final shooting task |
| `tasks/task2-detector` | Target detection and PnP |
| `tasks/task3-tracker` | C++ EKF tracker in the OpenCV camera frame, with hit-point prediction for a fixed delay |
| `docs/simulator_protocol.md` | Socket protocol between the simulator and the aiming client |
| [`simulator/`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/tree/main/simulator) | Prebuilt simulator executables and `runner.py`, which starts the client |
| [`simulator_client/`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/tree/main/simulator_client) | Not described in the README; by its name, client-side code for the simulator |
| [`tests/`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/tree/main/tests) | Test folder; the README runs tests with `uv run pytest` |
| [`CMakeLists.txt`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/blob/main/CMakeLists.txt) | Top-level C++ build file |
| [`pyproject.toml`](https://github.com/TsingYun-RoboMaster/TsingYun_Tutorial_Vision-Aiming/blob/main/pyproject.toml) | Python project file |

## Good to know

- The code is deliberately incomplete. Students fill in marked sections guided by detailed pseudocode and comments, so it will not work as an auto-aim system as cloned.
- Targets are boards with MNIST digits that appear at random and move in translation only. The README does not mention armor plates, spinning robots or the power rune.
- The simulator sends image frames to the client over a socket and receives aiming commands back. The README describes no real camera, gimbal or embedded controller connection.
- `pytest` makes sure the Task 3 C++ targets are built before testing.
- The README gives no required Python, OpenCV, CMake or Unity versions. Check `pyproject.toml`, `uv.lock` and `CMakeLists.txt`.
- The README gives no accuracy or hit-rate results and does not mention a reference solution.
- The pull request and student ID submission steps are for TsingYun trainees. Another team can work in its own fork.
- The authors advise against having an LLM write the answers, and say homework scores are not used to select members.
- MIT license. Created 2026-05-08, last changed 2026-05-18.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
