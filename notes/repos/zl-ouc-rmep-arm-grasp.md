# rmep_arm_grasp: RoboMaster EP arm pick-and-place and sorting, simulation and real robot

<!-- source: https://github.com/zl-OUC/rmep_arm_grasp -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble pick-and-place for the RoboMaster EP arm in Gazebo and on hardware (5/5 each), plus camera-based tabletop sorting with 6/6 placed in simulation. -->

ROS 2 Humble course project by a student robotics integration group for the DJI RoboMaster EP, not a competition robot. The arm picks an object at one fixed point and places it at another set point, in Gazebo and on hardware (5/5 each). A second task sorts tabletop objects by camera; only simulated sorting results are reported.

[Repository](https://github.com/zl-OUC/rmep_arm_grasp) · Python · license: Apache-2.0 · last change 2026-09-22

## What you need

- DJI RoboMaster EP with arm and gripper (real-robot runs)
- Computer with ROS 2 Humble; the author also runs it under WSL
- Gazebo Classic 11 and ros2_control
- robomaster_ros driver (git submodule, jeguzzi/robomaster_ros)
- DJI robomaster Python SDK from GitHub master, plus three patches from the repository script
- Python: numpy-quaternion, av, qrcode, numpy<2
- Real-robot sorting: a camera topic and YOLO weights from an earlier experiment

## Build and run

1. Install ROS 2 Humble, Gazebo Classic and ros2_control, then clone with `--recurse-submodules`. Without the submodule the real-robot driver folder is empty.
2. Install Python packages with `pip install numpy-quaternion av qrcode "numpy<2"`, then run `bash src/arm_grasp_sim/scripts/patch_robomaster_sdk.sh`. Rerun the script after any SDK reinstall.
3. Patch the driver with `git -C src/robomaster_ros apply ../../patches/robomaster_ros_local_fixes.patch`, then run `bash src/arm_grasp_sim/scripts/fix_rm_mesh_texture.sh`.
4. Run `source /opt/ros/humble/setup.bash`, `colcon build --symlink-install`, `source install/setup.bash`. Add `src/robomaster_ros` to `GAZEBO_MODEL_PATH`.
5. Add `install/gazebo_grasp_plugin/lib/gazebo_grasp_plugin` to `GAZEBO_PLUGIN_PATH`. On WSL also set `DISPLAY=:0 LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe`, or the camera gives no images.
6. Simulated pick-and-place: `ros2 launch arm_grasp_sim grasp_sim.launch.py`, then `ros2 run arm_grasp_sim grasp_interface` for the five-cycle test.
7. Simulated sorting: `ros2 launch arm_grasp_sim classify_sim.launch.py gui:=true`. It starts by itself and takes about 5 minutes.
8. Real robot: join the EP hotspot (robot at `192.168.2.1`), then run `bash src/arm_grasp_sim/scripts/rm_offline_test.sh`. For sorting, calibrate first, then `ros2 launch arm_grasp_sim classify_real.launch.py conn_type:=ap`.

## Where things are

| Path | What is there |
|---|---|
| `src/arm_grasp_interfaces/` | GraspCycle action definition shared by simulation and real robot |
| `src/arm_grasp_sim/scripts/grasp_controller.py` | Simulated grasp action server |
| `src/arm_grasp_sim/scripts/grasp_controller_real.py` | Real-robot server for the same action, using the driver's move_arm and gripper actions |
| `src/arm_grasp_sim/config/grasp_real.yaml` | Real-robot points A and B and the safe height |
| `src/arm_grasp_sim/config/classify_real.yaml` | Sorting calibration: cell and bin angles, arm points, camera, YOLO weights |
| `src/arm_grasp_sim/scripts/vision_classifier.py` | Object detection by contour and HSV color, or by YOLO |
| `src/arm_grasp_sim/scripts/grid_mapper.py` | Projects detections from pixels to table grid cells |
| `src/arm_grasp_sim/scripts/classify_task_node.py` | Sorting state machine: scan, plan, retry, error handling, log |
| `src/arm_grasp_sim/urdf/arm_grasp.urdf.xacro` | EP arm and chassis model for Gazebo |
| `src/gazebo_grasp_plugin/` | Third-party Gazebo plugin that attaches a gripped object to the hand |
| [`patches/`](https://github.com/zl-OUC/rmep_arm_grasp/tree/main/patches) | Local fixes to apply to the robomaster_ros submodule |
| `logs/real_machine/` | CSV trajectory logs of the five real grasps |

## Good to know

- Pick-and-place moves are short: real A x=0.20 m to B x=0.15 m, safe height 0.10 m. In the simulated test A and B are the same point. The real robot refuses targets outside the set x and z range and logs waypoints and a 10 Hz tool-point path to CSV.
- Simulated sorting on 2026-09-22 placed 6/6 (3 tennis balls, 3 water bottles) in 318 s at about 1.25x real time. Success means landing within 0.07 m of the drop point.
- The Gazebo plugin fixes the object to the hand like a weld. With the plugin disabled, friction alone placed 5/6; a tennis ball slipped out during transport. Do not read 6/6 as proof of real grip quality.
- The real-robot sorting code exists, but the README gives no results for it. Cell and bin angles, pick and drop points, camera values and YOLO weights must be set first.
- The real EP arm has no yaw joint, so the chassis turns to face each cell or bin. `use_chassis:=false` limits work to one plane in front of the arm. Measured reach is x 0.05 to 0.24 m, saturating above 0.20 m.
- Fault tests (empty cell, unknown object, missed grasp, unreachable target) passed on 2026-09-15 with older objects and bins. The README says to rerun them with `run_exceptions.sh` for the current layout.
- If the grasp plugin path is missing, Gazebo prints one load error and grasps fail silently. If xacro is run without `config_path:=controllers.yaml`, controller_manager does not start and joint states read 0.
- On WSL with software rendering, the arm meshes can crash the Gazebo render thread and stop the camera topics. `make_novis_urdf.py` generates a model without visuals as a fallback.
- The repository license is Apache-2.0. The grasp plugin and robomaster_ros are third-party code, so check their licenses separately. The README also cites some report folders that are not in the top-level file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
