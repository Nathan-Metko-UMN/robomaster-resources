# Armor Detection and Tello Takeoff Correction: Group 8, RM2018 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: vision/armor-detection -->
<!-- about: Group 8's 2018 high school winter camp report on a basic OpenCV armor plate detector and a camera-based takeoff correction for a Tello drone. -->

Short algorithm report by Group 8 of the RoboMaster 2018 high school winter camp. It covers a classical OpenCV armor plate detector for an infantry robot and a camera-based takeoff correction for a Tello drone. Old, beginner-level work; hardware is dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155748zumguuqbrgeojq9m.attach/%E7%AE%97%E6%B3%95%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-8%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 7 pages · Group 8, RM2018 High School Winter Camp · 2018

## Key points

- Hardware: a K2SA17 camera module (90 degree, distortion-free lens) running 640x480 MJPG at 120 fps, in a 3D-printed case above the video link. Code runs on a DJI Manifold (Tegra TK1) with Ubuntu and OpenCV newer than 3.0.
- Light bar extraction: subtract the red and blue channels and threshold the result, threshold the grayscale image separately, then AND the two masks. Only areas that are both team-colored and bright remain.
- Plate matching: fit rectangles to the contours, reject badly shaped bars and the horizontal health bar light, test bars in pairs, then pick the largest resulting plate as the target.
- Aiming: PnP with a pre-calibrated camera gives the target pose. The yaw angle is solved in a single plane and sent over UART to the embedded controller. The 4-pin cable needs Tx and Rx swapped.
- Pitch is not automated: the operator adjusts it by hand because muzzle speed varies from shot to shot.
- Tuning lesson: changing parameters by trial and error was slow. Measuring the images carefully to work out exact parameter ranges worked better.
- Admitted limits: fast targets are lost, which the author blames on the camera. There is no motion prediction, and the report says it is needed to offset compute, serial, feed and projectile flight delays.
- Tello fix: the drone drifts at takeoff and its API gave no video access, so an external camera tracks a blue sticker on the battery. The drone is nudged along three directions until the error is within tolerance, then flies on to the first ring.
- Remaining Tello problem: yaw shifts unpredictably at takeoff because the downward vision sensor does not work below about 30 cm. Suggested fixes are estimating yaw from the path after a short forward flight, or using two cameras.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Detector goals, source file layout, camera choice |
| 2 | Manifold computer, wiring, detection result image |
| 3-4 | Step-by-step armor detection and yaw calculation |
| 4 | Tuning, limits, reference links, Tello problem statement |
| 5-6 | Tello sticker tracking and correction sequence |
| 7 | Tello yaw drift and closing remarks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
