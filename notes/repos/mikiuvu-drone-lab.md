# Drone Lab: drone positioning test bench with Gazebo/PX4 multi-drone simulation

<!-- source: https://github.com/mikiuvu/drone-lab -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Desktop workbench for RoboMaster drone positioning and vision on DM-FC01 and LicheeRV Nano, with offline studies and Gazebo/PX4 multi-drone simulation. -->

A desktop workbench for RoboMaster drone algorithms, by GitHub user mikiuvu (team not stated). It covers debugging on real hardware, offline algorithm studies, and multi-drone physics simulation in Gazebo with PX4. The README gives no flight results or completion status.

[Repository](https://github.com/mikiuvu/drone-lab) · C++ · license: not stated · last change 2026-12-19

## What you need

- DM-FC01 (the README reads flight controller attitude directly)
- LicheeRV Nano board; the GUI pairs with it and deploys the beacon program to it
- ToF distance sensors: the onboard code accepts 0 to N; the simulation uses 3
- Optical-flow velocity sensor (simulation uses a ready-made flow velocity interface)
- Camera for AprilTag and NPU vision debugging (implied, not listed in the README); model not stated
- Python for the desktop GUI; packages in `requirements.txt` and `requirements-lock.txt`, version not stated in the README
- CMake and a C++ compiler for the onboard, Nano and simulation code
- Gazebo and PX4 for simulation; versions not stated in the README

## Build and run

1. Start the desktop GUI. The README uses a Windows shortcut that is not in the top-level file list; `start_lab.pyw` or the entry `app/main.py` are the likely alternatives.
2. On first use, open tab 5 ("Start here") in the GUI.
3. For real hardware, use the device and network page to find the Nano on the LAN, pair it, deploy the beacon program, set up Wi-Fi and check peripherals.
4. Use the real-drone debugging page for 2D field positioning, NPU vision and AprilTag debugging, flight controller attitude and log replay.
5. For offline studies, the entry is `scripts/run_research.py`, which leads to `research/runner.py`.
6. For simulation, choose field, number of drones and mission on the multi-drone page. The code entry is `simulation/launch_linux.py`.
7. To work on the code, open the whole folder in VS Code and pick the Drone Lab graphical workbench run configuration.
8. C++ builds start from the `CMakeLists.txt` in `onboard/`, `nano/`, `simulation/companion/` and `simulation/gazebo/`. Exact build commands are not given.

## Where things are

| Path | What is there |
|---|---|
| `docs/code-reading.html` | Source reading guide: modules, data flow, coordinate frames, filter variables. The README says to read it first |
| `app/main.py` | Desktop GUI entry; leads to `app/onboard_panel.py` for real hardware |
| `onboard/main.cpp` | Onboard positioning and vision program for the real drone |
| [`nano/`](https://github.com/mikiuvu/drone-lab/tree/main/nano) | C++ code for the LicheeRV Nano with its own CMake build |
| `research/runner.py` | Offline models: compute load, time misalignment, failure recovery state machine |
| `simulation/launch_linux.py` | Gazebo/PX4 simulation launcher |
| `simulation/companion/include/companion/types.hpp` | Data types, state variables and units |
| `simulation/companion/src/estimator.cpp` | Prediction and ToF/optical-flow fusion |
| `simulation/companion/src/team_mission.cpp` | Mission phases, contact rounds and joint return |
| `simulation/docs/team-mission.html` | Simulation guide: field, takeoff points, four-drone quick mission, visualization |
| `simulation/docs/sensor-interfaces.html` | Optical-flow and drone fleet configuration |
| [`tests/`](https://github.com/mikiuvu/drone-lab/tree/main/tests) | Tests; more are in `onboard/tests/` and `simulation/tests/` |

## Good to know

- No license is stated for the project. Third-party source and licenses are said to be in `vendor/`, which is not in the top-level file list.
- The README gives no install steps, build commands, wiring, operating system versions or Gazebo/PX4 versions.
- In simulation, height comes directly from the simulator, not from a simulated height sensor or an estimate.
- Simulation and onboard code have different sensor setups: 3 ToF sensors plus a flow velocity interface in simulation, 0 to N ToF sensors onboard.
- No positioning accuracy, flight test or competition results are given in the README.
- The GUI plots trajectory, speed and error for simulated flights, with synchronized replay.
- Generated simulation models should be changed through their generator scripts, not by hand. Run configuration and logs are kept in `simulation/runtime/`.
- Download sources and SHA256 checksums for third-party files are recorded in `docs/archive/download-results.json`.
- The project is recent: created 2026-10-23, last changed 2026-12-19, with 0 stars. The README and GitHub description are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
