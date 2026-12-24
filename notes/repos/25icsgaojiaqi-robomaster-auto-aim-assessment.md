# robomaster-auto-aim-assessment: ROS 2 auto-aim node for the RoboMaster Aim Lab simulator

<!-- source: https://github.com/25icsgaojiaqi/robomaster-auto-aim-assessment -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Jazzy C++ auto-aim node for the RoboMaster Aim Lab simulator, with 18 of 18 simulated kills reported using an ideal gimbal and no real-robot tests. -->

A ROS 2 Jazzy C++ package that tracks, leads and fires at a simulated robot from armor plate corner points and gimbal feedback. It was made for a second-round assessment; team not named. Tested only in simulation with an ideal gimbal. The README says OpenAI Codex did most of the code, tests and documentation.

[Repository](https://github.com/25icsgaojiaqi/robomaster-auto-aim-assessment) · Python · license: not stated · last change 2026-11-21

## What you need

- Ubuntu 24.04 (tested under WSL 2 on Windows)
- ROS 2 Jazzy
- C++17 compiler and Eigen3 (`libeigen3-dev`)
- Python 3 with PyYAML; NumPy only for the trajectory analysis scripts
- RoboMaster Aim Lab simulator, `Supzj9998/rm_aim_sim_training`, commit `b4306d224d88924fe9a9b6cf8f09fd0f0ad87d0d`
- Godot engine and the `rm_aim_sim_bridge` ROS package, both set up through the simulator repository
- No trained model or deep learning library for the C++ node

## Build and run

1. Clone `https://github.com/Supzj9998/rm_aim_sim_training.git` to `$HOME/rm_aim_sim_training` and check out commit `b4306d224d88924fe9a9b6cf8f09fd0f0ad87d0d`.
2. Follow that repository's instructions to get Godot, import assets and build the bridge. `ros2_ws/install/setup.bash` and `.tools/godot` must exist there.
3. Clone this repository, enter it, and run `sudo apt install libeigen3-dev python3-yaml`.
4. In the same terminal: `export SIM_ROOT="$HOME/rm_aim_sim_training"` and `export TASK_BUILD_ROOT="$HOME/aim_assessment_build"`.
5. Build and run the C++ math tests: `bash tools/build.sh`.
6. Start simulator, bridge and node together: `bash tools/demo.sh --scenario combined6 --duration 8`. Omit `--duration` to keep the window open; add `--config /absolute/path/file.cfg` for another target setup.
7. Benchmark all six scenarios: `bash tools/benchmark.sh --graphical --rounds 3 --duration 8 --params-file src/student_auto_aim/config/default.yaml`. Drop `--graphical` to run without a window.
8. Node only: start the simulator and bridge, source the ROS, bridge and `$TASK_BUILD_ROOT/install` setup files, then run `ros2 launch student_auto_aim aim.launch.py` in the same ROS domain.

## Where things are

| Path | What is there |
|---|---|
| `src/student_auto_aim/src/aim_node.cpp` | The ROS 2 auto-aim node |
| `src/student_auto_aim/include/student_auto_aim/ballistics.hpp` | Header for the trajectory solution |
| `src/student_auto_aim/include/student_auto_aim/motion.hpp` | Header for target motion estimation |
| `src/student_auto_aim/config/default.yaml` | Default parameters, read once at startup |
| `src/student_auto_aim/launch/aim.launch.py` | Launch file for the node |
| [`tools/`](https://github.com/25icsgaojiaqi/robomaster-auto-aim-assessment/tree/codex/assessment-submission/tools) | Build, demo, benchmark, summary and diagnostic scripts |
| [`RESULTS.md`](https://github.com/25icsgaojiaqi/robomaster-auto-aim-assessment/blob/codex/assessment-submission/RESULTS.md) | Full score report: every round, lowest hit rates, longest kill times |
| `results/25_release_gui/` | Final graphical batch: JSON, CSV and metadata with source hashes |
| `results/26_release_headless/` | Final batch run without a window |
| `verification/status.json` | Record of the math, tool, ROS interface and launch checks |
| `docs/RELEASE_PROVENANCE.md` | Where the published files came from, with original package hashes |
| [`release-artifacts/`](https://github.com/25icsgaojiaqi/robomaster-auto-aim-assessment/tree/codex/assessment-submission/release-artifacts) | Original v0.2.0 delivery ZIP |

## Good to know

- Reported graphical result: 18 of 18 kills, 3 rounds per scenario. Mean hit rate was 100% for fixed targets at 4, 6 and 10 m and spinning at 6 m, 90.00% for translating and 94.91% for combined motion. Mean kill times were 2.520 to 2.957 simulated s.
- The run without a window also killed 18 of 18, but the mean hit rate on the translating target fell to 84.55%.
- Test presets: 350 HP target, 20 HP per hit, 23 m/s muzzle speed, 10 Hz, 15 ms firing delay. Moving targets used 1.5 m/s, 3 m/s² and 4 rad/s at 6 m. The assessor's official motion settings were not available.
- There is no camera detector here: the input is armor corner points. A real robot needs its own detector and must supply matching corner, gimbal and firing data.
- The `ideal_tracking` option assumes a perfect gimbal. The README says results do not carry over to a servo gimbal or real robot, which would need separate testing.
- Method: fits center velocity and acceleration, estimates spin radius and rate from plate geometry, then iterates target position against projectile flight time. Drop from gravity and muzzle offset are included.
- Fire is held until gimbal feedback confirms the aim. It also stops on stale messages, no target or lost tracking. Hits are guessed from brief plate disappearances, so missed observations can cause extra shots or waiting.
- `required_hits` defaults to 18, from 350 HP at 20 HP per hit. Change it if target health or damage differs. Default script paths point to the author's PC, so set `SIM_ROOT` and `TASK_BUILD_ROOT`.
- No license is stated, so reuse terms are unknown. The graphical launcher selects D3D12/NVIDIA rendering for the author's WSLg computer; the README does not say how it behaves on other graphics hardware.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
