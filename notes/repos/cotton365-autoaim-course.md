# autoaim_course: auto-aim prediction lessons from Kalman filter and PnP to fire timing

<!-- source: https://github.com/cotton365/autoaim_course -->
<!-- section: vision/tutorials -->
<!-- about: Eight Chinese HTML lessons on auto-aim prediction, from Kalman filters and PnP to fire timing and plate choice, tied to three RoboMaster codebases and Python checks. -->

A self-study course of eight HTML lessons (7 main, 1 supplement) on RoboMaster auto-aim prediction. It ties each formula to code in three existing RoboMaster auto-aim projects and backs its claims with Python checks. It is teaching material, not robot code. The author's team is not stated.

[Repository](https://github.com/cotton365/autoaim_course) · HTML · license: not stated · last change 2026-11-01

## What you need

- A web browser for the HTML lessons
- Python 3 for the scripts in verify/ (version and packages not stated)
- Matplotlib is implied by the MPLCONFIGDIR setting in the commands
- Background: probability density, matrix multiplication, pinhole camera model, rotation matrices

## Build and run

1. Read the main report first: the Markdown file with a Chinese name in the top folder, which compares auto-aim prediction in the three projects.
2. Open the lessons in `lessons/` in a browser, in order 0001, 0001b, 0002 to 0007. Each takes 25 to 35 minutes and ends with 3 quiz questions that give instant feedback.
3. Check the Kalman filter results: `MPLCONFIGDIR=/tmp/mpl-zh /usr/bin/python3 verify/verify_kf.py`
4. Check PnP error, yaw search and the 15 degree pitch deviation: `MPLCONFIGDIR=/tmp/mpl-zh /usr/bin/python3 verify/verify_pnp.py`
5. Test the suspected issues in the three projects: `MPLCONFIGDIR=/tmp/mpl-zh /usr/bin/python3 verify/verify_projects.py`
6. Check the covariance examples: `MPLCONFIGDIR=/tmp/mpl-zh /usr/bin/python3 verify/verify_covariance.py`

## Where things are

| Path | What is there |
|---|---|
| `lessons/0001-kf-from-gaussian.html` | One-dimensional Kalman filter by hand; meaning of P, F, Q, H, R, K |
| `lessons/0001b-covariance.html` | Supplement on covariance: definition, matrix, ellipse |
| `lessons/0002-pnp-and-frames.html` | solvePnP, reprojection, yaw search, 15 degree armor plate pitch |
| `lessons/0003-noise-covariance-nis.html` | Q and R tuning, Mahalanobis distance, NIS |
| `lessons/0004-three-pipelines.html` | From four plate corners to robot state: observability of center and radius, association, initialization |
| `lessons/0005-ekf-eskf-iekf.html` | State transition, and which failure EKF, ESKF and IEKF each address |
| `lessons/0006-ballistic-and-time.html` | Trajectory, flight-time fixed point, fire window |
| `lessons/0007-plate-selection.html` | Plate choice from hit probability, aim time and window time |
| [`reference/`](https://github.com/cotton365/autoaim_course/tree/main/reference) | Cheat sheets for Kalman filter, PnP and noise, plus a project map and glossary |
| [`verify/`](https://github.com/cotton365/autoaim_course/tree/main/verify) | Four Python scripts, each with a Markdown report of its results |
| `assets/figures/` | PNG plots that support the lessons and checks |
| [`RESOURCES.md`](https://github.com/cotton365/autoaim_course/blob/main/RESOURCES.md) | List of sources the author considers reliable |

## Good to know

- The README does not name the three projects compared. It only cites the files `target.cpp`, `motion_model.hpp` and `Tracker.cpp`; look in the main report or `reference/project-map.html` for the names.
- Lessons 4 to 7 follow one chain: observation, prediction, time and firing, decision. Each layer states the problem first, then compares how the three codebases handle it.
- The target state described is robot center, velocity, heading, angular velocity, and radius/height. Aim is extrapolated to hit time = now + latency + projectile flight time.
- The README gives no numeric results. Look for them in the reports in `verify/`, such as `kf_report.md` and `projects_report.md`.
- The author says that if a figure and the text disagree, the figure and script are right and the text should be corrected.
- The README is in Chinese and mentions no English version, so expect to machine-translate the lessons. Formulas and code variable names should still be readable.
- The commands use Linux-style paths (`/usr/bin/python3`, `/tmp`). On Windows, change the interpreter path and the MPLCONFIGDIR setting. No package list is given.
- The workspace follows the layout of an AI-agent teaching skill, and the README refers to an agent session. It names no outside reviewer, so check key claims against the scripts and the original code.
- No license is stated, so reuse terms are unknown. The repository was created 2026-10-28, last changed 2026-11-01, and had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
