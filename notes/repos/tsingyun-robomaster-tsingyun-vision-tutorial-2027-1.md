# Project 1: EKF Localization, a Python vision training assignment (TsingYun, season 2027)

<!-- source: https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1 -->
<!-- section: learning/robotics-courses -->
<!-- about: TsingYun 2027 Python training assignment: implement motion models, beam and likelihood field sensor models, and EKF localization, with pytest checks and a pygame demo. -->

A fill-in-the-code training assignment from team TsingYun. Trainees implement motion models, two range sensor models and extended Kalman filter (EKF) localization in a simple field, then compare the models. It is coursework, not robot code, and the core functions are left as TODOs.

[Repository](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1) · Python · TsingYun · 2027 · license: not stated · last change 2026-10-25

## What you need

- Python (version pinned in `.python-version`, number not given in the README)
- uv package manager
- pytest for the checks
- pygame for the task 4 demo
- The book Probabilistic Robotics, chapters 5 to 7
- macOS, Linux or Windows (uv install commands are given for each)

## Build and run

1. Install uv from https://docs.astral.sh/uv/, then run `uv sync` in the repository root.
2. Task 1: complete the velocity and odometry motion models and their sampling functions in `src/motion_models.py`. Run `uv run task1.py`, then `uv run pytest -k motion`.
3. Task 2: complete `p_beam` and `learn_intrinsic_parameters` in `src/beam_model.py`. Run `uv run task2.py`, then `uv run pytest -k beam`.
4. Task 3: complete `likelihood_field_model` in `src/likelihood_field.py`. Run `uv run task3.py`, then `uv run pytest -k likelihood`.
5. Task 4: complete `ekf_predict` and `ekf_correct` in `src/ekf.py`. Run `uv run task4.py` to open the pygame demo.
6. In the demo, press 2 for the likelihood field model and K to try a different starting point. Compare accuracy and frame rate between the two sensor models.
7. Check the figures from the earlier tasks in `results/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/README.md) | Assignment text in Chinese: setup, four tasks, submission and grading |
| `src/motion_models.py` | To complete: velocity and odometry motion models, each with a sampling function |
| `src/beam_model.py` | To complete: four-part beam model (hit, short, max, rand) and EM parameter learning |
| `src/likelihood_field.py` | To complete: likelihood field sensor model |
| `src/ekf.py` | To complete: EKF prediction and measurement update |
| [`task1.py`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/task1.py) | Plots motion model sample clouds with and without the map |
| [`task2.py`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/task2.py) | Runs EM, plots convergence, writes `data/beam_params_learned.json` |
| [`task3.py`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/task3.py) | Produces the likelihood field belief map |
| [`task4.py`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/task4.py) | Interactive pygame EKF localization demo |
| [`tests/`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/tree/main/tests) | pytest checks for the assignment |
| [`data/`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/tree/main/data) | Data folder; learned beam parameters are saved here |
| [`pyproject.toml`](https://github.com/TsingYun-RoboMaster/Tsingyun_Vision_Tutorial_2027_1/blob/main/pyproject.toml) | Python project definition, with locked versions in `uv.lock` |

## Good to know

- The code does not work as downloaded: the functions in four `src/` files must be written first. The README says every TODO has fairly complete pseudocode hints. All other files are meant to stay unchanged.
- The README mentions no robot hardware, camera, ROS or referee system. Use on a real robot would need separate integration work.
- Task 2 uses the EM algorithm to learn `z_hit`, `z_short`, `z_max`, `z_rand` and `sigma_hit` for the beam model.
- The README gives pytest commands for tasks 1 to 3 only. Task 4 is judged by watching the demo and recording video.
- No reference solution is mentioned, and no accuracy or frame rate figures are given.
- Submission steps are for TsingYun trainees: fork and pull request, a Feishu form and a Tsinghua cloud drive link, due November 7. Grading is 60% GitHub CI and 40% submitted results.
- The assignment bans AI-generated code, with loss of the full grade as the penalty. Asking an AI how to call a function is allowed.
- No license is stated, so reuse terms are unclear. Ask the team before republishing or adapting it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
