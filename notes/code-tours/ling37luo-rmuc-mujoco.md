# Code tour: rmuc-mujoco: RMUC 2026 and 2027 field builder and robot test runs for MuJoCo

<!-- source: https://github.com/ling37luo/rmuc-mujoco -->
<!-- section: autonomy/simulation -->
<!-- about: Python tool that builds the RMUC 2026 or 2027 field from DJI's STEP file and runs your robot model and controller on it in MuJoCo. -->

Python package and `rmuc-field` command for a PC, not a robot board. It converts DJI's official RMUC STEP drawing into a local MuJoCo field pack, then runs your robot MJCF and controller on it. Version 2.1.3, marked Alpha, with a large test suite. This tour is based on 36 of 143 text files.

[Repository](https://github.com/ling37luo/rmuc-mujoco) · 2027 · license: MIT · commit `3eb1b7d` of 2026-11-05 · [README notes](../repos/ling37luo-rmuc-mujoco.md)

## How it runs

1. `rmuc-field` starts `main` in `src/rmuc_mujoco/cli.py` (source not shown). `src/rmuc_mujoco/seasons/__init__.py` supplies the season's pinned STEP URL, size and SHA-256. The default is `rmuc2026`; `--season` picks another.
2. `setup` downloads and checks the STEP file. The functions are `download_official_step` and `verify_official_step`, exported from `src/rmuc_mujoco/download.py` (source not shown).
3. `build_runtime_asset_pack` in `src/rmuc_mujoco/builder.py` checks for 5 GiB free disk, converts in a temporary folder with `_conversion.build_field`, then calls `export_runtime_asset_pack` from `pack.py`.
4. `FieldAsset.open(path, verify=True)` from `src/rmuc_mujoco/manifest.py` opens the pack. Later commands take the season from the STEP identity recorded in the pack.
5. `compose_with_robot` from `src/rmuc_mujoco/mjcf.py` joins the field and your robot MJCF and returns `model, data`. `inject_exact_heightfield` loads the exact float heights.
6. `load_controller` from `src/rmuc_mujoco/control.py` loads your `file.py:make` factory. The returned callback reads state and writes `data.ctrl`; see `examples/controller_template.py`.
7. In 2026 fly-ramp runs, `FlyRampSession.step` in `src/rmuc_mujoco/seasons/rmuc2026/fly_runtime.py` calls the controller, steps MuJoCo, then records contacts, tilt, penetration, warnings and non-finite values.
8. `FlyRampProgress` in `src/rmuc_mujoco/seasons/rmuc2026/fly_progress.py` tracks approach, ramp, flight, landing, then complete or failed. Success needs 0.5 s of stable top contact, 0.10 m past the landing edge, with tilt under 45 degrees.
9. `run_fly_batch` in `src/rmuc_mujoco/seasons/rmuc2026/fly_batch.py` splits seeded cases over `workers` spawned processes (default 1, run in-process) and returns one report: success rate, failure reasons, peak contact force and steps per second.
10. For Isaac, `adapters/isaac/physx_fly_contact_smoke.py` reads an exported `descriptor.json` and `heightfield.npz`, builds triangles with `heightfield_mesh.py`, and tests ray and sphere contact. PhysX runs need a schema 3 export.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/README.md) | Install, build, view and robot attachment commands, plus the profile and scenario tables. |
| [`docs/TRAINING.md`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/docs/TRAINING.md) | Training guide. The README points here for autonomous slope and fly-ramp examples and for benchmarks. |
| [`examples/`](https://github.com/ling37luo/rmuc-mujoco/tree/3eb1b7d06a8dbc83358da6331a131df2990cc72c/examples) | Start with `controller_template.py`, `compose_robot.py` and `simple_robot.xml`. `turn_controller_template.py` shows the turning-test interface. |
| [`src/rmuc_mujoco/__init__.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/__init__.py) | The public Python API: every exported function and class, and the module each comes from. |
| [`src/rmuc_mujoco/seasons/__init__.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/seasons/__init__.py) | `Season`, `FieldSource`, `TunnelRoof`, `HighPoint` and `SourceWall` records, and the `SEASONS` registry. |
| [`src/rmuc_mujoco/seasons/rmuc2026/`](https://github.com/ling37luo/rmuc-mujoco/tree/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/seasons/rmuc2026) | Pinned 2026 sources in `__init__.py`, and the fly-ramp code: routes, runtime, progress, batch and viewer. |
| [`src/rmuc_mujoco/seasons/rmuc2027/`](https://github.com/ling37luo/rmuc-mujoco/tree/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/seasons/rmuc2027) | Pinned 2027 sources, three tunnel pairs, two 800 mm high points, and the `high_point_basic` scenario. |
| [`src/rmuc_mujoco/builder.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/builder.py) | Build entry points. The conversion itself is in `_conversion.py` and pack export is in `pack.py` (neither shown). |
| [`src/rmuc_mujoco/mjcf.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/mjcf.py) | Model loading, robot composition, exact heightfield injection and friction presets (source not shown). |
| [`src/rmuc_mujoco/query.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/query.py) | Terrain lookups: `height_at`, `surface_at`, `find_spawn_candidates` (source not shown). |
| [`src/rmuc_mujoco/slope_runtime.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/slope_runtime.py) | `SlopeSession` and `reset_slope_spawn`, also used by the fly-ramp code. Related files start with `slope_` (source not shown). |
| [`src/rmuc_mujoco/acceptance.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/acceptance.py) | Field physics benchmark with a constrained 120 mm wheel. `acceptance_routes.py` generates its route file. |
| [`src/rmuc_mujoco/collision_candidate.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/src/rmuc_mujoco/collision_candidate.py) | Audit of 2026 wall parts; adds no collision shapes. `boundary_audit.py` does the same for the field edges. `edge_void_candidate.py` computes lowered edge heights for the optional `include_edge_void` build. |
| [`adapters/isaac/`](https://github.com/ling37luo/rmuc-mujoco/tree/3eb1b7d06a8dbc83358da6331a131df2990cc72c/adapters/isaac) | Heightfield to triangle mesh, a PhysX contact probe, and `run_physx_fly_matrix.py` to run it at several environment counts. |
| [`scripts/audit_release_contents.py`](https://github.com/ling37luo/rmuc-mujoco/blob/3eb1b7d06a8dbc83358da6331a131df2990cc72c/scripts/audit_release_contents.py) | Rejects release archives that contain CAD, meshes, images, PDFs, robot XML or absolute home paths. |
| [`tests/`](https://github.com/ling37luo/rmuc-mujoco/tree/3eb1b7d06a8dbc83358da6331a131df2990cc72c/tests) | Pytest suite. CI runs it on Python 3.10 to 3.13 with synthetic fixtures only. |

## To run it on your robot

- Robot model: supply a robot-only MJCF through `--robot`. Global solver options come from this file, so check `model.opt.timestep` after composition. The field's own entry points use 2 ms.
- Controller: copy `examples/controller_template.py`. `make(model, data, *, mode)` returns `control(model, data, *, step, mode)`. Map your own actuators to `data.ctrl`; the package assumes no joint order.
- Optional controller hooks used by `fly_runtime.py` and `fly_view.py`: `configure_route(route, "uphill", speed)`, `set_seed(seed)`, `press_name(key)` and an `identity` attribute.
- Turning tests use another interface. Copy `examples/turn_controller_template.py` and fill in `reset`, `step` and `observe`.
- Fly-ramp speeds: `DEFAULT_SPEEDS_MPS` in `fly_batch.py` is 1.5, 1.8, 2.0, 2.2 and 2.5 m/s. Pass `speeds` for your robot, and give both `robot` and `controller` or neither.
- Robot size: set `footprint_radius_m` in `run_fly_batch` (default 0.0). `APPROACH_FOOTPRINT_RADIUS_M` in `fly_routes.py` is fixed at 0.35 m, and the default run-up before the ramp is 0.60 m.
- Wheel size in the field benchmark: `acceptance.py` fixes a 0.06 m radius, 0.08 m wide, 2.0 kg wheel. Change `WHEEL_RADIUS_M`, `WHEEL_WIDTH_M` and `WHEEL_MASS_KG` to match yours.
- New drawing or season: add a `FieldSource` under `src/rmuc_mujoco/seasons/` with the STEP hash, GLB hash, mesh count and part indices, then register the season in `SEASONS`.

## Worth reusing

- `adapters/isaac/heightfield_mesh.py`: turns a height grid into a triangle mesh with MuJoCo's diagonal split. Needs only NumPy.
- `FlyRampProgress` in `fly_progress.py`: jump state machine with named failure reasons. Needs NumPy and a route dictionary.
- `examples/controller_template.py` and `load_controller`: a small plug-in pattern that keeps robot-specific control code outside the simulator package.
- `scripts/audit_release_contents.py`: standard-library check that a release archive holds no restricted assets or home paths. Edit its lists for your project.
- `_run_envs` and `_compare_trace` in `acceptance.py`: step several MuJoCo copies and compare two traces to 1e-8. Need MuJoCo, NumPy and the helper functions in that file.
- Season records in `src/rmuc_mujoco/seasons/`: official STEP and rulebook links with hashes, plus tunnel and high-point positions and sizes.

## Watch out

- Whole-field contact accuracy is not validated. Friction presets are named `UNOFFICIAL_FRICTION_PRESETS`, and the optional perimeter fence is an approximate proxy.
- No field files are included. The 2026 STEP is about 1.25 GB and 2027 about 653 MB, both downloaded from DJI. The MIT license covers the code; read `ASSET_POLICY.md` before sharing built packs.
- Fly ramps exist only in 2026. The 2027 field has a third tunnel pair in their place, so the fly-ramp sessions, batches and Isaac probe do not apply to it.
- `_source_wall_routes` in `acceptance_routes.py` accepts only wall parts 402 and 403. The 2027 walls are parts 114 and 121, so a 2027 pack with that wall layer looks set to raise `ValueError`.
- Do not load the pack XML directly: it uses a quantized height image. Use `load_model` or `compose_with_robot` to get the exact float heights.
- In `run_fly_batch`, `status` PASS means only that the physics stayed healthy. Read `task_status` and `success_rate` for landings. Any MuJoCo warning ends an episode as FAIL.
- Keyboard driving of fly ramps needs the `viewer` extra and an X11 window, or `fly_view.py` raises an error. The PhysX probe imports `resource`, which Windows Python lacks.
- Python build functions default to a 0.02 m grid, while the README uses 0.01 m. The edge-void code accepts only 0.01 m. Tests show that some `_conversion.py` error messages are in Chinese.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
