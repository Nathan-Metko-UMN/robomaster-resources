# Trident control-navigation assignment: obstacle map exercise in ROS 2 and Gazebo

<!-- source: https://github.com/DEANX-max/control-navigation-assignment -->
<!-- section: learning/robotics-courses -->
<!-- about: Trident training assignment: write LiDAR point projection and grid inflation in Python so a simulated robot avoids 120 pillars, using ROS 2 Humble and Gazebo Fortress in Docker. -->

A training assignment from the Trident control group. Trainees write two Python functions that turn simulated LiDAR points into a local obstacle map, so an omnidirectional robot can cross a field of 120 pillars. Planner, controller, simulation and checks are supplied. The README describes the two functions as TODOs to fill in.

[Repository](https://github.com/DEANX-max/control-navigation-assignment) · Python · Trident RoboMaster · license: not stated · last change 2026-11-12

## What you need

- Linux graphical desktop with X11 or XWayland
- Docker Engine
- xauth on the host
- About 8 GB free RAM and 15 GB free disk (recommended)
- NVIDIA Container Toolkit, only for NVIDIA GPUs
- ROS 2 Humble, Gazebo Fortress and RViz2 (all inside the Docker image)
- Python 3, Git and FFmpeg with X11 capture on the host, for the submission script
- Internet access for the first image build

## Build and run

1. On the host, in the repository root: `docker build -t trident-control-course:2026 .`
2. Start the container with `TRIDENT_DEV=1 ./scripts/dev.sh`, which mounts the host `src/` so edits are kept. Inside it run `ros2 launch nav_simulation environment.launch.py` and check that Gazebo is playing.
3. Open each further terminal with `docker exec -it trident-course /course-entrypoint.sh bash`. Map: `ros2 launch nav_obstacle_map mapping.launch.py use_sim_time:=true use_global_prior:=true`
4. Planner: `ros2 launch nav_planning planning.launch.py use_sim_time:=true`. Controller, in another terminal: `ros2 launch nav_legacy_control control.launch.py use_sim_time:=true`
5. Viewer: `ros2 launch nav_bringup rviz.launch.py`. Use 2D Goal Pose to send a target; (1.475, 4.375) in the `map` frame is the suggested first one.
6. Write `project_cloud` and `inflate_grid` in `student_map.py`. Stop the map launch, run `colcon build --packages-select nav_obstacle_map` in `/opt/nav_ws`, source `install/setup.bash`, then relaunch.
7. Stop all launches, then self-check in the container: pytest on `test_student_map.py` (needs the `PYTHONPATH` given in the README), `python3 scripts/check_live_map.py`, `python3 scripts/check_closed_loop.py`
8. To submit, run on the host: `python3 scripts/submit.py --student-id ID --report report.md`. It needs a Git repository with at least one commit and writes a ZIP to `submissions/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DEANX-max/control-navigation-assignment/blob/main/README.md) | Full walkthrough in Chinese: setup, module launches, debugging, submission and grading |
| `src/nav/obstacle-map/nav_obstacle_map/README.md` | Exact input, output, coordinate and boundary rules for the two functions |
| `src/nav/obstacle-map/nav_obstacle_map/python/nav_obstacle_map/student_map.py` | The file trainees edit |
| `src/nav/obstacle-map/nav_obstacle_map/tests/test_student_map.py` | Unit tests, expected to fail on the unfinished template |
| `src/nav/planning/nav_planning/` | Supplied D* Lite path planner |
| `src/nav/control/nav_legacy_control/` | Supplied PID path-tracking controller |
| `src/nav/simulation/nav_simulation/` | Gazebo scene, robot, LiDAR and chassis adapters |
| `src/nav_bringup/` | Combined launch files and RViz configuration |
| [`scripts/`](https://github.com/DEANX-max/control-navigation-assignment/tree/main/scripts) | Container start, self-checks and `submit.py`, which tests, records video and zips the result |
| `docs/development.md` | More detail on the edit and rebuild cycle |
| `docs/provenance.md` | Origin of the older navigation code and what was changed |
| `config/components.yaml` | How these packages map to the team's wider navigation framework |

## Good to know

- The prior map holds only 60 of the 120 pillars. With the template unfinished the robot still plans and drives, but it can hit the unlisted pillars, so movement alone does not show the map works.
- Data flow: `/nav/cloud` feeds the local map `/nav/map/local`, which is merged with the prior into `/nav/map`. The planner publishes `/nav/planning/path` and the controller publishes `/nav/cmd_vel`.
- Scope is narrow: no SLAM, history decay, occlusion reasoning, ray clearing or ESDF. Localization comes from simulation ground truth, so none is included.
- Once a valid local map has arrived, navigation depends on it: if local updates stop, the robot stops.
- `check_closed_loop.py` uses a smaller planar kinematic setup and does not replace a run in Gazebo. Its `--diagnostic` option bypasses the trainee map and tests only the supplied parts.
- Simulation only. The README says simulated behavior does not count as real-robot acceptance, and it gives no steps for running on a physical robot.
- Grading: projection 35 points, inflation 30, full task 25, reproducible report 10. Instructors retest with other grid sizes, resolutions, radii and obstacle layouts. The default task limit is 180 s of simulation time.
- No license is stated, and the README says the repository is only for teaching within the team. Ask the authors before reusing it; `NOTICE.md` and `docs/provenance.md` are the files to check first.
- A `report.md` sits in the repository root, where trainees are told to save their completed report, so this copy may include someone's work. Its content and the state of `student_map.py` were not checked for this note.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
