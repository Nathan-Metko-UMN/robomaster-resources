# IntelligentUAVChampionshipBase: official RMUA drone racing starter kit (RoboMaster, 2026)

<!-- source: https://github.com/RoboMaster/IntelligentUAVChampionshipBase -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Official ROS Noetic and Docker starter kit for the simulated RMUA 2026 drone race, with simulator topics, drone parameters and submission rules; velocity control is not included. -->

RoboMaster's official ROS Noetic workspace for the autonomous drone racing contest, which runs in a simulator. It shows how to exchange data with the simulated drone and how to package your control program as the Docker image you submit. It is a starting point, not a finished racing stack.

[Repository](https://github.com/RoboMaster/IntelligentUAVChampionshipBase) · C++ · DJI RoboMaster (official) · 2026 · license: see repository · last change 2026-04-21 · **[Code tour](../code-tours/robomaster-intelligentuavchampionshipbase.md)**

## What you need

- Ubuntu with ROS Noetic (`ros-noetic-desktop-full`) and `python3-catkin-tools`
- NVIDIA GPU with driver already installed
- Docker (`docker-ce`) and `nvidia-container-toolkit`
- Separate simulator: RoboMaster/IntelligentUAVChampionshipSimulator, branch or tag `RMUA2026-01`

## Build and run

1. Set up and start the simulator from RoboMaster/IntelligentUAVChampionshipSimulator at `RMUA2026-01`.
2. Install Docker, `nvidia-container-toolkit` and ROS Noetic; the README lists the apt commands. Add your user to the `docker` group, then log out and back in.
3. Go to the workspace: `cd /path/to/IntelligentUAVChampionshipBase/basic_dev`
4. Build the example image: `docker build -t basic_dev .`
5. Start the container with `./run_basic_dev.sh`. It works if the program receives data from the simulator.
6. Write and test your own ROS package on the host first, then edit `Dockerfile` to include it and rebuild the image.
7. Export the submission file: `docker image save [image:TAG] > test.tar`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/RMUA2026/README.md) | Setup commands, submission rules, topic and service list, drone parameters (Chinese) |
| [`basic_dev/Dockerfile`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/RMUA2026/basic_dev/Dockerfile) | Image definition to adapt for your submission |
| [`basic_dev/run_basic_dev.sh`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/RMUA2026/basic_dev/run_basic_dev.sh) | Script that starts the example container |
| [`basic_dev/src/basic_dev/src/basic_dev.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/RMUA2026/basic_dev/src/basic_dev/src/basic_dev.cpp) | Source of the `basic_dev` example package |
| [`basic_dev/src/airsim_ros/`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/tree/RMUA2026/basic_dev/src/airsim_ros) | Message and service definitions, including `RotorPWM.msg`, `VelCmd.msg` and `Takeoff.srv` |
| [`basic_dev/src/controller/`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/tree/RMUA2026/basic_dev/src/controller) | Controller package with `PDcontroller.cpp`, a test node, a launch file and `Splines.txt` |
| [`basic_dev/src/imu_gps_odometry/`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/tree/RMUA2026/basic_dev/src/imu_gps_odometry) | IMU and GPS odometry package, with `eskf.cpp` |
| [`basic_dev/src/odometry/`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/tree/RMUA2026/basic_dev/src/odometry) | Odometry package with keyframe and map manager sources, a launch file and an RViz config |

## Good to know

- Submission rules: the program must start by itself when the container starts, must not use a GUI such as X11, and must not set `ROS_IP` or `ROS_MASTER_URI`, because the server assigns the IP address and could not connect.
- Sensor topics under `/airsim_node/drone_1/`: front and back stereo cameras (`front_left/Scene`, `back_left/Scene` and the right-hand pair), `imu/imu`, `lidar`, and `gps`, which includes a pose with error.
- The start pose is on `/airsim_node/initial_pose` and the finish position on `/airsim_node/end_goal`. Services: `/airsim_node/drone_1/takeoff`, `/airsim_node/drone_1/land` and `/airsim_node/reset`.
- The contest server opens only the topics named in the rule manual. Others are for debugging, so check the manual before relying on any topic, including ground truth on `debug/pose_gt`.
- Motor control: `/airsim_node/drone_1/rotor_pwm_cmd` (0 front right, 1 rear left, 2 front left, 3 rear right). Velocity control on `/airsim_node/drone_1/vel_body_cmd` is not in the example; write it using the simulator's `VelCmdmsg` folder.
- Drone model: mass 0.9 kg, motor to body center 0.18 m, inertia Ixx 0.0046890742, Iyy 0.0069312, Izz 0.010421166 (units not given), maximum 11079.03 rpm.
- Motor lift coefficient is 0.000367717 and reaction torque coefficient is 4.888486266072161e-06, both without units. The calibration board has 8 x 11 inner corners and 0.06 m squares.
- The README does not explain the `controller`, `imu_gps_odometry` or `odometry` packages, and gives no performance results or host build steps outside Docker.
- GitHub does not recognize the license as a standard one (NOASSERTION). Read `LICENSE` before reusing code.

## Known problems and fixes

- **docker build -t basic_dev . fails while catkin builds /basic_dev/src (ROS Noetic, Python 3.8.10)** The stock OpenCV lacks opencv_contrib. In the Dockerfile, clone opencv and opencv_contrib, run cmake -DOPENCV_EXTRA_MODULES_PATH=../../opencv_contrib/modules -DWITH_CUDA=ON .., then make and make install before building the workspace. ([issue 5](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/issues/5))
- **./run_kbctrl.sh opens no window and repeats "[PIDPositionController] Waiting for odometry!"** Check that the topic /airsim_node/drone_1/debug/pose_gt is actually being received. Issue 4 (drone takes off, then hovers and ignores control) was pointed to the same answer. ([issue 3](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/issues/3))
- **Keyboard stops working system-wide after starting the keyboard control sample** The sample grabs keyboard events. Press Esc to release the keyboard; no forced shutdown is needed. The readme mentions this. ([issue 3](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/issues/3))
- **How do you make the drone take off?** Call the takeoff service. basic_dev.cpp contains a description of how to do it. ([issue 6](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/issues/6))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
