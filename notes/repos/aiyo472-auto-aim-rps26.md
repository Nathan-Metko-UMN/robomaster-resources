# auto_aim_rps26: ROS 2 outpost auto-aim with partial robot aiming code (RPS, 2026)

<!-- source: https://github.com/aiyo472/auto_aim_rps26 -->
<!-- section: vision/auto-aim -->
<!-- about: RPS 2026 ROS 2 auto-aim: complete code for the three-height outpost, partial code for robots, TensorRT or OpenVINO, 82.2% hits reported in one match. -->

ROS 2 auto-aim from team RPS for the 2026 outpost, whose three armor plates sit at different heights. The outpost code, used on all RPS robot types, is described as complete. For aiming at robots, only the trajectory solver and plate selection are released.

[Repository](https://github.com/aiyo472/auto_aim_rps26) · C++ · RoboPioneers (China University of Petroleum, East China) · 2026 · license: MIT · last change 2026-12-11

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- OpenCV, Eigen3, Sophus (README lists these as examples, no versions)
- GPU option: CUDA, TensorRT, cuDNN
- CPU option: OpenVINO, for computers without a discrete GPU such as an Intel NUC
- Hikvision (Hikrobot) industrial camera, model not stated
- Serial link to the robot's embedded controller

## Build and run

1. Install the dependencies. The team's setup tutorial for NVIDIA NX computers is in a subfolder of `open_source/`.
2. For TensorRT, convert the model with your own paths: `trtexec --onnx=<path>/aim0719.onnx --saveEngine=<path>/aim0719.trt --fp16`. The README places the model in `src/rm_auto_aim/armor_detector/model/`.
3. GPU build, from the repository root: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`
4. CPU build with OpenVINO: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release -DUSE_OPENVINO=ON`
5. `build.sh` in the root can be used instead of typing the build command.
6. Load the environment: `source /opt/ros/humble/setup.bash`, then `source install/setup.bash`
7. Start: `ros2 launch rm_vision_bringup vision_bringup.launch.py`. By default it runs on an outpost test video.
8. To test with simulated detection messages, switch the source in the launch file.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_vision_bringup/` | Launch configuration; start here |
| `src/rm_auto_aim/armor_detector/` | Armor plate detection; publishes /detector/armors |
| `src/rm_auto_aim/armor_tracker/` | Target selection, EKF and outpost model; publishes /tracker/target |
| `src/rm_auto_aim/rm_angle_solver/` | Trajectory solver and gimbal firing angles |
| `src/rm_serial_driver/` | Serial link to the embedded controller |
| `src/auto_aim_interfaces/` | Custom auto-aim messages such as Armor, Target and TrackerTarget |
| `src/rm_interfaces/` | Messages shared with sentry navigation and decision code |
| `src/rm_utils/` | Filters, angle optimization, trajectory compensation |
| `src/rm_gimbal_description/` | Gimbal URDF model and coordinate frames |
| `src/filter_test/` | Custom tests and simulated data source |
| [`open_source/`](https://github.com/aiyo472/auto_aim_rps26/tree/master/open_source) | Reference material: setup tutorial and outpost shooting video |
| [`build.sh`](https://github.com/aiyo472/auto_aim_rps26/blob/master/build.sh) | Build script |

## Good to know

- Match result reported by the team: 82.2% hits by the sentry against Tongji in a quarterfinal, with the projectile count going from 272 to 158. They calculated outpost health as 1875 after a 25% defense buff.
- The team reports that its sentry can destroy the outpost in 15 s in tests at the competition venue.
- The code votes on spin direction from plate yaw across several frames, then gives the filter the fixed speed of +0.8 pi or -0.8 pi rad/s as a prior so that it converges faster.
- Firing can start when the second plate appears. The model converges once plates at all three heights have been seen.
- Known problem: a stopped outpost can be misjudged as spinning. In matches the team used a flag from embedded control for the stopped case.
- Detection works best at 3 to 5 m and gets noisier farther away. The sentry's NUC also ran 4 cameras and 2 radar or lidar units, so it used a lighter traditional detector that saw the outpost poorly.
- While the filter holds outpost data, the tracker ignores other robots. This prevents the aim from switching to a passing robot.
- For another robot, redo the camera calibration and the camera-to-gimbal transform (`odom_aim2camera`). Both are manual, and errors carry straight into the trajectory solution. The README does not document the serial protocol.
- MIT license. The README credits rm_vision, FYT2024_vision and other projects as references; the direction vote is adapted from Harbin Institute of Technology's power rune code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
