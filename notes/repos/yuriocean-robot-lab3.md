# Robot_Lab3: RoboMaster EP tabletop object sorting with ROS 2 (simulation and real robot)

<!-- source: https://github.com/YuriOcean/Robot_Lab3 -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble packages that sort tabletop objects from a 2 x 3 grid with a RoboMaster EP, in CoppeliaSim or on the real robot with YOLO. -->

Two ROS 2 Humble packages by YuriOcean that make a RoboMaster EP pick objects from a 2 x 3 tabletop grid and sort them by class. `ep_task3_pick` runs in CoppeliaSim; `ep_object_sorting` runs on the real EP with YOLO. The README documents full launch flows for both but gives no measured results.

[Repository](https://github.com/YuriOcean/Robot_Lab3) · Python · license: MIT · last change 2026-09-24

## What you need

- RoboMaster EP with arm and gripper (real-robot package)
- Ubuntu 22.04
- ROS 2 Humble
- Python 3 with OpenCV, NumPy, PyYAML
- CoppeliaSim 4.10 (simulation only)
- `coppeliasim-zmqremoteapi-client` (Python)
- `ultralytics` (Python), with the `yolo11n.pt` model
- `robomaster_ros` and `robomaster_msgs`

## Build and run

1. Put both packages, `ep_task3_pick` and `ep_object_sorting`, in the `src/` folder of one ROS 2 workspace, for example `~/ros2_ws/src/`.
2. Build: `cd ~/ros2_ws && source /opt/ros/humble/setup.bash && colcon build --symlink-install && source install/setup.bash`. Add `--packages-select <package>` to build only one.
3. Check the simulated camera and grid first: `ros2 launch ep_task3_pick vision_only.launch.py view:=true`.
4. Run the full simulation: `ros2 launch ep_task3_pick task3.launch.py scene_file:=/path/to/your_scene.ttt coppelia_executable:=/path/to/coppeliaSim.sh`.
5. Test random layouts: add `random:=true seed:=42` to the `task3.launch.py` command, or fix one with `random:=true layout:=CUBE,CYL,EMPTY,CYL,CUBE,CYL`.
6. For the real robot, make a Python environment for YOLO: `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install ultralytics`.
7. Check that `ros2 action list` shows `/move`, `/move_arm`, `/gripper`. Then run `ros2 launch ep_object_sorting full_sorting_system.launch.py connection_type:=ap venv_python:=/path/to/.venv/bin/python3`.
8. For another grid spacing: `bash scripts/run_sorting_with_spacing.sh 0.32 0.26 0 6` (row spacing m, column spacing m, heading correction deg, number of cells).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/YuriOcean/Robot_Lab3/blob/main/README.md) | Chinese guide: setup, launch commands, topics, parameters |
| [`simulation/`](https://github.com/YuriOcean/Robot_Lab3/tree/main/simulation) | Top-level folder, by its name the simulation version (`ep_task3_pick`); contents not listed |
| [`hardware/`](https://github.com/YuriOcean/Robot_Lab3/tree/main/hardware) | Top-level folder, by its name the real-robot version (`ep_object_sorting`); contents not listed |
| `ep_task3_pick/ep_task3_pick/state_machine.py` | Task state machine for the simulation (path as shown in the README) |
| `ep_task3_pick/ep_task3_pick/vision_node.py` | Vision node of the simulation package |
| `ep_task3_pick/ep_task3_pick/scene_randomizer.py` | Random scene generation |
| `ep_task3_pick/config/objects.yaml` | Grid positions and motion parameters |
| `ep_task3_pick/config/vision.yaml` | Camera path, grid split, ROI, HSV ranges, empty-cell test, voting |
| `ep_object_sorting/ep_object_sorting/sorting_coordinator_node.py` | Coordinates chassis and arm on the real robot |
| `ep_object_sorting/ep_object_sorting/yolo_detector_node.py` | YOLO detection node |
| `ep_object_sorting/config/` | `yolo_detector.yaml` and `grid_mapper.yaml` |
| `ep_object_sorting/scripts/run_sorting_with_spacing.sh` | Quick real-robot test with adjustable grid spacing |

## Good to know

- This targets the RoboMaster EP education robot, not a competition robot. The README mentions no auto-aim, referee system or shooter functions.
- The simulation classifies each cell as empty, cube or cylinder by color (HSV) by default; `backend:=yolo` is kept as an alternative interface. The real robot detects only `bottle` and `apple`.
- Simulated picking follows fixed routes, not positions measured by vision. Another table layout means editing `grid_car_y`, `grid_arm_x` and `grid_forward_x` in `objects.yaml`. Default cells are 0.10 m apart in x and 0.12 m in y.
- With a random layout, the simulation compares vision output with the true layout and reports accuracy per run. Reports go to `/tmp/ep_task3_reports/`. The README publishes no accuracy, cycle time or pick success figures.
- Simulation vision is stabilized by voting over several frames. The README also lists handling for vision, chassis and arm timeouts, software position limits, failed grasps, and a safe return to zero. It says to run the real robot in a safe area with emergency stop ready.
- The README does not say where to get the `.ttt` scene file or how to install `robomaster_ros`. Check `simulation/` for a scene before planning to use it.
- The README tree shows packages under `src/`, but the repository top level has `simulation/` and `hardware/`, so expect to move folders into your workspace.
- CoppeliaSim's ZMQ Remote API is expected at `127.0.0.1:23000` and the camera at `/TopCamera`; change the camera with `sensor_path:=/YourCamera`. Robot connection types are `ap` (default), `sta` and `rndis`.
- MIT license. Created 2026-09-23 and last changed 2026-09-24, with 0 stars, so there is little sign of outside use. The author's team or school is not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
