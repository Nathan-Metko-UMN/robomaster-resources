# Radar Station Technical Report, Jiao Long team (Shanghai Jiao Tong University), 2021 season

<!-- source: https://bbs.robomaster.com/article/8478 -->
<!-- section: vision/radar -->
<!-- about: RM2021 radar station report covering Livox and camera fusion, two-stage YOLOv5s detection, pose calibration, zone and dart warnings, and the operator UI. -->

Report by Shanghai Jiao Tong University's team on its RM2021 radar station: sensor mount, camera and LiDAR fusion algorithm, warnings and operator UI. It dates from August 2021, so check field zones, dart details and protocol against current manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/27/173256qunkyonzf5khsh5u.attach/%E9%9B%B7%E8%BE%BE%E7%AB%99%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8478) · 18 pages · Jiao Long (Yunhan Jiaolong), Shanghai Jiao Tong University · 2021

## Key points

- Hardware: one Livox Mid-70 LiDAR plus three cameras. Left and right cameras use 4-18 mm zoom lenses, angled 8 and 12 degrees off the LiDAR axis; a third camera has a 35 mm lens. Total weight is 6.3 kg with the stand.
- Detection runs in two stages. A 640x640 YOLOv5s finds cars, then a modified 256x256 YOLOv5s finds armor corners and robot ID inside each car crop. The team reports clearly better accuracy and recall on armor plates, which look small from the radar station.
- If no plate is found in a car box, brightness and HSV thresholds decide red or blue, and the box can take an ID from the previous frame by highest IoU. IoU-guessed boxes are not saved, or a hidden car's ID can stick to a parked neighbor. Trackers were dropped because lost tracks caused long errors.
- LiDAR points are projected into each camera as a depth map. A 200-frame queue at 10 Hz keeps about 20 s of points, and the nearest depth wins at each pixel.
- Car depth is the mean over the armor box enlarged to twice its size, which reduced the effect of calibration error on small plates. Whole-car boxes pull in far background and push the position too far back.
- Sudden upward jumps in world height, caused by averaging across an occlusion edge, are corrected by rescaling the camera-to-target ray to the previous frame's height.
- Camera pose uses four hand-clicked points and PnP: the enemy base top, the friendly outpost top and two upper corners of the R0/B0 tag. Using only the field tags was not accurate enough; widely spaced points were.
- LiDAR-camera calibration uses an AprilTag board: corners come from the image and from a board cut out in CloudCompare, then PnP is solved over several sets of points.
- Zone warnings work two ways: armor boxes are tested against zones projected into the camera image, which needs no LiDAR, and car positions are tested against zones on the map. Ramp jump and high-ground slope alerts go to the operator UI with enemy robot IDs, at least 2 s apart.
- Dart warning has two steps. Frame differencing spots the launcher gate light, and the operator confirms because the power rune also triggers it. The system then looks for the dart head in the air and signals the sentry.
- Testing relied on video and point clouds recorded at a regional, since the lab had no standard field. The report gives no numeric position error or frame rate.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Goals and tactical role |
| 3-5 | Specs, sensors, sensor head and stand |
| 5 | Main program flowchart |
| 5-7 | Camera reconnection, LiDAR depth map, joint calibration |
| 7-8 | Two-stage neural network |
| 8-9 | Camera pose estimation with four points |
| 9-11 | Back-projection warning zones and IoU box recovery |
| 11-12 | Dart warning |
| 12-14 | Camera-LiDAR fusion, height correction, two-camera merge, prediction |
| 14-15 | Multiprocess camera display and referee system communication |
| 15-17 | Radar station UI in PyQt5 |
| 17-18 | Operator UI warnings and testing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
