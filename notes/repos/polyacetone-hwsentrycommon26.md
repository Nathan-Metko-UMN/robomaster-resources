# HWSentryCommon26: shared ROS 2 packages for a wheel-legged sentry, Zhejiang Univ., 2026

<!-- source: https://github.com/Polyacetone/HWSentryCommon26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Shared ROS 2 Jazzy C++ packages for Hello World's 2026 wheel-legged sentry: messages, serial bridge, TF maintainer, bag recorder and launcher, without aiming or navigation code. -->

Shared C++ ROS 2 packages for the 2026 wheel-legged sentry of team Hello World, Zhejiang University. They provide messages, a serial link to the embedded controller, TF upkeep, bag recording and a common launch entry. Auto-aim, navigation and decision code is not in this repository.

[Repository](https://github.com/Polyacetone/HWSentryCommon26) · C++ · Hello World (Zhejiang University) · 2026 · license: MIT · last change 2026-08-07

## What you need

- Ubuntu 24.04 LTS (recommended)
- ROS 2 Jazzy
- Eigen3 (`libeigen3-dev`)
- Boost (`libboost-all-dev`)
- Embedded controller on a serial port that sends IMU data
- Pitch and yaw motor encoder angles for the TF tree
- Lidar with built-in IMU (frame is named `livox_imu_link`)
- External odometry and global relocalization sources

## Build and run

1. Install ROS 2 Jazzy on Ubuntu 24.04. The README suggests the FishROS install script (github.com/fishros/install).
2. Install libraries: `sudo apt install libeigen3-dev libboost-all-dev`
3. Remove services that can occupy the serial port: `sudo apt remove modemmanager brltty`
4. Give your user serial access: `sudo usermod -aG dialout username`
5. Find the port's device path, for example `3-7:1.0`: `udevadm info --query=path --name=/dev/ttyACM0`
6. Create `/etc/udev/rules.d/99-sentry-serial.rules` with your own path: `SUBSYSTEM=="tty", KERNELS=="3-7:1.0", SYMLINK+="ttySerial"`
7. Load the rule so the port appears as `/dev/ttySerial`: `sudo udevadm control --reload-rules && sudo udevadm trigger`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Polyacetone/HWSentryCommon26/blob/main/README.md) | Coordinate frames, TF tree diagram, dependencies, serial port setup (Chinese) |
| [`PROTOCOL.md`](https://github.com/Polyacetone/HWSentryCommon26/blob/main/PROTOCOL.md) | Serial protocol between onboard computer and embedded controller; the authors call it messy and for reference only |
| [`interfaces/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/interfaces) | Custom ROS 2 message definitions |
| [`serial_bridge/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/serial_bridge) | Serial communication node |
| [`tf_maintainer/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/tf_maintainer) | Node that maintains the TF tree and converts odometry messages |
| [`rosbag_recorder/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/rosbag_recorder) | Bag recording node |
| [`common_libs/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/common_libs) | Shared utility library |
| [`full_launcher/`](https://github.com/Polyacetone/HWSentryCommon26/tree/main/full_launcher) | Single launch entry point |

## Good to know

- The README gives no build command, launch command, launch file name or parameter list. Look in `full_launcher/` and the package files for these.
- Frames are right-handed: x forward, y left, z up. Yaw is rotation about z, pitch about y, roll about x.
- TF chain: map > odom > imu_world > imu_link > pitch_link > yaw_link > chassis_link. Camera, friction wheel and lidar frames are fixed to pitch_link, so the lidar moves with gimbal pitch.
- The map origin is a corner of the field map, with x along the long edge, y along the short edge and z up.
- Odometry may use either the embedded controller's IMU or the lidar's built-in IMU. `tf_maintainer` converts both to imu_world->odom before publishing to TF.
- The imu_link to imu_world attitude comes from Mahony fusion on the embedded controller. The authors chose it because it updates much faster than odometry, which helps auto-aim, and keeps both computers in one frame.
- imu_world follows the IMU's position and can rotate slowly if the IMU drifts.
- For another robot, expect to change the fixed transforms (IMU, camera, friction wheel, lidar), the udev path, and the serial protocol on one side of the link.
- MIT license. The README reports no test results, message rates or competition performance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
