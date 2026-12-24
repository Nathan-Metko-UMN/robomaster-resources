# rmua2026: autonomous drone racing code for RMUA 2026 (team not known)

<!-- source: https://github.com/cliche71/rmua2026 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: RMUA 2026 simulated drone racing code on the official ROS Noetic base, with YOLO gate detection, IMU-GPS state estimation and flight controllers; only the stock setup guide is documented. -->

A simulator entry for the RMUA 2026 autonomous drone race, built on the official ROS Noetic base package. The file list shows added drone control, YOLO gate detection and IMU-GPS state estimation. The README is only the stock setup guide, so how complete the added code is remains unknown.

[Repository](https://github.com/cliche71/rmua2026) · Python · 2026 · license: see repository · last change 2026-06-11

## What you need

- Linux PC with an Nvidia GPU and driver (the README uses Ubuntu apt commands)
- Docker CE and nvidia-container-toolkit
- ROS Noetic desktop-full and python3-catkin-tools
- Official simulator: RoboMaster/IntelligentUAVChampionshipSimulator, branch RMUA2026-01

## Build and run

1. Set up and start the official simulator from https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator/tree/RMUA2026-01
2. Install Docker, `nvidia-container-toolkit` and ROS Noetic on the host with the apt commands in `README.md`.
3. Go to the `basic_dev` folder of this repository. The README still shows the path of the official base repository.
4. Build the image: `docker build -t basic_dev .`
5. Start the container: `./run_basic_dev.sh`. The README describes this as the check that the program receives simulator data.
6. To submit, export the image: `docker image save [image:TAG] > test.tar`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cliche71/rmua2026/blob/RMUA2026/README.md) | Stock setup guide with the simulator topics, services and drone parameters |
| [`basic_dev/Dockerfile`](https://github.com/cliche71/rmua2026/blob/RMUA2026/basic_dev/Dockerfile) | Container build file for the submission image |
| [`basic_dev/models/gate_v1_full.pt`](https://github.com/cliche71/rmua2026/blob/RMUA2026/basic_dev/models/gate_v1_full.pt) | Gate detection model weights |
| [`basic_dev/src/basic_dev/launch/gate_pipeline.launch`](https://github.com/cliche71/rmua2026/blob/RMUA2026/basic_dev/src/basic_dev/launch/gate_pipeline.launch) | Launch file for the gate perception pipeline |
| [`basic_dev/src/basic_dev/scripts/yolo_gate_pose_keypoint_pnp.py`](https://github.com/cliche71/rmua2026/blob/RMUA2026/basic_dev/src/basic_dev/scripts/yolo_gate_pose_keypoint_pnp.py) | One of three YOLO gate pose scripts; by its name, uses keypoints and PnP |
| [`basic_dev/src/basic_dev/scripts/gate_poly_planner.py`](https://github.com/cliche71/rmua2026/blob/RMUA2026/basic_dev/src/basic_dev/scripts/gate_poly_planner.py) | Gate planner script, polynomial by its name |
| [`basic_dev/src/imu_gps_odometry/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/imu_gps_odometry) | IMU-GPS state estimation with an error-state Kalman filter (`eskf.cpp`) |
| [`basic_dev/src/rotors_control/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/rotors_control) | Lee position controller, with gain files in `resource/` |
| [`basic_dev/src/controller/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/controller) | Separate PD controller with a test launch file |
| [`basic_dev/src/odometry/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/odometry) | Odometry package with keyframe and map manager code |
| [`basic_dev/src/basic_dev/launch/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/basic_dev/launch) | Test launch files for hover, trajectory step, rotor PWM and ESKF |
| [`basic_dev/src/airsim_ros/`](https://github.com/cliche71/rmua2026/tree/RMUA2026/basic_dev/src/airsim_ros) | ROS messages and services for the AirSim simulator |

## Good to know

- The README does not mention the team's own code. It gives no launch order, tuning steps, model training data, detection accuracy or race results, so expect to read the source.
- This is simulator code for a drone race, not firmware for a RoboMaster arena drone.
- The simulator provides front and rear left/right camera images, IMU, lidar, and GPS with a noisy attitude. Control goes through body-frame velocity or direct rotor PWM commands. The README says the stock example does not include velocity control.
- Simulated drone: 0.9 kg, 0.18 m from motor to body center, maximum rotor speed 11079.03 rpm. The README also lists inertia, lift and torque coefficients, and the calibration board: 8 x 11 inner corners, 0.06 m squares.
- PWM channel order: 0 front right, 1 rear left, 2 front left, 3 rear right.
- Submission rules: do not set `ROS_IP` or `ROS_MASTER_URI` in the image, start the program automatically with the container, and use no GUI such as X11.
- The competition server only opens topics named in the rule manual. Other topics are for debugging, so check that your code does not rely on them, for example the ground-truth pose.
- Three gate pose scripts and two controller packages sit side by side. The README does not say which ones the final entry used.
- GitHub does not recognize the license type (NOASSERTION). Read the `LICENSE` file before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
