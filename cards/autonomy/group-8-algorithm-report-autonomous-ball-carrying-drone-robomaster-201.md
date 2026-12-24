# Group 8 algorithm report: autonomous ball-carrying drone, RoboMaster 2015 summer camp

<!-- source: https://bbs.robomaster.com/article/2071 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: 2015 summer camp report on an autonomous M100 drone that localizes by white grid lines and Guidance optical flow, with OpenCV code. -->

Algorithm report by Group 8 of the RoboMaster 2015 college summer camp, whose task was a DJI M100 drone that flies itself over an 8 x 8 m field, picks up balls and drops them. It is old and covers a camp task, not a RoboMaster match. About 14 of its 17 pages are one OpenCV C++ function.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/22/143155lbsn904nhzz30lsq.attach/%E7%AE%97%E6%B3%95%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8Ano.8.pdf) · [Forum post](https://bbs.robomaster.com/article/2071) · 17 pages · RoboMaster 2015 Summer Camp, Group 8 · 2015

## Key points

- Two localization options use one downward-facing camera under the drone: AprilTag mapping of the whole field, or counting white grid lines with help from DJI Guidance. The team chose line following because time was short.
- In the team's trials AprilTag was more stable and reliable than ArUco. The plan was to set the origin with a starting tag, then chain transforms to place each newly seen tag and the drone. Expected hard parts: tag bookkeeping, lookup and frame conversion.
- White line detection: shrink the image to 160 x 120 for speed, convert to HSV, keep pixels with V above 200 and S below 50, erode and dilate with a 3 x 3 kernel, then run a probabilistic Hough transform.
- Hough segments are merged into one line when their angles differ by less than 20 degrees and their distances from the image center differ by less than 25 pixels. Comparing intercepts was rejected because they jump for near-vertical lines.
- Horizontal lines count distance traveled and vertical lines correct heading. When a horizontal line passes within 10 pixels of the image center, the code compares it with integrated Guidance optical flow, using 1000 units per grid cell and a tolerance of about 350.
- The blue field border is found by hue 96 to 120, large erode and dilate kernels (11 and 20 pixels), convex hulls and a Hough transform. The drone is then meant to track the white line nearest that border.
- Control is a state machine: the current location and action select which image processing and which motion controller to run. Actions include takeoff, line following, centering on the disk or nine-square grid, and getting or dropping a ball.
- Admitted weakness: the fixed thresholds are sensitive to light. Changes in exposure, white balance or field lighting, which mostly affect the V channel, meant retuning, and the team calls its white line handling flawed in competition.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task, AprilTag plan and white line detection steps |
| 1-2 | Blue border search and Guidance fusion idea |
| 2-5 | Code: white line extraction, Hough transform, line merging |
| 6-8 | Code: grid line counting with Guidance distance |
| 8-16 | Code: blue border detection and nearest line choice |
| 16-17 | State machine actions and locations |
| 17 | Conclusions and known weaknesses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
