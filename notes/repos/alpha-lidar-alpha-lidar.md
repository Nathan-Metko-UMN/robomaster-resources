# alphaLiDAR: panoramic LiDAR spun by a GM6020 motor (MobiCom 2024)

<!-- source: https://github.com/Alpha-LiDAR/alpha_lidar -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Known problems and fixes from the issue threads of Alpha-LiDAR/alpha_lidar. -->

Spins a Hesai XT-16 LiDAR with a GM6020 motor for a panoramic view and corrects motion distortion. Has STEP parts, EasyEDA boards, STM32F103 firmware hex, ROS 1 code and test bags. Livox MID360 is an option, but has no mount file.

[Repository](https://github.com/Alpha-LiDAR/alpha_lidar) · C++ · license: MIT · last change 2025-11-12

## Known problems and fixes

- **FAST-LIO2, Point-LIO and IG-LIO do not run correctly on the alphaLiDAR dataset** The LiDAR rotates fast from the start of the bag, which makes initialization hard for other methods. Use the repo's code, which has non-static initialization, and check the initial LiDAR-IMU extrinsics. Other SLAM methods probably also need the motor encoder data fused. ([issue 1](https://github.com/Alpha-LiDAR/alpha_lidar/issues/1))
- **What is missing if you want to rebuild the hardware?** A user lists: exact slip ring model, PCB parts list, Livox mounts, details of the red IMU board, and STM32 source. Another user warns that a slip ring with 22 mm outer diameter does not fit the motor's 18 mm hollow shaft. Not resolved in the thread. ([issue 16](https://github.com/Alpha-LiDAR/alpha_lidar/issues/16))
- **Which slip ring and 24V battery does it use?** A Senring slip ring, 12-line version, and any off-the-shelf 24V lithium-ion battery that can supply at least 1A. A user says Senring could not identify the exact model from the CAD file and photos, and the part number was not given in the thread. ([issue 15](https://github.com/Alpha-LiDAR/alpha_lidar/issues/15))
- **Where is the STM32 source code?** Not in this repository when asked. The authors said it was in another repo of theirs and would be moved here. The issue is still open, so check before you plan a build around it. ([issue 9](https://github.com/Alpha-LiDAR/alpha_lidar/issues/9))
- **How does the motor encoder angle get to the /imu/encoder topic in ROS?** The motor sends angle packets over CAN to the STM32, which timestamps them and packs them with adjacent IMU packets. They go over USART to the host, where the ROS serial driver decodes them and publishes /imu/data and /imu/encoder. ([issue 13](https://github.com/Alpha-LiDAR/alpha_lidar/issues/13))
- **The purchase link for the Yesense YIS100 IMU is dead; what can replace it?** A reply says Yesense upgraded the YIS100 to the YIS106, which has the same specifications and dimensions and can replace it directly. ([issue 20](https://github.com/Alpha-LiDAR/alpha_lidar/issues/20))
- **What host computer is needed, and is an external IMU needed with a Livox LiDAR?** A normal laptop with Ethernet and USB works; the authors use a Lenovo Legion R7000P. Livox units can use their built-in 6-axis IMU. If you need dynamic initialization, you may need imu_filter_madgwick to produce the initial orientation. ([issue 6](https://github.com/Alpha-LiDAR/alpha_lidar/issues/6))
- **What is the difference between PV-LIO and the alphaLiDAR software?** PV-LIO is a development version of alphaLiDAR. This repo adds two main things: non-static initialization for fast rotation, and uncoupled motor encoder fusion. ([issue 12](https://github.com/Alpha-LiDAR/alpha_lidar/issues/12))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
