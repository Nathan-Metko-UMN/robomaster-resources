# Livox prism-scanning lidar and open-source algorithms V2.0, RM2021 official livestream 8

<!-- source: https://bbs.robomaster.com/wiki/697214/7917 -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Livox slides from an RM2021 livestream on prism-scanning lidar, its open-source mapping and detection code, and how to choose a matching method. -->

Slides by lidar maker Livox for the eighth official RM2021 livestream (January 2021). They cover how its prism-scanning lidars work and which mapping, calibration and detection code supports them. Product and software details date from early 2021, so check for newer versions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202102/01/152041qmrq1xcsctmpmtxs.attach/Livox%20%E6%97%8B%E9%95%9C%E5%BC%8F%E7%B1%BB%E5%9B%BA%E6%80%81%E6%BF%80%E5%85%89%E9%9B%B7%E8%BE%BE%E5%BA%94%E7%94%A8%E5%8F%8A%E7%AE%97%E6%B3%95%E7%94%9F%E6%80%81V2.0.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7917) · 55 pages · Livox · 2021

## Key points

- Livox sensors steer the beam through two motor-driven prisms while the transmitter and receiver stay still. This avoids the repeated calibration that spinning lidars need, and changing motor speeds changes the scan pattern.
- The scan does not repeat, so a cloud built up over about 1 s keeps gaining detail. A spinning multi-line lidar adds no new information over time and can miss objects between its lines, such as an empty flatbed.
- Component choices are explained as cost trade-offs: pulsed direct time-of-flight for range, 905 nm lasers because 1550 nm parts cost far more, and APD receivers (about 70% photon efficiency) over SPAD (about 5%), which saturates in daylight.
- livox_mapping is a lidar-only mapper derived from LOAM, meant for slow platforms. It supports several Livox models and is tuned for a small field of view. Livox advises reading the LOAM paper before using the code.
- Its feature extraction splits edge points into plane-intersection edges and jump edges, to avoid false corners from the unusual pattern. For sparse sensors such as the Mid-40, match scan-to-map directly and skip scan-to-scan.
- For fast motion, horizon_highway_slam tightly couples lidar and IMU and corrects motion distortion; it is shown at 80 km/h. Third-party options listed are loam_livox (lidar only) and FAST-LIO (lidar plus IMU), both from hku-mars.
- Livox tested livox_relocalization on a RoboMaster car: combining its mapping and localization with the car's control code let it follow a patrol route by itself. This is the example closest to a sentry.
- Pose-matching comparison: ICP is simple, feature-based LOAM is rated most accurate and fairly fast, NDT is easy but needs a good initial guess, and multi-sensor fusion adds accuracy but needs precise sync and calibration and runs slower.
- For object detection Livox recommends a voxel-based network on a bird's-eye view, followed by a classic EKF or UKF tracker. Its livox_detection package is rated to 100 m in real time.
- A fixed lidar can detect moving targets without much labeled data: remove the ground by height prior or RANSAC, cluster the rest, then associate clusters between frames to get ID, position and speed. This could suit a radar station.

## Where to look

| Pages | Topic |
|---|---|
| 7-11 | Lidar design trade-offs: ranging method, wavelength, receiver, scanner type |
| 13-18 | Two-prism scanning and non-repeating pattern |
| 19 | Sensor layout for low-speed robots |
| 22-27 | Livox labeled dataset and simulated dataset |
| 29 | Overview of open-source packages |
| 30-33 | livox_mapping and horizon_highway_slam |
| 34-35 | Third-party mapping: loam_livox and FAST-LIO |
| 36 | Relocalization test on a RoboMaster car |
| 37 | Point cloud stitching with high-precision inertial navigation |
| 38 | livox_detection: real-time object detection to 100 m |
| 39-42 | Pose-matching methods compared, Livox feature extraction |
| 43-45 | Detection network types and tracking pipeline |
| 46-47 | Simple detection and tracking for a fixed lidar |
| 48-49 | Low-speed robot layouts and hku-mars car platform link |
| 51-52 | Livox Wiki contents |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
