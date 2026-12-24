# Front-end-Perception: dual Mid360 LiDAR odometry for a sentry, 606 team, 2026

<!-- source: https://github.com/Dongyang1525/Front-end-Perception -->
<!-- section: autonomy/localization-mapping -->
<!-- about: C++ front end that time-syncs and merges two Mid360 LiDARs in a modified FAST-LIO and outputs high-rate odometry, used on team 606's 2026 sentry. -->

C++ perception front end that fuses two Livox Mid360 LiDARs and outputs a merged point cloud plus high-rate odometry for navigation control. Built by team 606 (North University of China) and deployed on its 2026 sentry. The author calls it a first complete version with many shortcomings.

[Repository](https://github.com/Dongyang1525/Front-end-Perception) · C++ · 606 (North University of China) · 2026 · license: not stated · last change 2026-06-09

## What you need

- Two Livox Mid360 LiDARs, including their IMU data
- PTP hardware time synchronization between the two LiDARs
- Modified livox_ros_driver2 (version not stated)
- Modified FAST-LIO odometry package from the University of Hong Kong (version not stated)
- ROS with TF (distribution not stated)
- Onboard computer: the team used a NUC13 with 16 GB RAM

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Dongyang1525/Front-end-Perception/blob/Fastlio_feedforward/README.md) | Chinese overview: data flow, deployment computer, memory use, credits and author contact |
| [`src/`](https://github.com/Dongyang1525/Front-end-Perception/tree/Fastlio_feedforward/src) | Source code folder; its contents were not listed, so look here first for the packages and their launch or config files |

## Good to know

- The README gives no build, launch, PTP setup or calibration steps, and does not name the ROS distribution or operating system. Expect to work these out from the code in `src/`.
- Data flow: the modified driver publishes each LiDAR's points and IMU data in a frame set by its physical mounting pose. The modified FAST-LIO then uses TF to bring both clouds into one frame and updates on the merged cloud.
- Odometry rate is raised by propagating high-frequency IMU data forward between consecutive LiDAR frames. The output is in the robot frame, for the motion controller. No output rate in Hz is given.
- Reported memory use is 4 to 5 GB at runtime on the NUC13. CPU load, latency, drift and accuracy are not reported.
- For another robot, the mounting pose (extrinsics) of both LiDARs must be changed to match. The README does not say where these values are set.
- The README covers perception and odometry only. It describes no path planner or motion controller; those are downstream users of its output.
- No license is stated, so ask the author about reuse terms. The README invites issues and requests and lists a contact email.
- The author credits earlier work by Shanghai Jiao Tong University (Jiaolong), University of Science and Technology Liaoning (COD) and Sichuan University (Huoguo) as references.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
