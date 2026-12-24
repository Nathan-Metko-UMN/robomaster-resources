# South China Tigers (SCUT) radar station open-source report, RM2023

<!-- source: https://bbs.robomaster.com/article/9483 -->
<!-- section: vision/radar -->
<!-- about: SCUT's 2023 radar station: YOLOX detection, modified SORT tracking, LiDAR K-means positioning, operator alerts and UI, with source code. -->

Design report by South China University of Technology's South China Tigers for their 2023 radar station: camera plus LiDAR robot detection, tracking, minimap positioning, alerts and UI. Written for 2023 rules, which already banned showing the radar screen to the drone operator; check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/21/213005z99kq7k777c0ve78.attach/%E9%9B%B7%E8%BE%BE%E7%AB%99%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/9483) · 22 pages · South China Tigers, South China University of Technology · 2023

## Key points

- Setup: Ouster LiDAR, MindVision 502c industrial camera and an RTX 2070 PC on Ubuntu 20.04 with CUDA 11.1 and TensorRT 7.2.3.4. The C++ source is at github.com/Courteous121/SRRS.
- Robot detection is YOLOX-s trained 100 epochs on DJI ROCO plus the team's own sentry images, with a single 'car' class. Reported mAP is 0.99 at IoU 0.50 and 0.846 at 0.50:0.95; TensorRT inference averages 3 ms per image.
- Real camera results were first much worse than the dataset suggested, especially from high or low angles. Cropping ROCO images around the densest robot area, to match the camera's resolution, greatly improved detection.
- A second YOLOX-s reads armor plates inside each robot box, and the most confident plate sets the robot's number. Lowering the confidence threshold from 0.25 to 0.01 raised accuracy from 81.7% to 95.1%, as nearly all errors were missed plates.
- Classification costs 3 ms per robot, so a modified SORT tracker carries the number between frames. It reclassifies when two robot boxes overlap, and every 30, 10 or 1 frames depending on the first score; repeated equal results move a target to a slower tier.
- Depth comes from K-means (K=3: foreground, robot, background) on LiDAR points in the robot box, starting at the mean depth and 1.5 m either side. The two upper corner cells of a six-cell grid are skipped as mostly background.
- In matches there was often no obstacle in front, so the middle cluster could lock onto the background. The fix was to average the three cluster depths weighted by point count.
- The backup method without LiDAR uses three perspective transforms for ground, middle and high ground. It needs 12 calibration points before the match, has large errors on the enemy half and is unstable on slopes and high ground edges.
- A behavior tree sends alerts to operators through the referee system. Match time sometimes failed to arrive, so an internal timer keeps counting and is corrected at each valid reading.
- The team admits the decision features did little: the drone operator mostly used the ore drop and power rune countdowns and rarely looked at robot health. Zone intrusion and ramp jump warnings stayed disabled because positions were not accurate enough.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Background, functions, hardware and software |
| 2 | Build steps and file structure |
| 4-5 | System flow and robot detection |
| 5-6 | Armor plate classification and threshold test |
| 6-7 | Modified SORT tracking |
| 8 | Three-layer perspective mapping (backup) |
| 9-10 | Depth map from LiDAR and camera |
| 11-14 | K-means depth and world coordinates |
| 14-16 | Decision making and operator alerts |
| 16-21 | Qt5 UI: main, settings, camera and calibration pages |
| 22 | Planned improvements and source link |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
