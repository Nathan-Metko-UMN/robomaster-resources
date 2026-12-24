# MAS S1 System: closed-loop multi-robot lab framework for RoboMaster S1 with OptiTrack

<!-- source: https://github.com/qiubinquan/MAS-public -->
<!-- section: s1-ep/projects -->
<!-- about: Python 3.11 lab framework that controls several RoboMaster S1 robots in closed loop from OptiTrack poses, with three controllers, safety stops, CSV logging and mock tests. -->

Python framework that reads robot poses from OptiTrack motion capture, runs a controller, and sends velocity commands to several RoboMaster S1 robots. It is a lab tool for testing multi-agent control, not competition robot firmware. The README describes a complete runnable system; no team is named.

[Repository](https://github.com/qiubinquan/MAS-public) · Python · license: not stated · last change 2026-05-21

## What you need

- RoboMaster S1 robots on the same local network as the computer
- OptiTrack cameras with Motive software, wired network recommended
- Windows computer (tested on Windows 11)
- Python 3.11 (tested on 3.11.9)
- NatNet SDK Python client files, downloaded separately from OptiTrack
- Python packages in `requirements.txt`, including the RoboMaster hardware dependencies
- A physical emergency-stop method
- No robots or cameras needed for the mock closed-loop check

## Build and run

1. Clone the repository. The README's clone command points to `qiubinquan/MAS`, not `MAS-public`, so use the link of this repository. Run all commands from the project root in PowerShell.
2. Create the environment: `python -m venv .venv`, `.\.venv\Scripts\Activate`, `pip install -r requirements.txt`.
3. Check the install: `python -m pytest -q`, `python -m ruff check .`, `python -m pip check`.
4. Copy all `.py` files from `NatNetSDK\Samples\PythonClient` to `third_party\natnet_client`. `NatNetClient.py`, `DataDescriptions.py` and `MoCapData.py` are required.
5. Test without hardware in three terminals: `python apps/manual_tests/mock_optitrack.py`, `python apps/run_controller.py`, `python apps/manual_tests/mock_robot.py`.
6. For real robots, set serial numbers and rigid bodies in `configs/robots.yaml`, IPs in `configs/optitrack.yaml`, limits and bounds in `configs/system.yaml`, and the controller type in `configs/controller.yaml`.
7. Start the modules in this order, one terminal each: `python apps/run_optitrack.py`, `python apps/run_robot_comm.py`, `python apps/run_controller.py`. Once that works, use `python apps/run_supervisor.py` to start all enabled modules.
8. Check and plot a recorded run: `python apps/check_experiment.py data/experiments/<experiment_dir>` and `python apps/plot_experiment.py data/experiments/<experiment_dir>`.

## Where things are

| Path | What is there |
|---|---|
| `docs/usage_and_debug.md` | Startup modes, safety switches, recording, plotting and debugging |
| `docs/config_description.md` | Guide to the configuration files |
| `docs/hardware_setup.md` | Hardware setup checklist |
| [`configs/`](https://github.com/qiubinquan/MAS-public/tree/main/configs) | YAML settings for system limits, robots, OptiTrack, supervisor and logging |
| `configs/controllers/` | Parameters for the manual, point and cvt controllers |
| [`apps/`](https://github.com/qiubinquan/MAS-public/tree/main/apps) | Start scripts for each module and the supervisor, plus check and plot tools |
| `apps/manual_tests/` | Manual debug scripts, including mock OptiTrack and mock robot |
| `src/controller/` | Controllers, recording, plotting and boundary logic |
| `src/robot/` | RoboMaster adapter and command handling |
| `src/optitrack/` | Conversion of NatNet data to the shared WorldState message |
| `src/messaging/` | Messaging abstraction and ZeroMQ backend |
| [`third_party/`](https://github.com/qiubinquan/MAS-public/tree/main/third_party) | Holds `natnet_client`, the target folder for the NatNet Python files |

## Good to know

- OptiTrack, robot and controller run as separate processes that exchange typed JSON messages over ZeroMQ.
- Three controllers exist: `manual`, `point` and `cvt`. The default selection is `manual` with `robot_mode: free`.
- Robots are stopped by a watchdog, on shutdown, when tracking is lost and at world bounds. The README warns that `Ctrl+C` does not replace a physical emergency stop.
- `manual` mode can send commands without OptiTrack data. Boundary checks only work if OptiTrack is running and the controller receives `WorldState`.
- When modules are started by hand, the robot and OptiTrack processes keep running after the controller finishes. The supervisor manages startup and shutdown together.
- With `recording.enable: true`, each run saves CSV files for poses, commands and status, plus a copy of the configs. Plots go in a `plots/` subfolder.
- Optional functions include tracking validation, velocity estimation, a Z-up coordinate transform, state smoothing, gimbal yaw-follow and pitch hold.
- The README gives no measured results such as latency, tracking error, or the largest number of robots tested.
- No license is stated, so ask the author about reuse terms. The README credits `jeguzzi/RoboMaster-SDK` for technical support and reference work.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
