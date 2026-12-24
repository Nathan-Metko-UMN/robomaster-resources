# Code tour: IntelligentUAVChampionshipBase: RMUA 2026 drone racing starter kit, by RoboMaster

<!-- source: https://github.com/RoboMaster/IntelligentUAVChampionshipBase -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Official ROS Noetic starter code for the RMUA 2026 simulated drone race, with IMU/GPS fusion, a PD motor controller, stereo visual odometry and Docker packaging. -->

ROS Noetic C++ example nodes for a simulated racing drone, run on a Linux PC and packed into a Docker image for submission. They cover topic access, IMU/GPS fusion, a PD motor controller and stereo visual odometry. It is a set of examples: no planner or gate detection appears in the source shown.

[Repository](https://github.com/RoboMaster/IntelligentUAVChampionshipBase) · DJI RoboMaster (official) · 2026 · license: not stated · commit `f23cd23` of 2026-04-21 · [README notes](../repos/robomaster-intelligentuavchampionshipbase.md)

## How it runs

1. Start the separate simulator first (README links the `RMUA2026-01` branch). It provides the `/airsim_node/...` topics and services. `README.md` covers Docker, ROS and image export.
2. Smoke test: `basic_dev.cpp` builds `BasicDev`, subscribes to `/airsim_node/drone_1/debug/pose_gt` and `/airsim_node/drone_1/gps`, and logs both. IMU, lidar and camera subscriptions are present but commented out.
3. Control demo: `controller_test.launch` starts two nodes, `imu_gps_odometry` and `controller_test`. The stereo `odometry` node is not part of this launch.
4. `imu_gps_odometry.cpp` ignores IMU data until `/airsim_node/initial_pose` arrives and `ErrorStateKalmanFilter::Init` runs. Then each IMU message runs `Predict`. Each GPS pose runs `correct`, even before initialization.
5. `eskf.cpp` keeps a 15-value error state: position, velocity, orientation, gyro bias, accelerometer bias. `imu_cb` in `imu_gps_odometry.cpp` publishes the result as `nav_msgs/Odometry` on `/eskf_odom`.
6. `odom_cb` in `controllerTest.cpp` skips the first 999 messages, converts NED data to a forward-left-up frame relative to the start pose, and fills the 12-value vectors `X_real` and `X_des`.
7. `UAVLinearController::execute` in `PDcontroller.cpp` turns height error into thrust and x/y error into velocity, acceleration, tilt and torque. It adds yaw torque, then inverts a 4x4 motor matrix to get four PWM values from 0.1 to 1.0.
8. `controllerTest.cpp` publishes `airsim_ros::RotorPWM` on `/airsim_node/drone_1/rotor_pwm_cmd` while the drone is less than 3.0 m forward of its start.
9. Separate demo: `odometry.launch` runs `odometry.cpp`, which pairs left and right front images by exact timestamp, tracks features, and solves the camera pose with g2o in `estimatePoseOnly`.
10. `mapmanager.cpp` computes depth for new keyframe features with CUDA stereo matching and adds them to `m_global_PCL`. `odometry.cpp` publishes `/display_image` and `/local_map_pcl`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/README.md) | Setup commands, submission rules, topic and service list, motor order, drone mass, inertia and motor constants, calibration board size |
| [`basic_dev/src/basic_dev/src/basic_dev.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/basic_dev/src/basic_dev.cpp) | Simplest node: how to subscribe to each sensor and create the takeoff, land and reset clients |
| basic_dev/src/airsim_ros/msg and srv | Simulator message and service definitions, including `VelCmd`, `RotorPWM`, `PoseCmd`, `Takeoff`, `Land`, `Reset` (contents not shown to me) |
| [`basic_dev/src/controller/launch/controller_test.launch`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/controller/launch/controller_test.launch) | Starts the state estimator and PWM controller together |
| [`basic_dev/src/imu_gps_odometry/src/imu_gps_odometry.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/imu_gps_odometry/src/imu_gps_odometry.cpp) | Estimator node: filter noise settings, subscriptions, `/eskf_odom` output |
| [`basic_dev/src/imu_gps_odometry/src/eskf.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/imu_gps_odometry/src/eskf.cpp) | Error-state Kalman filter: `Init`, `Predict`, `correct` |
| [`basic_dev/src/controller/src/controllerTest.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/controller/src/controllerTest.cpp) | Controller node: frame conversion, hard-coded target, unfinished path selection, PWM publishing |
| [`basic_dev/src/controller/include/PDcontroller.hpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/controller/include/PDcontroller.hpp) | Drone constants, PD gains and limits |
| [`basic_dev/src/controller/src/PDcontroller.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/controller/src/PDcontroller.cpp) | Cascaded PD control law and motor mixing |
| [`basic_dev/src/odometry/src/odometry.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/odometry/src/odometry.cpp) | Stereo visual odometry node: camera parameters, IMU integration, image callback, g2o pose solve (middle part not shown to me) |
| [`basic_dev/src/odometry/src/mapmanager.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/odometry/src/mapmanager.cpp) | Keyframe store, CUDA stereo depth, lens distortion helpers, background optimizer thread |
| [`basic_dev/src/odometry/src/keyframe.cpp`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/src/odometry/src/keyframe.cpp) | `KeyFrame` constructors and corner detection: up to 400 corners, 20 px minimum spacing |
| [`basic_dev/Dockerfile`](https://github.com/RoboMaster/IntelligentUAVChampionshipBase/blob/f23cd23ec07825372baf05a6dc33f98e5bdcb7aa/basic_dev/Dockerfile) | Submission image build (contents not shown to me) |
| basic_dev/run_basic_dev.sh and basic_dev/setup.bash | README uses `run_basic_dev.sh` to start the container; neither script was shown to me |

## To run it on your robot

- `PDcontroller.hpp`: set `m_mass` (0.9 kg), `m_armlength` (0.18 m), `m_Ixx`/`m_Iyy`/`m_Izz` (kg m^2), `m_Ct`, `m_Cq` and `m_Fmax` (about 12.54 N per motor).
- `PDcontroller.hpp`: retune all `m_Kp*` and `m_Kd*` gains. The D terms use raw error differences with no time step, so they also change with the `/eskf_odom` rate.
- `PDcontroller.cpp`: matrix `M` assumes an X layout with motors 0 front right, 1 rear left, 2 front left, 3 rear right. Change its signs for another motor order or spin direction.
- `controllerTest.cpp`: replace the fixed `X_des` (1.0 m forward, 1.0 m left, 0.5 m up from the start, yaw 0) with planner output, and remove the 3.0 m publish limit. `execute` reads only x, y, z and yaw (indices 0, 1, 2, 8) from `X_des`.
- `imu_gps_odometry.cpp`: set the filter constructor values for your sensors: gravity -9.81083 m/s^2, GPS position noise 5.0 m, orientation noise 1.0 rad, gyro noise 0.00143, accelerometer noise 0.0386.
- `eskf.cpp`: `Predict` only accepts IMU intervals from 0.005 to 0.015 s. Change these limits if your IMU does not run near 100 Hz.
- `odometry.cpp` and `odometry.hpp`: replace camera intrinsics, distortion and the 0.301922 m stereo baseline. `mapmanager.cpp` hard-codes `0.301922 * 833.8` again in the depth formula.
- All node sources: topic names are fixed under `/airsim_node/`. Rename or remap them for another simulator or a real drone. `odometry.cpp` also reads `/airsim_node/drone_1/pose`, which the README does not list.

## Worth reusing

- `ErrorStateKalmanFilter` (`eskf.hpp`, `eskf.cpp`): IMU plus GPS pose fusion with no ROS calls. Needs Eigen. Fix the issues listed under watch first.
- `UAVLinearController` (`PDcontroller.hpp`, `PDcontroller.cpp`): quadrotor PD control and motor mixing. Needs only Eigen.
- Frame conversion in `odom_cb` (`controllerTest.cpp`): NED pose, velocity and body rates to a forward-left-up frame relative to the start pose. Needs Eigen.
- `BasicDev` (`basic_dev.cpp`): template for simulator subscribers and service clients. Needs `airsim_ros`, `cv_bridge`, `image_transport` and PCL.
- `estimatePoseOnly` (`odometry.cpp`): camera pose from 3D-2D matches with outlier rejection. Needs g2o with CHOLMOD, and is tied to the global `g_map_manager`.
- `MapManager::liftProjective` and `distortion` (`mapmanager.cpp`): iterative lens undistortion. Needs Eigen. `liftProjective` always uses the left camera intrinsics.

## Watch out

- `imu_cb` in `imu_gps_odometry.cpp` ignores the return value of `Predict`. After a rejected IMU interval it publishes uninitialized pose and velocity on `/eskf_odom`, which the controller then uses.
- `eskf.cpp` and `odometry.cpp` divide by the rotation angle `phi_norm` with no zero check. If the average of the last two gyro readings is exactly zero, the pose becomes NaN.
- Path following is unfinished in `controllerTest.cpp`: `globalPaths` is never filled, `globalPath` is never read, and `ps[ps.size()-i]` would read past the end when `i` is 0.
- `controllerTest.cpp` never calls takeoff (commented out) and stops sending PWM once the drone is 3.0 m forward. It has no landing, timeout or lost-data handling.
- `PDcontroller.cpp` compares start-frame velocity targets with body-frame velocity and rotates by target yaw, not measured yaw. This only holds when the drone's yaw stays near 0.
- Velocity topics disagree: README says `/airsim_node/drone_1/vel_body_cmd`, `basic_dev.cpp` advertises `airsim_node/drone_1/vel_cmd_body_frame` and never publishes. Its `land_client` also uses the `Takeoff` type.
- `odometry.cpp` calls `exit(0)` on a zero timestamp field or under 8 matches, and adds artificial noise to IMU data. The optimizer thread in `mapmanager.cpp` only prints its result and reads keyframes without a lock.
- Submission: do not set `ROS_IP` or `ROS_MASTER_URI`, start automatically, use no GUI. Only topics in the rules manual are open on the server. A `LICENSE` file exists, but its text was not shown to me.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
