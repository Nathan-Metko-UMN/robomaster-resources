# Vision algorithm talk: armor, rune, Kalman and spinning targets (RMUL 2022 Jiangsu exchange)

<!-- source: https://bbs.robomaster.com/wiki/697214/8877 -->
<!-- section: vision/auto-aim -->
<!-- about: 2022 slides outlining a classical auto-aim pipeline: armor and rune detection, drag trajectory model, Kalman prediction and spinning targets. -->

Slides from a vision talk at the RMUL 2022 Jiangsu regional exchange, dated 2022-03-23; the team is not stated. They outline a classical auto-aim pipeline, mostly as flowcharts and formulas with little explanation. This is 2022 material, so check rune and armor details against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/23/211123ep6mz6yzmbkykgce.attach/%E7%AC%AC%E4%BA%8C%E6%9C%9F%20%E8%A7%86%E8%A7%89%E7%AE%97%E6%B3%95%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8877) · 33 pages · 2022

## Key points

- The main loop reads serial data, grabs a frame, preprocesses, detects armor, solves pose, picks a target, predicts its motion, solves the trajectory and sends the result over serial, until the match ends.
- Light bars are found with OpenCV findContours, filtered by contour area and aspect ratio, then fitted with minAreaRect and filtered by angle.
- Two light bars count as one armor plate if they are nearly parallel, similar in size, and within limits for horizontal spacing and height difference. A CNN then reads the number. The slides give no threshold values.
- Pose slides cover the pinhole camera model, camera intrinsics, and roll, pitch and yaw rotation matrices for turning pixels into spatial points.
- The armor trajectory model uses gravity plus drag proportional to speed squared (f = kv^2), stepped forward in small time increments to update force, acceleration, speed and position.
- Power rune blades are found from contours and connected regions; outer-contour status and area give a first guess at whether a blade is already hit. Moving arrows inside the blade and Hu-moment distance between contours serve as extra checks.
- For the rune, PnP gives the target pose. The trajectory model there keeps horizontal drag and ignores vertical drag, and the fire command is sent once the remaining gimbal rotation falls below a set value.
- The Kalman filter section gives separate state transition equations for armor plates and for the rune. The armor state appears to be 3D position plus velocity.
- Against spinning robots, the method estimates the robot's center, angular speed, spin direction and current plate angle, then works out the positions of all four armor plates.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Pipeline flowchart and armor detection filters |
| 8-11 | Camera model, pose and rotation matrices |
| 12-15 | Prediction and trajectory model with drag |
| 16 | Annotated armor detection output |
| 17-20 | Power rune detection and firing logic |
| 21-23 | Multithreading (almost no extractable text) |
| 24-28 | Kalman filter equations and flow |
| 29-32 | Hitting spinning robots |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
