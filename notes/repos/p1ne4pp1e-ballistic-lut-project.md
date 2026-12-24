# Ballistic LUT Project: GPU-built trajectory lookup table for RoboMaster aiming

<!-- source: https://github.com/P1ne4pp1e/ballistic_lut_project -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Python tool that builds a GPU-computed table of 281,101 drag trajectories and returns gimbal pitch for a given target distance, height and muzzle speed. -->

Python tool that precomputes 281,101 projectile trajectories with air drag and returns the gimbal pitch for a target distance, height and muzzle speed. It covers trajectory solving only, not detection or tracking. The maintainer is listed only as "RoboMaster Vision Team"; no school is named.

[Repository](https://github.com/P1ne4pp1e/ballistic_lut_project) · Python · license: MIT · last change 2026-01-12

## What you need

- Python with `pip` (version not stated)
- Packages in `requirements.txt` (list not shown in the README)
- PyTorch, used in the README's CUDA check
- Optional NVIDIA GPU with CUDA; CPU fallback available
- About 100 MB of memory for the loaded table
- `pytest` for the tests

## Build and run

1. Install dependencies: `pip install -r requirements.txt`
2. Check for a GPU: `python -c "import torch; print(torch.cuda.is_available())"`. Without one, the README says it falls back to CPU automatically; you can also set `device: cpu` in `config.yaml`.
3. Set projectile mass, radius, drag coefficient and air density in the `physics` section of `config.yaml`, and the speed and angle ranges in the `lut` section.
4. Generate the table once, offline: `python scripts/generate_lut.py`. Repeat after any change to the physics or range settings.
5. Validate the table: `python scripts/validate_lut.py`
6. Measure query speed on your own computer: `python scripts/benchmark.py`
7. In Python: `from src.lut.query import TrajectoryLUT`, then `lut = TrajectoryLUT('data/trajectory_lut.h5')`
8. Query with `theta_deg, error_m = lut.query(d_target, h_target, v0)` (m, m, m/s; returns degrees and m). Call `lut.close()` when done.

## Where things are

| Path | What is there |
|---|---|
| [`config.yaml`](https://github.com/P1ne4pp1e/ballistic_lut_project/blob/master/config.yaml) | Physics, table range, compute device and storage settings |
| `scripts/generate_lut.py` | Builds the lookup table |
| `scripts/validate_lut.py` | Checks the generated table |
| `scripts/benchmark.py` | Query performance test |
| `src/integrator/rk4.py` | RK4 numerical integrator |
| `src/integrator/trajectory.py` | Trajectory calculation |
| `src/lut/generator.py` | Table generation code |
| `src/lut/query.py` | `TrajectoryLUT` class used to look up pitch |
| `src/lut/storage.py` | Table storage handling |
| `src/physics/config.py` | Configuration classes for physics and table settings |
| [`tests/`](https://github.com/P1ne4pp1e/ballistic_lut_project/tree/master/tests) | Unit tests, run with `pytest tests/` |
| [`docs/`](https://github.com/P1ne4pp1e/ballistic_lut_project/tree/master/docs) | Documentation folder; contents not described in the README |

## Good to know

- Table grid: muzzle speed 10 to 30 m/s in 0.05 m/s steps (401 values) and pitch -10 to 60 deg in 0.1 deg steps (701 values).
- Physics defaults: 8.5 mm radius, 5.0 g mass, drag coefficient 0.47, air density 1.2 kg/m3. Check mass and radius against your own projectile, then regenerate the table.
- The model is 2D with quadratic drag and gravity, integrated by RK4 at a 0.0001 s step. The listed equations have no spin or wind terms.
- A query snaps to the nearest speed in the table, scans every pitch angle for the trajectory passing closest to the target, and picks the lowest pitch among the best matches.
- The README claims 1 mm query error, 0.5 ms per query and 2000 Hz. It shows no test data or live-fire results, and does not say which computer gave the query speed.
- The 1 mm figure is described as query error. It does not show that real shots land within 1 mm, since that also depends on the drag settings and measured muzzle speed.
- Stated generation time: about 30 s on an RTX 3090, 60 s on an RTX 2080, 5 min on CPU.
- Queries are shown only through the Python API; the command-line scripts generate, validate and benchmark. The README describes no ROS or C++ interface, target motion prediction or embedded controller link.
- MIT license. If accuracy is too low, the README suggests a finer speed and angle grid, refining the looked-up result, or rechecking the physics values. Gzip can shrink the HDF5 file about 3:1.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
