# Code tour: engineer-amorph: two-arm engineer robot control and vision, Xidian IRobot, 2026

<!-- source: https://github.com/XDU-IRobot/engineer-amorph -->
<!-- section: embedded/engineer-control -->
<!-- about: Xidian IRobot 2026 engineer robot code: STM32H7 firmware for two 6-joint arms and a swerve chassis, Jetson energy unit vision, MoveIt pick planning and custom controllers. -->

Control stack for a two-arm engineer robot: STM32H7 firmware for two 6-joint arms, a three-module swerve chassis and a gimbal; ROS 2 vision and MoveIt planning on a Jetson; and several custom controllers. Clone with submodules and Git LFS. The automatic pick only plans a trajectory and does not execute it.

[Repository](https://github.com/XDU-IRobot/engineer-amorph) · IRobot (Xidian University) · 2026 · license: not stated · commit `62ecf26` of 2026-12-09

## How it runs

1. `src/stm32/chassis/app/main.cc`: `AppMain` builds `SharedResources`, two `Arm` objects, `Chassis`, `Gimbal` and `Orchestrator` in the static pool `g_static_pool`, then starts `TimerTaskScheduler` on `htim13`.
2. `src/stm32/chassis/app/bsp/timer_task_scheduler.hpp` runs every task inside that timer interrupt: AHRS 1000 Hz, chassis 500 Hz, arms 300 Hz, gimbal 250 Hz, fast IO 125 Hz, slow IO 50 Hz, client 45 Hz, UI 28 Hz.
3. `src/stm32/chassis/app/main.cc`: `FastIoLoop125hz` reads the remotes and ticks `Orchestrator`. The main loop runs `cli::Process()`, services `left_can`, `right_can`, `comm_can` and `mcp_can`, and recovers the MCP2515 CAN chip.
4. `src/stm32/chassis/app/main.cc`: `ClientLoop45hz` fills `RobotTelemetry` with joint positions, gripper states, online flags and temperatures. Joints go to the Jetson by `FeedbackJs`; the full packet goes out on `vt_link_serial`.
5. `src/stm32/amorph_custom_controller/app/src/main.cc`: in a 250 Hz loop, the left unit reports 6 joint angles and 3 buttons to the right unit, which merges both into `CustomControllerCommand` and sends it on `huart6` at 25 Hz.
6. `src/custom_controller/t265/t265_custom_ctrl/main.py` is a second controller type: it reads a T265 camera pose and two buttons, then sends `CartesianCustomControllerCommand` on `/dev/ttyAMA1` at 115200 baud about every 35 ms.
7. `src/jetson/amorph_bringup/launch/all.launch.py` starts the Jetson side: the C++ vision node with AprilTag detection, the G336L camera, `rsp_jsp.launch.py` and `master.launch.py`.
8. `src/jetson/amorph_vision_cpp/src/eu_locator_node.cc`: `OnFrame` segments energy units with YOLO on TensorRT, gets each pose by PCA, refines position by ICP, tracks with `Sort3DTracker`, and publishes TF and `eu_detections`.
9. `src/jetson/amorph_master/src/single_pick_node.cc`: a message on `single_pick_trigger` selects the nearest energy unit, uses the fitted rack plane, and plans pregrasp, grasp, 15 cm extraction and return for the left arm.
10. `src/jetson/amorph_transport/src/node.cc` reads both arms from the STM32 over `can0` and publishes `/joint_states` at 45 Hz. Its entry in `all.launch.py` is commented out.

## Read in this order

| File | What is there |
|---|---|
| [`src/stm32/chassis/app/main.cc`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/main.cc) | Robot firmware entry: object creation, task rates, telemetry packet, main loop. Start here. |
| [`src/stm32/chassis/app/arm/config.hpp`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/arm/config.hpp) | `ArmConfig::MakeLeft` and `MakeRight`: motor IDs, zero offsets, PD gains, joint limits, gravity parameters, remote channels. |
| [`src/stm32/chassis/app/arm/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/arm) | Arm control code (17 files). Only `config.hpp` was visible for this tour. |
| [`src/stm32/chassis/app/chassis/config.hpp`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/chassis/config.hpp) | `ChassisConfig`: size, IDs and zero offsets of the front, left and right swerve modules. |
| [`src/stm32/chassis/app/gimbal/config.hpp`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/gimbal/config.hpp) | `GimbalConfig`: IMU node ID, pitch motor ID, yaw zero, servo values, camera lift gains. |
| [`src/stm32/chassis/app/orchestrator/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/orchestrator) | Robot-level state machine. `main.cc` shows states such as `kNormal`, `kRetracted`, `kEnabling` and `kFault`. Source not visible here. |
| [`src/stm32/chassis/app/bsp/timer_task_scheduler.hpp`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/chassis/app/bsp/timer_task_scheduler.hpp) | Multi-rate scheduler on one hardware timer, with run-time statistics per task. |
| [`src/stm32/amorph_custom_controller/app/src/main.cc`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/amorph_custom_controller/app/src/main.cc) | Two-unit joint-angle custom controller on STM32F4, with left (slave) and right (master) builds. |
| [`src/stm32/custom_ctrl_imu/app/main.cc`](https://github.com/XDU-IRobot/engineer-amorph/blob/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/stm32/custom_ctrl_imu/app/main.cc) | STM32F4 IMU board: BMI088 plus Mahony filter, sends `schema::EulerAngle` on CAN2 at 1 kHz. |
| [`src/custom_controller/t265/t265_custom_ctrl/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/custom_controller/t265/t265_custom_ctrl) | Python custom controller using a T265 tracking camera, buttons and an SSD1306 OLED display. |
| [`src/jetson/amorph_bringup/launch/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_bringup/launch) | ROS 2 launch files. `all.launch.py` is the full start; others cover cameras, AprilTag and calibration. |
| [`src/jetson/amorph_vision_cpp/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_vision_cpp) | Current C++ energy unit locator. `ros_params.hpp` lists every parameter with its default. |
| [`src/jetson/amorph_vision/amorph_vision/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_vision/amorph_vision) | Python version of the same pipeline: `eu_locator_v3_node.py` and `tracker_sort_3d.py`. Easier to read first. |
| [`src/jetson/amorph_master/src/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_master/src) | `single_pick_node.cc` plans the pick; `eu_plane_node.cc` only fits and shows the rack plane. |
| [`src/jetson/amorph_v5_moveit_config/config/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_v5_moveit_config/config) | MoveIt setup for groups `arm_l` and `arm_r`: joint limits, TRAC-IK, OMPL and Pilz limits. |
| [`src/jetson/amorph_kinematics/src/`](https://github.com/XDU-IRobot/engineer-amorph/tree/62ecf260a6de473eb5d0019b42d1e748d04481b5/src/jetson/amorph_kinematics/src) | RViz tools for the left arm: `fk_node.cpp` draws the end pose, `ik_node.cpp` solves IK from a draggable marker. |

## To run it on your robot

- Arm motors, `src/stm32/chassis/app/arm/config.hpp`: set `can`, `master_id`, `slave_id`, `p_max`, `v_max`, `t_max`, `j6_motor_id`, and each `reverse` and `zero_offset`. The j6 zeros are raw encoder counts (2792 left, 6616 right).
- Arm tuning, same file: `pd_params`, `joint_limits`, `trajectory_limiters`, `cartesian_limit`, and gravity values `b1` = 1.623, `b2` = 0.721. `src/offline/capture_data_serial.py` logs data to fit them, but the firmware sender is commented out.
- Chassis, `src/stm32/chassis/app/chassis/config.hpp`: `kine_base_len` 0.39, `kine_height` 0.4 (units not stated), steer and wheel IDs 1 to 3, and steer zeros 3080 (front), 7885 (left) and 1729 (right) of 8191 counts.
- Gimbal, `src/stm32/chassis/app/gimbal/config.hpp`: `imu_node_id` 8, `pitch_motor_id` 4, yaw zero 4936 counts, `servo_mid_angle` 600, `servo_move_time_ms` 350, and lift gains 30 and 1.5.
- Board wiring, `src/stm32/chassis/Core/Inc/main.h`: power switches on PC13 to PC15, MCP2515 chip select on PE15 and interrupt on PD10. The referee protocol version is `kNewV120` in `app/global_config.hpp`.
- Vision, `ros_params.hpp` and `eu_locator_cpp.launch.py`: camera topics, 640 x 640 input, confidence 0.85, class `energy_unit`. Replace `best.engine` and `energy_unit.ply` for a different object.
- Pick geometry, constants in `single_pick_node.cc`: links `l6_l`, `l_gripper_l_l`, `l_gripper_r_l`, tag frame `tag36h11:1`, grasp depth 0.10 m, approach 0.07 m, extraction 0.15 m. Tag size is 0.064 m in `apriltag.yaml`.
- Arm model: replace the URDF packages in `src/jetson/urdf/`, the MoveIt files, and link lengths `a2` = 0.4235 m and `d4` = 0.587 m in `fk_node.cpp` and `ik_node.cpp`. Joint names are also fixed in `amorph_transport/src/node.cc`.

## Worth reusing

- `timer_task_scheduler.hpp`: runs up to 10 tasks from one timer, spreads their phases and measures run time. Needs STM32 HAL, ETL and the Cortex-M DWT counter.
- `ros_params_manager.hpp`: turns a C++ struct into declared ROS 2 parameters. Needs `rclcpp` and Boost.PFR. Its update callback reads `get_parameter`, which likely still holds the old value; use the passed one.
- `tracker_sort_3d.py`: 3D multi-object tracker with a Kalman filter and Hungarian matching, up to 8 tracks. Needs only NumPy and SciPy.
- `packet_builder.py`: builds the 39-byte referee frame for command `0x0302` (30-byte payload, CRC8 and CRC16). Pure Python, no dependencies.
- `src/stm32/chassis/app/ui/TaskScheduler.hpp`: `UITaskScheduler` sends one UI item per call, static items first, to stay within the referee UI rate. Needs ETL.
- `eu_locator_node.cc` pipeline: mask, PCA axis, translation-only ICP, run in parallel per object. Needs a depth camera, TensorRT, OpenMP and a PLY model.

## Watch out

- `single_pick_node.cc` allows all link collisions while planning, because the gripper and wrist overlap in the URDF. Its trajectories are not collision-checked. Fix this before executing any of them.
- `eu_locator_cpp.launch.py` passes `engine_path`, but the node declares `model.engine_path`. The launch argument therefore appears to have no effect, and the default `best.engine` is loaded.
- The same launch file sets `tracking.min_hits` to 20 and `tracking.process_var` to 1.0, while `ros_params.hpp` has 3 and 5.0. Behavior depends on how the node is started.
- In the chassis `main.cc`, the video link remote's `trigger` reboots the MCU at once, with no check of robot state. `pause_button` puts the chassis and gimbal in `kNoForce` and restarts the MCP2515.
- `control_loop_dt` in `chassis/config.hpp` is 0.02 s, but the chassis task runs at 500 Hz (0.002 s). Check how it is used before changing gains or rates.
- Right arm limits for j2 and j3 are +/-2 pi rad, while the left arm uses 0 to pi and -pi to 0. The right arm has almost no soft protection on those joints.
- Unfinished parts: `custom_ctrl_input/app/main.cc` is an empty test loop, and `ClientLoop45hz` always sends zeros in `rf.eud` because the code that copied Jetson vision data is commented out.
- No license is stated, and the legacy `setup.py` still says TODO. That legacy package is also named `amorph_vision`, like the newer one, so building both in one workspace may conflict.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
