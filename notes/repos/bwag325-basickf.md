# rm_kf_sim (basicKF): auto-aim target motion simulator and Kalman filter tuning lab

<!-- source: https://github.com/BWAG325/basicKF -->
<!-- section: vision/prediction-ballistics -->
<!-- about: C++20 simulator of enemy robot motion and noisy armor plate detections, with 29 scenarios and a web page for tuning auto-aim Kalman filters; the web runner needs a folder not included. -->

PC-side C++20 simulator that generates 3D enemy robot motion, simulates noisy armor plate detections, and scores tracking filters for auto-aim. It includes a web page for live tuning and scripts for offline comparison plots. Published by GitHub user BWAG325; team and season are not stated.

[Repository](https://github.com/BWAG325/basicKF) · C++ · license: not stated · last change 2026-12-18

## What you need

- C++20 compiler
- CMake 3.22 or newer
- Eigen3
- yaml-cpp
- OpenCV
- Python 3 for the web server and plot scripts
- A sibling folder `../auto_aim_` for `imm_sim_runner` (not in this repository)

## Build and run

1. Install the libraries and place the `auto_aim_` project next to this repository; `imm_sim_runner` depends on it.
2. Build: `cmake -S . -B build && cmake --build build -j4`
3. Run the simulator contract test: `ctest --test-dir build --output-on-failure`
4. Start the tuning page: `./run_viz.sh` (options `--port 8765`, `--no-browser`), then open `http://127.0.0.1:8765`.
5. Choose or draw a scenario, move the filter sliders, then paste the generated `ekf` / `imm` YAML into `auto_aim_/configs/*.yaml`.
6. Score one scenario as JSON: `./build/imm_sim_runner --sim configs/sim/rm_shuttle_spin.yaml --sensor_mode pnp`
7. Compare filter models offline: `./build/kf_compare -c=configs/kf/shuttle_spin.yaml` (writes CSV and metadata JSON).
8. Plot the comparison: `python3 viz/plots/compare.py configs/kf/shuttle_spin.yaml`, or use `viz/plots/compare_all.py`.

## Where things are

| Path | What is there |
|---|---|
| `include/sim/` | Simulator core headers: chassis dynamics, PnP projection, noise, YAML configuration |
| [`src/`](https://github.com/BWAG325/basicKF/tree/main/src) | Simulator implementation, built as the static library `sim_core` |
| `include/kf/` | Filters for offline comparison: CV, CA, YPD, IMM, Fusion |
| `apps/imm_sim_runner.cpp` | Combined simulation and filter evaluation; outputs time-series metrics as JSON for the web page |
| `apps/kf_compare.cpp` | Offline comparison of several filter models |
| `apps/sim_demo.cpp` | Example of stepping the simulator and exporting a trajectory to CSV; `apps/` also holds robustness, lead time and RTS evaluation tools |
| `configs/sim/` | 29 motion scenarios in YAML, including the `rm_omni_*.yaml` sudden start and stop cases |
| `configs/kf/` | YAML settings for filter comparisons |
| `viz/server.py` | Python HTTP server that builds `imm_sim_runner` when needed and serves the API |
| `viz/static/` | Web page source: `index.html`, `style.css`, `app.js` |
| `viz/plots/` | Offline plotting scripts |
| [`tests/`](https://github.com/BWAG325/basicKF/tree/main/tests) | Simulator contract test `sim_contract_test` |

## Good to know

- The web page relies on `imm_sim_runner`, which needs the missing `auto_aim_` folder. The README gives no link to it and does not say whether the other programs build without it.
- Two chassis models: body-frame motion set by acceleration, jerk and angular rate, and omnidirectional world-frame motion with sudden starts and stops. Spinning can be added to either through `spin_rate`.
- Waypoint paths can use trapezoid speed profiles, cubic splines, or `profile` mode, where you set speed or acceleration on some segments and the rest are fitted automatically. Paths run once, back and forth, or in a loop.
- Sensor modes include 3D Gaussian observations and a four-corner armor plate projection at 15 degrees tilt, solved with `SOLVEPNP_IPPE` and refined by a yaw search on a 1 degree grid.
- Noise covers time-correlated error (AR(1)/OU at two time scales), Student-t heavy tails, light bar glow drift and occasional single light bar outliers. Observation timing can include jitter and dropped frames.
- The web page has a preset for a two-model CV plus Singer-CA filter. Its path editor saves scenarios as `rm_custom_*.yaml`. Charts show the top-down path, position and lead prediction, speed fit, lead error, acceleration response and model probability.
- The README reports no accuracy figures, no recommended filter, and no comparison of the noise model with real camera data.
- No license is stated, and the README does not cover reuse terms.
- The README gives no Python version or package list and names no operating system. The start script is a shell script, so Windows users will need a Unix-like shell.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
