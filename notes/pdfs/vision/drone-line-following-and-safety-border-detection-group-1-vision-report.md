# Drone line following and safety-border detection, Group 1 vision report, RM2015 summer camp

<!-- source: https://bbs.robomaster.com/article/2273 -->
<!-- section: vision/dart-drone-vision -->
<!-- about: Short 2015 summer camp report on drone line following with HSV and Hough lines, plus blue border detection to avoid crashes. -->

Two-page vision report by Group 1 of the RoboMaster 2015 university summer camp, dated 2016-03-07. It explains how their drone followed white floor lines and avoided the net. The task was specific to that camp, not a current RoboMaster match; it gives no code, thresholds or test data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/07/173556tptpfij86iimtees.attach/%E5%A4%8F%E4%BB%A4%E8%90%A5%E7%AC%AC%E4%B8%80%E7%BB%84%E8%A7%86%E8%A7%89%E6%8A%A5%E5%91%8A%EF%BC%882%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/2273) · 2 pages · 2015

## Key points

- Why line following: all four target positions sat on clearly visible white lines, so the drone moved between them by tracking the lines.
- Line pipeline: threshold all three HSV channels to keep white, clean up edges with morphology using an elliptical element, skeletonize, then run a Hough line transform.
- Skeletonizing matters because a single line is often detected as several, which confuses the later logic.
- Position correction: the angle and polar radius of the detected line, compared with the image center, give the offset the drone must correct.
- Failure they saw: when the drone missed a target (concentric circles, nine-square grid or ball frame), it kept searching forward and could hit the net. They added detection of the blue buffer border as a safeguard.
- Two options for the blue border: scan an HSV mask for blue pixels, checking that the region is continuous and regular; or extract contours, reject small areas and use the centroid as the border position. Blue triangles inside the field can cause false hits.
- They think these crashes were very likely caused by tracking the wrong line, sometimes after shaking moved the drone over a neighboring one.
- Line selection routine: move away from the blue border and follow a line, often one or two to the right of the intended one. After flying forward a while, close in until blue is visible, back off slightly, then reacquire the line. The border acts as a reference for picking the right line.

## Where to look

| Pages | Topic |
|---|---|
| 1 | White line detection and offset calculation |
| 1 | Blue border detection, two methods |
| 1-2 | Control logic combining line and border detection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
