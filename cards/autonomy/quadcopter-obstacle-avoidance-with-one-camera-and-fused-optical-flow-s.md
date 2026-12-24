# Quadcopter obstacle avoidance with one camera and fused optical flow (Shenyang, 2014)

<!-- source: https://bbs.robomaster.com/article/1056 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: 2014 paper on single-camera obstacle avoidance for a quadcopter, comparing measured optical flow with flow predicted from camera motion. -->

A 10-page journal paper from Northeastern University (Shenyang), published in Optics and Precision Engineering in August 2014 and shared on the forum in 2015. It is general drone research, not a RoboMaster robot, and its hardware is dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/08/191949kwul99tdu92plpnq.attach/%E5%8D%95%E7%9B%AE%E8%A7%86%E8%A7%89%E9%81%BF%E9%9A%9C%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1056) · 10 pages · Northeastern University (Shenyang, China)

## Key points

- Core idea: compute the real flow with pyramid Lucas-Kanade, predict the flow that camera motion alone would cause using a homography and IMU angles, then overlay the two. Where their directions disagree clearly, there is probably an obstacle.
- To save time, only a 120 x 120 pixel square at the center of the 320 x 240 image is checked. The pyramid has four levels, from 320 x 240 down to 40 x 30, because plain Lucas-Kanade gets inaccurate above about 1 pixel of motion per frame.
- Outlier filtering: drop flow vectors longer than 0.3 of the image width, group the rest with k-means (5 clusters worked best in their trials), and discard clusters with under 5 vectors. The angle threshold is 30 degrees, and more than 8 fused vectors count as an obstacle.
- Danger check: once an obstacle is seen, the mean flow length is stored as a reference (OBS). When the live mean reaches 3 times OBS, the drone is judged too close and must dodge. This gives a relative closeness cue, not a distance in meters.
- Setup: an ArduCopter with an APM 2.5 autopilot. Video goes over a 1.2 GHz link to a ground PC (Core 2 P8600, 2 GB RAM), which does all image processing and radios control inputs back. Navigation uses vanishing points and flight control uses a neural-network PID, but neither is explained in detail.
- Time for 5 frames plus one command: 287.45 ms for this method, 303.75 ms for Horn-Schunck flow and 331.85 ms for monocular SLAM. Sending video alone takes 33.33 ms per frame, so the link accounts for over half of the delay.
- Accuracy falls as speed rises. Over 15 runs with a single obstacle, detection was 100% at 0.4 m/s, so that became the test speed; the drone's top speed is given as 3.8 m/s. Hovering gives no detections, since the method needs motion.
- With several obstacles at 0.4 m/s, it beat Horn-Schunck and image segmentation. It matched monocular SLAM up to 4 obstacles and did better above 4. These results appear only as a graph.
- Limits: the method assumes the obstacle face is roughly parallel to the camera plane (within about 10 degrees). The avoidance test described was a well-lit corridor with one pedestrian, at low speed.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract and keywords |
| 2-3 | Lucas-Kanade flow derivation and the four-level pyramid |
| 3-4 | Monocular SLAM baseline with an extended Kalman filter |
| 4 | Predicted flow from homography and IMU angles |
| 5-6 | Fused flow, filtering and obstacle pseudocode |
| 6 | Danger-zone steps and the 3x threshold |
| 6-7 | Hardware and system workflow |
| 7-8 | Speed versus accuracy, corridor flight test |
| 8-9 | Timing and accuracy comparisons |
| 9-10 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
