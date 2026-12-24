# rmuc-mujoco: RMUC 2026 and 2027 field builder and robot loader for MuJoCo

<!-- source: https://github.com/ling37luo/rmuc-mujoco -->
<!-- section: autonomy/simulation -->
<!-- about: Builds the RMUC 2026 or 2027 field from DJI's official CAD for MuJoCo and loads your robot and controller; whole-field contact accuracy is not validated. -->

Python tool that builds the University Championship (RMUC) field from DJI's official STEP file and loads your own robot model and controller into it for viewing, tests and training. Unofficial, author's team not stated. Selected routes and contacts are checked; whole-field accuracy is not.

[Repository](https://github.com/ling37luo/rmuc-mujoco) · Python · 2027 · license: MIT · last change 2026-12-11 · **[Code tour](../code-tours/ling37luo-rmuc-mujoco.md)**

## What you need

- Python 3.10 to 3.13 (tested versions)
- MuJoCo and NumPy at runtime; no reinforcement learning framework required
- `build` extra for CAD conversion, `viewer` extra for the keyboard shortcuts
- About 1.25 GB download for the official STEP file
- At least 5 GiB of free disk space for conversion
- Linux with X11 for the L and G viewer shortcuts; other platforms use startup flags
- Your robot as a robot-only MJCF file, plus a Python controller for its actuators

## Build and run

1. Clone the repository, enter it, then create and activate a virtual environment: `python3 -m venv .venv` and `source .venv/bin/activate`.
2. Install with the CAD and viewer extras: `python -m pip install '.[build,viewer]'`.
3. Build the default RMUC 2026 field: `rmuc-field setup ./local-rmuc2026-field --heightfield-resolution 0.01 --include-surface-guide`. Use `--season` for another registered season.
4. Check and open the result: `rmuc-field verify ./local-rmuc2026-field`, then `rmuc-field view ./local-rmuc2026-field`.
5. Drive the example rover on a slope: `rmuc-field view ./local-rmuc2026-field --scenario slope_basic --profile full --control human --camera spawn`. W/S move, A/D steer, X stops, R resets.
6. Write a controller from `examples/controller_template.py`. Its factory returns a callback that reads state and writes `data.ctrl`; the template only writes zeros.
7. Load your robot: `rmuc-field view ./local-rmuc2026-field --robot ./robot.xml --controller ./controller.py:make --control policy --profile full`.
8. Run the field regression: `rmuc-field check PACK --source-manifest SOURCE/manifest.json --output runs/check.json`. SOURCE should be CAD intermediates kept with `--keep-source-build`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ling37luo/rmuc-mujoco/blob/main/README.md) | Setup, profiles, robot loading, scenario table and limits; mostly English with a short Chinese summary |
| `docs/TRAINING.md` | Scenario commands, controller interfaces, parallel runs, benchmarks and the field regression |
| `examples/controller_template.py` | Controller factory to copy for your own robot |
| `examples/simple_robot.xml` | Passive sphere used to check that a robot loads and steps |
| `adapters/isaac/README.md` | Isaac field data export and a separate PhysX contact probe |
| [`src/`](https://github.com/ling37luo/rmuc-mujoco/tree/main/src) | Python package source |
| [`ROADMAP.md`](https://github.com/ling37luo/rmuc-mujoco/blob/main/ROADMAP.md) | Six scoped development tasks |
| [`ASSET_POLICY.md`](https://github.com/ling37luo/rmuc-mujoco/blob/main/ASSET_POLICY.md) | Policy on official sources and generated field files |
| [`DESIGN_REFERENCES.md`](https://github.com/ling37luo/rmuc-mujoco/blob/main/DESIGN_REFERENCES.md) | Technical references |
| [`CHANGELOG.md`](https://github.com/ling37luo/rmuc-mujoco/blob/main/CHANGELOG.md) | Change history |
| [`tests/`](https://github.com/ling37luo/rmuc-mujoco/tree/main/tests) | Tests that use synthetic fixtures, with no official downloads |

## Good to know

- No field files are included. The tool downloads the official CAD and builds a local field pack. Existing output folders are never overwritten.
- Every pack keeps the label `DRAFT_BLOCKED`: passing file and route checks does not prove whole-field physical accuracy. The label does not block use, so test the contacts your robot depends on.
- The main collision surface stores one height per XY point, so underpasses, stacked surfaces and overhangs are wrong. The optional `tunnel-pack` fixes tunnels only, with 250 mm clearance.
- Scenarios cover turning, slopes, steps, tunnels and perimeter contact. Ramp jumps are RMUC 2026 only; high-point climbing is RMUC 2027 only. Moving match mechanisms are not simulated.
- The 2027 high points have 200 mm risers. The included big-wheel step rover climbs them; the standard four-wheel example rover cannot.
- Use `collision_only` for headless batches and `full` for viewing; physics is the same. The optional `pro` profile shows all CAD detail and needs about 1 to 1.5 GB more memory than `full`.
- Load the field through the package, not the raw XML, which uses a quantized height image. Solver settings come from your robot file; check `model.opt.timestep` against the 2 ms used by the field commands.
- Friction presets `dry`, `low` and `high` are for sensitivity tests, not measured values. The optional perimeter fence is also approximate in placement and openings.
- The code is MIT licensed. Read `ASSET_POLICY.md` and `THIRD_PARTY_NOTICES.md` before sharing generated field files. No robot-specific control policy is included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
