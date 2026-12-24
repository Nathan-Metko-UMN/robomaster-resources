# McMaster YOLOv7 training setup with trained model weights

<!-- source: https://github.com/macrobomaster/cv-yolov7 -->
<!-- section: vision/deployment -->
<!-- about: Known problems and fixes from the issue threads of macrobomaster/cv-yolov7. -->

YOLOv7 fork with a CUDA fix, custom training configs, and camera scripts with a Kalman filter. README covers Windows and Conda setup, dataset split and training commands. Uploaded weights have YOLOv5-style file names (v5n, v5_s).

[Repository](https://github.com/macrobomaster/cv-yolov7) · Jupyter Notebook · MAC RoboMaster (McMaster University) · license: GPL-3.0 · last change 2023-12-01

## Known problems and fixes

- **Jetson TX2 only runs the PyTorch model; how to get faster inference with ONNX or TensorRT?** The team reported about 20 fps after moving to ONNX, then 40 fps on the TX2 with DeepStream. The ONNX model was also run on the TX2 with a live camera. No conversion commands were given. ([issue 26](https://github.com/macrobomaster/cv-yolov7/issues/26))
- **Reflashing a Jetson TX2 with JetPack fails from a Jetson Nano and from Ubuntu 22** JetPack flashing does not run on an aarch64 Linux host such as a Nano, and SDK Manager reported Ubuntu 22 as unsupported. An Ubuntu 18 PC froze at random, so the flash never finished. They switched to a Jetson Nano; a TX2 was in use later (issue 26), but no fix is given. ([issue 14](https://github.com/macrobomaster/cv-yolov7/issues/14))
- **Which small YOLO model gives better fps when the target is a Jetson TX2?** yolov5n gave a stable 30+ fps with a peak of 58 fps, but the thread does not say on which hardware. yolov5s was also faster, but its classification needed work. They advise training data with varied lighting, exposure, robot pose and camera, as cameras differed. ([issue 5](https://github.com/macrobomaster/cv-yolov7/issues/5))
- **Is predicting target motion from the last 10 frames better than a Kalman filter?** No. After testing, the 10-frame method was less efficient and less accurate than the Kalman filter, so the team kept the Kalman filter. ([issue 21](https://github.com/macrobomaster/cv-yolov7/issues/21))
- **Does porting Python YOLO detection (20 to 23 fps) to C++ raise the frame rate?** Probably little: a team member passed on advice that Python and C++ differ by only 1 to 2 fps. The task list instead calls CUDA optimization mandatory on the TX2. Suggested, not confirmed by a benchmark in the thread. ([issue 9](https://github.com/macrobomaster/cv-yolov7/issues/9))
- **How to run the rmua19_gazebo_simulator in Docker and drive a robot in it?** Base image osrf/ros:humble-desktop plus ignition-fortress and ros-humble-ros-gz. Run colcon build, then ros2 launch rmua19_gazebo_simulator standard_robot_a_test.launch.py. xmacro from pip may be needed. Drive by publishing geometry_msgs/msg/Twist to /red_standard_robot1/cmd_vel. ([issue 27](https://github.com/macrobomaster/cv-yolov7/issues/27))
- **Axis directions differ between CV code and remote controller when sending speeds to the C board** CV uses +x right, +y up; the controller uses +x up, +y left. CvCmd_Heartbeat in CvCmdApi.py swaps x and y for gimbal and chassis, then sets chassis_speed_y = -chassis_speed_x. As quoted, that overwrites the swapped y value, so test sideways motion and signs before reuse. ([issue 22](https://github.com/macrobomaster/cv-yolov7/issues/22))
- **Who has to implement the custom pilot UI, the vision side or the control side?** Mostly the control side: UI graphics are messages sent to the referee system over USART, as described in the Referee System Serial Port Protocol Appendix. They also planned to check differences between protocol versions 1.0 and 1.3. Suggested, not confirmed. ([issue 36](https://github.com/macrobomaster/cv-yolov7/issues/36))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
