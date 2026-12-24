# Code tour: WUST awakening: C++23 auto-aim, rune, sentry and radar vision, Chongshi, 2026

<!-- source: https://github.com/WUST-RM/awakening -->
<!-- section: vision/auto-aim -->
<!-- about: C++23 onboard vision programs from WUST's Chongshi team for auto-aim, power rune, sentry decisions and radar station, using OpenVINO or TensorRT. -->

Onboard computer programs for auto-aim, power rune, sentry decisions and radar station, one executable per job. README lists an Intel NUC 1240P and an NVIDIA Orin NX 8G as tested hardware. The auto-aim chain looks complete; `hero.cpp` looks out of date and the lidar code is commented out.

[Repository](https://github.com/WUST-RM/awakening) · ChongShi (Wuhan University of Science and Technology) · 2026 · license: MIT · commit `7a0c4ba` of 2026-07-21 · [README notes](../repos/wust-rm-awakening.md)

## How it runs

1. Start: `sudo ./run.sh run standard omni true`. `src/runtime/config.hpp` maps the robot name to a file such as `config/omni.yaml`; an unknown name is used as a path. `true` turns on debug. YAML `mode` starts in `AUTO_AIM` or `AUTO_BUFF`.
2. Setup: `standard.cpp` creates the `Scheduler`, `SerialDriver`, camera, detectors, trackers and aimers, then the frame tree ODOM, GIMBAL_ODOM, GIMBAL, then CAMERA, CAMERA_CV and SHOOT. With `USE_Daedalus` and `use_sim`, a simulator replaces camera and serial.
3. Data passing: tasks are linked by tag and type through `IOPair` in `src/utils/scheduler/node.hpp`. In `hero.cpp` and `sentry.cpp`, `push_common_frame` gives each image an increasing `id` and the CAMERA_CV frame.
4. Serial input: `receive_serial` (visible in `hero.cpp` and `sentry.cpp`) parses `ReceiveRobotData`. It pushes gimbal roll, pitch and yaw into the frame tree; `hero.cpp` also shows it updating enemy color and muzzle speed.
5. Detection: `armor_detect/armor_detector.cpp` uses OpenVINO, TensorRT or plain OpenCV, chosen by `backend`. `armor_infer.cpp` decodes `TUP`, `RP`, `AT1` and `AT2` models. The color classifier is optional; so is the number classifier, except with `opencv`.
6. Tracking: `OrderedQueue` in `src/utils/buffer.hpp` puts parallel results back in frame order. `armor_track/armor_tracker.cpp` keeps two `ArmorTarget` buffers, so it can recover a lost target or follow a target switch.
7. Aim mode: `auto_aim_fsm.hpp` moves between single armor, whole car, armor pair and car center when yaw speed passes YAML thresholds for `transfer_time`. It returns to single armor whenever `target_jumped` is false.
8. Aiming: `armor_control/very_aimer.cpp` picks a plate, iterates flight time up to 10 times (stops below 1 ms change), predicts the target and solves pitch. TinyMPC is optional. It returns `GimbalCmd` with `fire_advice`; the serial send code was not shown.
9. Sentry extras: `src/runtime/sentry.cpp` adds two omnidirectional-view cameras through `ArmorOmni`, a decision module from `create_brain_mode`, and a ROS2 `cmd_vel` subscriber that sends `SendNavCmdData` over serial.
10. Debug output: with debug on, the runtime files draw targets and predicted projectile positions and write them to shared memory through `src/tasks/base/web.cpp`. `web.py` is the browser viewer. ROS2 markers and Rerun are optional.

## Read in this order

| File | What is there |
|---|---|
| README.md and run.sh | Dependencies and architecture chart (Chinese); build, rebuild, run, race (run without building) and debug (gdb) commands |
| [`src/runtime/standard.cpp`](https://github.com/WUST-RM/awakening/blob/7a0c4ba7587f6b340325940232780ef7795526c5/src/runtime/standard.cpp) | Main program for auto-aim and power rune; best starting point |
| [`src/runtime/config.hpp`](https://github.com/WUST-RM/awakening/blob/7a0c4ba7587f6b340325940232780ef7795526c5/src/runtime/config.hpp) | Robot names OMNI, SENTRY, LEG, HERO, UAV, DONG and their YAML files |
| [`config/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/config) | One YAML per robot, plus radar, map point and test configs (contents not shown to this tour) |
| [`src/utils/scheduler/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/utils/scheduler) | Task graph: `node.hpp` holds source and task nodes, `scheduler.hpp` runs them |
| [`src/utils/buffer.hpp`](https://github.com/WUST-RM/awakening/blob/7a0c4ba7587f6b340325940232780ef7795526c5/src/utils/buffer.hpp) | `SWMR`, `ResourcePool`, `OrderedQueue`, `Locked`: data sharing between threads |
| [`src/tasks/auto_aim/type.hpp`](https://github.com/WUST-RM/awakening/blob/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/auto_aim/type.hpp) | Armor classes, plate sizes, key point order, `Armor` and `Armors` |
| [`src/tasks/auto_aim/armor_detect/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/auto_aim/armor_detect) | Network and OpenCV detection, model output decoding, number and color classifiers |
| [`src/tasks/auto_aim/armor_track/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/auto_aim/armor_track) | Target state, motion model and tracker |
| [`src/tasks/auto_aim/armor_control/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/auto_aim/armor_control) | `VeryAimer`: armor choice, flight time, gimbal command, fire advice |
| [`src/tasks/base/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/base) | Trajectory solver, serial packets, wheel odometry, web output |
| [`src/tasks/auto_buff/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/src/tasks/auto_buff) | Power rune detection, tracking and aiming; sizes in `type.hpp` |
| src/runtime/sentry.cpp and src/tasks/sentry_brain/ | Sentry program and its RMUC 2026 modes; `src/runtime/nav.cpp` runs only the decision and navigation link |
| src/runtime/hero.cpp and src/tasks/eyes_of_blind/ | Hero program with a second `Blind` mode, and the video link image encoder and decoder |
| src/tasks/radar_detect/ and src/tasks/radar_io/ | Radar station car detection, map position, tracking, and referee system frames |
| [`docs/algorithm/`](https://github.com/WUST-RM/awakening/tree/7a0c4ba7587f6b340325940232780ef7795526c5/docs/algorithm) | Notes on detection, whole-car estimation, trajectory optimization and concurrent inference |

## To run it on your robot

- Robot name: add a YAML in `config/`, then a `DEFINE_CONFIG_PATH` line and a branch in `get_robot_config_path` in `src/runtime/config.hpp`. Or pass the YAML path as the first argument.
- Serial link: set `serial` `enable`, `device_name`, `baud_rate`, `char_size` and `read_buf_size` in the YAML. Match your embedded controller to `packet_typedef_receive.hpp` and `packet_typedef_send.hpp` in `src/tasks/base/`.
- Camera: set `camera` and its `camera_info` calibration in the YAML. The name passed to `create_camera` differs by program: `daheng` in `standard.cpp`, `hik` in `sentry.cpp`, `mv` in `hero.cpp`. Drivers are in `src/utils/drivers/`.
- Mounting: set `tf` `camera_in_gimbal` and `shoot_in_gimbal` in the YAML. The sentry also needs `omin_0_in_big_yaw` and `omin_1_in_big_yaw`; keep that spelling, the code reads it.
- Aiming: under `very_aimer`, set `base_yaw_offset` and `base_pitch_offset` (degrees), `max_yaw_acc`, `max_pitch_acc`, `prediction_delay`, `fire_delay_min`, `fire_delay_max` and the shooting ranges for your gimbal and shooter.
- Inference: choose `backend` and give a model whose output matches `model_type`. Input sizes are fixed in `armor_infer.cpp`: `TUP` 416x416, `RP` and `AT1` 640x640, `AT2` 768x576.
- Timing: measure `serial_send_to_image_microseconds` for your camera and serial link. `sentry.cpp` subtracts it from the receive time to stamp the gimbal pose.
- Radar station: `pixel_to_world.hpp` needs a field mesh at `mesh_path` and the camera pose in the map. `src/runtime/radar_cal.cpp` has modes 1 (edit map), 2 (save image) and 3 (draw boxes).

## Worth reusing

- `src/utils/scheduler/`: typed task graph with rate sources. `node.hpp` uses only the C++ standard library; `scheduler.hpp` was not shown.
- `src/utils/drivers/serial_driver.hpp`: serial port with automatic reopen and a write queue. Needs Boost.Asio, yaml-cpp, the logger and the scheduler.
- `src/tasks/auto_aim/auto_aim_fsm.hpp`: small aim mode switch with separate up and down thresholds. Needs yaml-cpp and the time types in `type_common.hpp`.
- `src/tasks/auto_aim/armor_detect/armor_infer.cpp`: decoders for four armor model types (`AT1` and `AT2` share one). Needs OpenCV, Eigen, yaml-cpp and `type.hpp`.
- `src/tasks/radar_io/`: CRC8, CRC16, frame packing and radar message structs. `frame.hpp` also uses `utils::to_vector` and the logger without including them.
- `src/tasks/radar_detect/pixel_to_world.hpp`: casts a pixel ray onto a field mesh to get a position. Needs Open3D, Eigen and OpenCV; it also uses `ISO3`, `CameraInfo` and the logger without including them.

## Watch out

- `hero.cpp` includes `tasks/auto_aim/debug.hpp`, which is not in the file list, and uses older debug names than `standard.cpp`. Expect build errors. It also replaces any muzzle speed above 12.2 m/s with 12.0.
- The runtime programs are near copies. On exit, `standard.cpp`, `sentry.cpp` and `hero.cpp` log a reminder 10 times to copy changes to the other programs. Fix a bug in one, then check the rest.
- ROS2 is optional only for some programs. `sentry.cpp` uses `rcl_node` outside its `USE_ROS2` guards, and `nav.cpp` has no guards. The radar `detector.cpp` always uses TensorRT, so it needs an NVIDIA GPU.
- `cmd_vel` is forwarded to serial with no speed limit or timeout in `sentry.cpp` and `nav.cpp`. Put a command timeout in the embedded controller. `linear.z` above 0 sets `turtle_state`.
- `OrderedQueue` waits for every frame `id`. If one frame is never enqueued, later frames stay in `buffer_` and tracking stops. Enqueue an empty result when detection fails.
- `SWMR` has three buffers but its index swap uses only two after the first write. A slow `read()` can copy data while it is being overwritten.
- The number classifier loads an ONNX file and README names `model/opt-1208-001.onnx`, but no `.onnx` is in the file list. README credits models to other teams, so check their licenses; the MIT license here may not cover them.
- Unfinished or fixed parts: `lidar_location.cpp` is fully commented out, `armor_obstruction_model.hpp` is empty, `pack_frame` always sends `seq` 0, and only `NO1` (hero) is treated as a large armor plate.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
