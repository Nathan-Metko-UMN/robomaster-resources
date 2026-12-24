# NMPC_IN_RMTT: nonlinear MPC waypoint flight for the RoboMaster TT drone

<!-- source: https://github.com/Jasonzzhu0514/NMPC_IN_RMTT -->
<!-- section: s1-ep/projects -->
<!-- about: Python workspace that flies a RoboMaster TT drone through XYZ waypoints with nonlinear MPC and VRPN positioning, including identification flights and model fitting. -->

Python workspace that flies a RoboMaster TT (RMTT) drone through XYZ waypoints with nonlinear MPC, sending stick commands through the RoboMaster SDK. It also runs identification flights and fits the velocity model. By GitHub user Jasonzzhu0514; no team is named and no flight results are given.

[Repository](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT) · Python · license: not stated · last change 2026-06-17

## What you need

- RoboMaster TT (RMTT) drone
- VRPN server that supplies the drone pose; the positioning hardware is not named
- Computer with Python 3 (exact version and operating system not stated)
- RoboMaster SDK for Python
- Python packages in `requirements.txt`
- VRPN development library, to build the native helper
- Wi-Fi router that both the drone and the computer can join

## Build and run

1. Run `python3 scripts/setup_workspace.py`. It installs dependencies, creates `config/rmtt.local.json` and runs offline checks without contacting the drone.
2. Fill in the Wi-Fi, `drone.ap_local_ip` and `vrpn` fields in `config/rmtt.local.json`, then build the VRPN helper with `./build_vrpn_helper.sh`.
3. Join the drone's own hotspot and run `python3 scripts/wifi_test.py`. Move the computer to the router network, run `python3 scripts/scan_ip.py`, and save the result as `drone.ip`.
4. Check pose, link and battery: `python3 -m rmtt_control.preflight_check --check-vrpn-helper --check-vrpn`, then the same module with `--check-drone --min-battery 30`.
5. Dry-run a route without the drone: `python3 -m rmtt_control.xyzway_nmpc --source static --controller mission --waypoints waypoints/line-guide-diagonal-3d.json --max-waypoint-sec 2 --log-csv xyzway_dryrun.csv`
6. Identification flight: run `python3 -m rmtt_control.identify_pipeline` with the full README options. `--pass-count 2` records training and validation data; `--fit` updates the model.
7. Check the fit: `python3 -m rmtt_control.model_quality --model models/rmtt_velocity_model.json --fail-on-bootstrap --require-validation --min-samples 30 --min-r2 0.2 --max-nrmse 0.8`
8. Waypoint flight: run `python3 -m rmtt_control.xyzway_nmpc` with the README stage 3 options, including `--source vrpn --require-real-model --send --confirm-risk --takeoff --land`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/blob/master/README.md) | Full procedure in Chinese, with every command |
| [`config/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/config) | Configuration template `rmtt.example.json`; the local copy is ignored by git |
| [`rmtt_control/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/rmtt_control) | Preflight checks, VRPN input, identification, model fitting, NMPC and XYZ missions |
| [`nmpc/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/nmpc) | Local NMPC control core |
| [`rmtt/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/rmtt) | Drone connection, Wi-Fi setup, IP lookup, battery, takeoff and landing |
| [`models/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/models) | Velocity model `rmtt_velocity_model.json`; the default is a bootstrap model |
| [`waypoints/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/waypoints) | Route files, including `line-guide-diagonal-3d.json` |
| [`scripts/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/scripts) | Small tools: workspace setup, Wi-Fi setup, IP scan, battery, takeoff and landing test |
| [`native/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/native) | Source of the native VRPN helper |
| [`tests/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/tests) | Offline tests and audits |
| [`simulation/`](https://github.com/Jasonzzhu0514/NMPC_IN_RMTT/tree/master/simulation) | Listed in the repository but not described in the README |

## Good to know

- Position comes only from VRPN. The drone's own position data and ROS topics are not used, so waypoint flight needs an external positioning system.
- The supplied model is a bootstrap model, suitable only for dry runs and link checks. Run identification and pass the quality check before a real waypoint flight.
- Stick commands are sent only with `--send --confirm-risk`. They use `flight.rc(a,b,c,d)` with a range of -100 to 100; takeoff and landing use the SDK functions.
- Identification excites pitch, roll, throttle and yaw. The step protocol takes about 12 s per axis per pass, about 96 s for two passes, and the README expects 3 to 5 minutes in total.
- Example safety limits are `--field-limit 1.5`, `--z-min 0.25` and `--z-max 2.0`. The supplied route reaches 1.1 m horizontally and 1.5 m in height.
- Fly identification and waypoints as two separate flights. The README advises against the combined `rmtt_nmpc_workflow` command, which hands over in the air.
- Custom routes are JSON, either a list or an object with `waypoints`. Each point has `x`, `y`, `z`, `yaw_deg` and `hold_sec`.
- The README gives no tracking error, flight logs or NMPC tuning guidance, and does not name the solver.
- No license is stated. The repository was created on 2026-06-16 and last changed on 2026-06-17.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
