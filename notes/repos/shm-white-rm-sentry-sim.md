# rm_sentry_sim: MuJoCo simulator for a dual-yaw swerve sentry with firmware in the loop

<!-- source: https://github.com/SHM-white/rm_sentry_sim -->
<!-- section: autonomy/simulation -->
<!-- about: MuJoCo simulator for a dual-yaw swerve sentry that runs real Zephyr firmware in the loop and links to auto-aim and navigation; needs the separate skywalker_code firmware. -->

Closed-loop MuJoCo simulation of a sentry with two yaw axes, one pitch axis and a swerve chassis. It runs the real gimbal and chassis firmware as Zephyr native_sim programs, or the C++ controllers directly, and connects to auto-aim and navigation software. By GitHub user SHM-white; the README names no team.

[Repository](https://github.com/SHM-white/rm_sentry_sim) · Python · license: not stated · last change 2026-12-21

## What you need

- `skywalker_code` firmware source (separate project, not included, no link given)
- Zephyr with the `native_sim/native/64` target for firmware-in-the-loop mode (version not stated)
- MuJoCo and the Python packages in `requirements.txt`, run from a `.venv`
- C++ toolchain and pybind11 for the `_skywalker_ctrl` extension
- A system with bash, `/tmp` and virtual serial ports (PTY); OS version not stated
- `RM2026-AutoAim` (separate, no link given) for external auto-aim; the built-in planner (`--with-mpc`) also reads its `configs/sentry.yaml`
- Optional: PlotJuggler for live telemetry

## Build and run

1. Get `skywalker_code` and set `SKYWALKER_ROOT` or `SKYWALKER_CODE` to its path, because the default is a folder in the author's home directory.
2. Build the C++ controller extension: `bash scripts/setup.sh --ref main` (`dev` and `worktree` also work).
3. Build both firmware programs: `bash scripts/build_firmware.sh --ref main`. Output: `build_fw/sentry_gimbal` and `build_fw/sentry_chassis`.
4. Run the firmware simulation with the built-in TinyMPC planner: `.venv/bin/python sim/run_hil.py --with-mpc --traj rect --delay-ms 10`.
5. Or run the C++ controllers without firmware: `.venv/bin/python sim/run_sim.py --with-mpc --traj rect`.
6. For external auto-aim, leave out `--with-mpc` and set `com_port` to `/tmp/rm_sentry_mpc` in the `RM2026-AutoAim` file `configs/sentry.yaml`.
7. `./start.sh` opens a graphical launcher for branch, build, mode and delay; over SSH it falls back to a terminal menu.
8. Check the install with `.venv/bin/python tests/verify_all.py` (model polarity, C++ control loop, serial protocol with delay comparison, URDF conversion).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SHM-white/rm_sentry_sim/blob/main/README.md) | Setup, commands, virtual serial ports and key bindings (Chinese) |
| [`start.sh`](https://github.com/SHM-white/rm_sentry_sim/blob/main/start.sh) | Entry point for the graphical or terminal launcher |
| [`scripts/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/scripts) | `setup.sh`, `build_firmware.sh` and `create_socat_pty.sh` |
| [`sim/run_hil.py`](https://github.com/SHM-white/rm_sentry_sim/blob/main/sim/run_hil.py) | Simulation with the real gimbal and chassis firmware |
| [`sim/run_sim.py`](https://github.com/SHM-white/rm_sentry_sim/blob/main/sim/run_sim.py) | Simulation that calls the C++ controllers directly |
| [`hil_module/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/hil_module) | Zephyr virtual hardware drivers that link the firmware to MuJoCo |
| [`configs/sim_config.yaml`](https://github.com/SHM-white/rm_sentry_sim/blob/main/configs/sim_config.yaml) | Main simulation settings, including default model and telemetry |
| [`models/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/models) | Robot models: default `sentry_lite.xml`, placeholder `sentry.xml` |
| [`tools/urdf_to_mjcf.py`](https://github.com/SHM-white/rm_sentry_sim/blob/main/tools/urdf_to_mjcf.py) | Converts a SolidWorks URDF export to a MuJoCo model |
| [`cpp/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/cpp) | pybind11 wrapper source for the controller extension |
| [`analysis/fidelity/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/analysis/fidelity) | Reports and run data on calibration, drift, spin jitter and GUI timing |
| [`analysis/repro/`](https://github.com/SHM-white/rm_sentry_sim/tree/main/analysis/repro) | Bug reproduction reports, configs, scripts and run logs |

## Good to know

- Neither simulation mode can be built without `skywalker_code`. The README gives a local path but no link, so find out whether you can get it before planning around this project.
- The firmware build exports a chosen branch with read-only `git archive` and adds the virtual drivers, so the firmware working folder is not modified.
- Virtual serial ports in `/tmp` cover auto-aim, navigation, DR16 remote (18-byte frames), referee system status and the link between the two boards. Auto-aim serial delay is adjustable, in 5 ms steps while running.
- The direct C++ mode calls the controllers at 1000 Hz. Telemetry goes out as UDP JSON at 200 Hz by default to `127.0.0.1:9870`; a PlotJuggler layout is in `configs/plotjuggler_sentry_sim.xml`.
- Drive and aim by keyboard from a floating control panel, the launch terminal or the MuJoCo window. The window uses different keys (F6-F12, numpad) to avoid MuJoCo's own shortcuts.
- For another sentry, convert its URDF with `--sim-names`, which maps joints to the simulator's names and adds IMU sensors and a muzzle site. Then pass the result with `--model`. Other firmware would likely need changes to the drivers and wrapper.
- The README covers only a dual-yaw swerve sentry. It does not give an operating system, Zephyr or Python version, Zephyr install steps, or how the `.venv` is created.
- About 280 of the 384 files are in `analysis/`, mostly logs and results. The README does not summarize how closely the simulation matches a real robot; look in the `analysis/fidelity/` reports.
- No license is stated, so ask the author before reusing code. The repository was created 2026-12-07 and last changed 2026-12-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
