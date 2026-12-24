# TARS_GO-Decision: two-robot behavior tree decision module, TARS-GO, RMUA 2022

<!-- source: https://github.com/Astrorix/TARS_GO-Decision -->
<!-- section: autonomy/ai-challenge -->
<!-- about: C++ behavior tree from TARS-GO that coordinates two autonomous robots in the RMUA 2022 AI Challenge, with a blackboard, pincer zones and an influence map for escapes. -->

C++ decision node from team TARS-GO for the RMUA 2022 AI Challenge. A behavior tree and blackboard coordinate two autonomous robots in chasing, pincer attacks, escaping, defending and resupply. It is only the decision part and needs the team's base, planning, localization and message packages, which are not included.

[Repository](https://github.com/Astrorix/TARS_GO-Decision) · C++ · TARS Go (Jilin University) · 2022 · license: MIT · last change 2022-10-07

## What you need

- Ubuntu 18.04
- Intel NUC class onboard computer (README says only "NUC")
- C++11 compiler and CMake
- Eigen3 and Protobuf (find modules are in `cmake_module/`)
- Companion nodes: `robot_base`, `robot_planning`, `robot_localization`, `robot_msgs`
- Enemy positions from the arena sentry cameras

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/README.md) | Design explanation in Chinese: behavior tree, pincer zones, influence map, learning part, file tree |
| [`DarkNights.cpp`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/DarkNights.cpp) | Main function of the decision node |
| [`behavior_tree/`](https://github.com/Astrorix/TARS_GO-Decision/tree/main/behavior_tree) | Behavior tree headers: node, state and tree |
| [`aurora/`](https://github.com/Astrorix/TARS_GO-Decision/tree/main/aurora) | One header per behavior: chase, escape, defend, search, shoot, resupply and others |
| [`aurora/hunt_master_behavior.h`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/aurora/hunt_master_behavior.h) | Pincer attack, lead robot; the partner's side is in `hunt_slave_behavior.h` |
| [`blackboard/blackboard.h`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/blackboard/blackboard.h) | Blackboard that collects robot, arena and sentry-camera data |
| [`blackboard/EscapeGrid.h`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/blackboard/EscapeGrid.h) | Influence map for choosing escape positions; `GridVIew.py` visualizes it |
| [`executor/`](https://github.com/Astrorix/TARS_GO-Decision/tree/main/executor) | Chassis and gimbal executors |
| [`config/`](https://github.com/Astrorix/TARS_GO-Decision/tree/main/config) | Decision settings, buff positions and topic names (YAML and prototxt) |
| [`proto/decision.proto`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/proto/decision.proto) | Protobuf definition, with generated C++ files beside it |
| [`behavior_test.cpp`](https://github.com/Astrorix/TARS_GO-Decision/blob/main/behavior_test.cpp) | Behavior test program |

## Good to know

- The README gives no build or launch commands. It states only Ubuntu 18.04, C++11 and CMake, and that four companion nodes must run with it. Its file tree names the package `roborts_decision`.
- Pincer zones start at the map center (4.04, 2.24) and two buff zones, (4.04, 0.8) and (4.04, 3.6). When the sentry cameras place an enemy inside a zone, the pincer attack gets higher priority. A different arena needs new points.
- Initial pincer zone weights: enemy distance 0.5714, obstacles 0.2857, enemy ammo 0.1071, enemy HP 0.0357. Point weights are then adjusted during a match by pincer success rate, with recent attempts counting more.
- Escape weights: obstacles 0.6961, enemy distance 0.1551, enemy HP 0.0919, enemy ammo 0.0569. They come from an analytic hierarchy process with a consistency ratio of 0.0965.
- The influence map adds three layers: past experience loaded from a local file, known arena features (buff and debuff zones, dead corners), and live HP and ammo of both sides.
- For the 2022 critical-hit rule, both robots fire single shots until each reaches its pincer position, then synchronize over their link and switch to three-round bursts.
- The README describes A3C training combined with part of a DQN convolutional network and claims good convergence after 1000 steps, but the file list shows no training code or model files.
- Merging the learned model with the tree, pruning the tree, and joint two-robot path planning are listed as future work. No match results or pincer success rates are given.
- MIT license. The repository was created and last changed on 2022-10-07, so it shows no later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
