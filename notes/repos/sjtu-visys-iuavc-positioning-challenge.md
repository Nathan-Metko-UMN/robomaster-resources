# IUAVC Positioning Challenge: drone localization dataset and scorer, SJTU ViSYS, 2023

<!-- source: https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Five indoor drone rosbags with four cameras, two IMUs, calibration and motion-capture ground truth, plus a ROS node that scores pose estimates by APE and RPE. -->

Dataset and ROS scoring node for the precise positioning event of the Intelligent UAV Championship, published by ViSYS at Shanghai Jiao Tong University. It provides five indoor drone recordings with calibration and motion-capture ground truth. The README describes no pose estimator, so you supply your own.

[Repository](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge) · C++ · ViSYS (Shanghai Jiao Tong University) · 2023 · license: not stated · last change 2023-12-08

## What you need

- ROS workspace with `catkin build`; the submission container uses ROS Noetic
- Docker, only for packaging an entry the way the contest required
- About 12 GB of disk for the five rosbags (1.5, 2.5, 2.0, 3.3 and 2.7 GB)
- Your own state estimator that publishes `nav_msgs::Odometry`
- Recording hardware, for reference: OAK FFC4p rig with four cameras and an onboard IMU, plus the flight controller IMU

## Build and run

1. Clone into the `src` folder of your ROS workspace: `git clone https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge.git`
2. From the workspace root, run `catkin build`.
3. Download the bags into `dataset/`. The README links Baidu, Google Drive, Alibaba Cloud and OneDrive copies.
4. Download the calibration set that matches the sequence: one set for 1 to 3, another for 4 and 5.
5. Start your estimator. It must publish `/player/odom`, with each header timestamp copied from the matching `/oak_ffc/front_left/image` frame.
6. In the repository folder, run `./refree.sh [sequence_number] [team]`, for example `./refree.sh 1 sjtu`.
7. Press Enter in the scoring terminal to start playback. When it ends, read the scores in `result/[team]/[seq]`.
8. Contest packaging only: load the `student_basic_dev_0825.tar` Docker image, build your code inside it, add a startup command, then use `docker commit` and `docker image save`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/blob/2023_v1.0/README.md) | Rules, topic names, download links, calibration links and Docker steps (Chinese) |
| [`refree.sh`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/blob/2023_v1.0/refree.sh) | Script that starts scoring for one sequence and team name |
| [`refree_auto.sh`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/blob/2023_v1.0/refree_auto.sh) | Second scoring script; the README does not explain it |
| [`ground_truth/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/ground_truth) | Motion-capture reference trajectories in TUM format |
| [`dataset/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/dataset) | Where the downloaded rosbags go |
| [`doc/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/doc) | Includes `april_6x6.yaml`, the calibration board parameters |
| [`src/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/src) | Source folder of the ROS package |
| [`launch/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/launch) | ROS launch files |
| [`thirdparty/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/thirdparty) | Third-party code; contents not listed |
| [`tools/`](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/tree/2023_v1.0/tools) | Tools folder; contents not listed or explained |

## Good to know

- Sensor topics: four 680x400 cameras at 30 Hz (front left, front right, left, right), the camera rig IMU at 100 Hz on `/oak_ffc/imu`, and the flight controller IMU at 230 Hz on `/mavros/imu/data`.
- Sequences last 50, 87, 68, 113 and 98 s. All have fast turns and moving objects. 1 and 2 are slow, 4 is the fastest. 4 and 5 add strong lighting changes and dark segments. 5 is the only one with a dynamic start.
- Camera calibration differs between the two recording days, so using the wrong set will give wrong intrinsics and extrinsics. Raw calibration recordings are also available. The tools used were kalibr and allan_variance_ros.
- A pose counts only if its timestamp equals the image timestamp and it arrives within 70 ms of that image. The limit was 40 ms until 2023-12-01. More than 80% of frames must be valid to be ranked.
- The first third of the trajectory is used for alignment with ground truth, then APE RMSE is computed. The best of 3 runs counts. Teams above 5 m APE RMSE are ranked separately by RPE RMSE.
- The README wording on class A and class B contradicts itself in one place. The ranking section makes clear that class A is APE RMSE below 5 m.
- The public bags contain ground truth on `/motion_capture/odom`. Do not let your estimator read it. The final contest used a sixth sequence without this topic, and the README gives no download link for it.
- Contest Docker entries must not set `ROS_IP` or `ROS_MASTER_URI` in their startup files, because the server assigns them. The scoring node runs on the host, outside the container.
- No license is stated, and the README gives no dependency list, baseline estimator or reference scores. Last change was 2023-12-08; the download links were not checked for this note.

## Known problems and fixes

- **catkin build on Ubuntu 18.04 Melodic: 'struct rosbag::RecorderOptions' has no member named 'repeat_latched'** The bundled rosbag player is from Noetic. Fix: delete line 39 of the root CMakeLists.txt; in thirdparty/stage4_rosbag/include/stage4_rosbag/player.h line 180 change list to vector; set judgement.cpp line 74 to mlImageStamp_ReciveStamp = mBagPlayer.iImageStamp_ReciveStamp_; ([issue 1](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
