# PlugYourRM: Python auto-aim simulator with swappable algorithms, for new members

<!-- source: https://github.com/encore-dl/PlugYourRM -->
<!-- section: autonomy/simulation -->
<!-- about: Python simulator for learning auto-aim: write and swap pose solvers, trackers and trajectory solvers without a robot or camera. -->

A desktop simulator that splits RoboMaster auto-aim into pose solving, tracking and trajectory solving so a newcomer can write each part without a robot or camera. It ships one complete default scheme, which the author calls a demo. The team is not named; the README says it is for internal club use.

[Repository](https://github.com/encore-dl/PlugYourRM) · Python · license: MIT · last change 2026-09-27

## What you need

- Python 3.10 or newer
- numpy, scipy, pyyaml, pygame
- Keyboard with a numeric keypad for the default auto-aim and fire keys
- No robot, camera or calibration

## Build and run

1. Install from the repository root: `pip install -e .`
2. Start it: `python main.py`
3. Choose a `Tracker` and a `PoseSolver` on the start screen, pressing `Enter` to confirm each column.
4. Create a target: `Enter` + `1/2/3/4` for hero, infantry, sentry or engineer; `Enter` + `KP1/KP2` for outpost or power rune. `Backspace` + number deletes it.
5. Press `KP9` to toggle auto-aim and `KP8` to toggle auto-fire. `KP0` fires continuously by hand, `R` resets, `Space` is emergency stop, `ESC` returns to the start screen.
6. Drive with `WASD`; with auto-aim off, `Q/E` turns the gimbal and `W/X` pitches it. `M` shows or hides the plot panel and `KP4` changes its preset.
7. To add a tracker, copy `custom/schemes/tjurm_scheme/`, edit `tracker.py` and register it with `@register_tracker("my_name")`. It then appears on the start screen.
8. To add a PnP solver, add a module in `custom/components/armor_solvers/` with an `estimate(...)` function, then list it in `_SOLVERS` and `get_solver` in `__init__.py`.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Layers and boundaries; the README says to read this first |
| `docs/writing_your_tracker.md` | Guide to writing a tracker from scratch |
| `docs/coordinate_systems.md` | Coordinate frames |
| `docs/bus_and_messages.md` | Message bus, message contracts and asynchronous model |
| `custom/schemes/tjurm_scheme/tracker.py` | Default tracker implementation |
| `custom/components/armor_solvers/` | PnP solvers: `ippe.py`, `qcqp.py`, `diff.py` |
| `custom/components/` | Also holds armor plate selection, trajectory and shooter components |
| `core/interfaces/tracker.py` | Tracker base class and contract: one observation in, predictions out, each frame |
| [`core/`](https://github.com/encore-dl/PlugYourRM/tree/main/core) | Message definitions, entities and math; independent of `sim/` and `custom/` |
| [`sim/`](https://github.com/encore-dl/PlugYourRM/tree/main/sim) | Physics, sensors, gimbal control, rendering and keyboard input |
| `config/data/data.yaml` | Configuration data; `config/schema.py` is generated and should not be edited by hand |
| [`entrance/`](https://github.com/encore-dl/PlugYourRM/tree/main/entrance) | Assembly code that connects `sim/` and `custom/` |

## Good to know

- It has no referee system, communication protocol or real-robot interface, so using an algorithm on a robot requires your own integration.
- The simulated camera is an ideal pinhole model with pixel quantization and optional noise. Pose solving starts from four image points, so results do not show how an algorithm handles real images.
- The default trajectory solver uses numerical iteration with air drag, not a closed-form solution, and can in theory be replaced.
- MPC code is included in `custom/schemes/tjurm_scheme/mpc/` but is off (`enable_mpc=False`). Users must enable and debug it themselves.
- Power rune solving is not implemented. The sensor supplies the target center position, and the model ignores orientation.
- There are no unit tests; the author checks changes by running the simulator by hand.
- Exceptions in message bus callbacks go to stderr, not the game window. If the simulation seems stuck, check the terminal.
- The README is in Chinese and gives no accuracy or performance measurements. It lists `A/D` for both moving and turning the chassis, and `W` for both driving and gimbal pitch, so check the key bindings when you run it.
- MIT license. The repository was created and last changed on 2026-09-27 and has 1 star, so there is little sign of outside use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
