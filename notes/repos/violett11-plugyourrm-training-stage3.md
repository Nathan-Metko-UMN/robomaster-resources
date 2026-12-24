# PlugYourRM: auto-aim training simulator in Python (TJURM 2027, training stage 3)

<!-- source: https://github.com/violett11/PlugYourRM-training-stage3 -->
<!-- section: vision/tutorials -->
<!-- about: Python auto-aim training simulator from TJURM (2027) in which new members write their own pose solver and tracker; no reference solution is included. -->

A desktop simulator from TJURM for teaching new members auto-aim. It simulates physics, camera, gimbal and rendering; the trainee writes the pose solver and tracker. The scheme folder is an empty skeleton with no reference answer, so the gimbal does not move until code is written.

[Repository](https://github.com/violett11/PlugYourRM-training-stage3) · Python · 2027 · license: MIT · last change 2026-12-15

## What you need

- Python 3.10+
- numpy
- pyyaml
- scipy
- pygame
- PC with keyboard; the key bindings use the numeric keypad
- No robot or real camera

## Build and run

1. Install from the repository root: `pip install -e .`
2. Start: `python main.py`
3. On the selection screen, choose a Tracker and a PoseSolver, pressing `Enter` to confirm each column.
4. The field starts empty. Press `Enter + 2` to create an infantry, which becomes the controlled robot. Without one there is no camera or detection input.
5. Write `solve()` in `custom/schemes/your_scheme/your_pose_solver.py`: turn the four corner pixels of each armor plate into a 3D pose and return an `Observation`.
6. Write `step()` in `custom/schemes/your_scheme/your_tracker.py`: return `Prediction` objects and publish a `ShotSolution` on the `CONTROL` channel to move the gimbal.
7. Test: `Enter + 1/2/3/4` creates hero, infantry, sentry or engineer; `Enter + KP1/KP2` creates outpost or power rune. Arrow keys move the chassis.
8. `KP9` toggles auto-aim, `KP8` auto-fire, `KP0` manual continuous fire, `M` the curve panel, `R` resets, `Space` is emergency stop.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Layers and boundaries; the README says to read this first |
| `docs/writing_your_tracker.md` | Guide to writing a tracker, with a minimal gimbal control example |
| `docs/coordinate_systems.md` | Coordinate frames, needed to convert PnP output from C' to G or W |
| `docs/bus_and_messages.md` | Message bus, message contracts and asynchronous model |
| `custom/schemes/your_scheme/` | Empty skeleton to fill in: pose solver and tracker |
| `custom/components/armor_solvers/` | Supplied single-plate PnP solver, `ippe` |
| `custom/components/traj_solvers/` | Supplied numerical trajectory solver with drag |
| `core/interfaces/` | Base classes for Tracker and PoseSolver |
| `core/algorithms/` | Shared math that assumes no particular scheme |
| [`sim/`](https://github.com/violett11/PlugYourRM-training-stage3/tree/main/sim) | Physics, sensors, control, rendering and keyboard input |
| `config/data/data.yaml` | Configuration data; `config/schema.py` is generated and should not be edited by hand |
| [`entrance/`](https://github.com/violett11/PlugYourRM-training-stage3/tree/main/entrance) | Assembly layer, the only part that knows both `sim` and `custom` |

## Good to know

- This is not a working auto-aim. Plate selection, fire control and multi-target association must all be written by the trainee.
- The camera is ideal: pinhole projection, pixel quantization and optional noise. It does not teach calibration, alignment or handling of real image data.
- There is no referee system, communication protocol or real-robot interface, so moving code to a robot needs extra integration work.
- `Prediction` objects only feed the renderer. The gimbal responds only to a `ShotSolution` sent on the `CONTROL` channel.
- To add a scheme, copy `your_scheme`, rename it and change the `@register_*` names. The new folder needs an `__init__.py` or it will not appear on the selection screen.
- To add a PnP solver, copy `ippe.py`, implement `estimate(...)` and register it in `_SOLVERS` in that folder's `__init__.py`.
- There are no unit tests; regression checks mean running the simulator by hand. Event bus callback errors go to stderr, not the game window, so watch the terminal if it appears stuck.
- The repository is marked MIT, but the README also describes it as for use inside the club.
- The README is in Chinese. The contents of the docs and source files were not reviewed for this note, and the README gives no accuracy or performance results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
