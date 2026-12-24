# Group 8 Vision Technical Report, RoboMaster 2015 Summer Camp (autonomous drone)

<!-- source: https://bbs.robomaster.com/article/1799 -->
<!-- section: vision/dart-drone-vision -->
<!-- about: 2015 summer camp report with OpenCV code for a drone's downward camera to find a pickup box, a disc and a nine-cell light grid. -->

Vision report by Group 8 of the 2015 RoboMaster student summer camp, for a DJI M100 drone that must fly itself and grab balls on an 8 x 8 m field. Most of its 12 pages are OpenCV C++ code. The task was specific to that camp and is not a current RoboMaster match task.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/24/120538pzqbnbs0eqy1goqn.attach/NO8%E8%A7%86%E8%A7%89%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/1799) · 12 pages · Group 8, RoboMaster 2015 summer camp (school not stated) · 2015

## Key points

- Setup: one camera under the drone looks straight down. Three targets must be found: a black foam pickup box with a white border, a disc holding yellow sandbags, and a nine-cell light grid. Ground QR codes or line following are named as options for positioning, but no code is given for them.
- Pickup box: a plain grayscale threshold proved unstable, so the group added HSV. At 160 x 120 px they keep gray below 100 and S below 120, and reject H from 90 to 120 to drop dark blue floor areas, then erode with a 3 x 3 kernel.
- Square check: take the largest contour above 400 px area, fit a minimum-area rectangle, scale the four squared side lengths by the longest, and accept if their variance is below 0.05. The code also outputs the center offset and the angle.
- Disc: the text says to threshold H for the yellow sandbags, but the code actually thresholds S below 100. It keeps contours above 250 px area with an area-to-perimeter ratio above 10, fits ellipses and averages their centers.
- Light grid at normal exposure: neighboring cells of the same color can merge into one blob, and exposure and white balance shift the result. The group dropped this approach.
- Light grid at low exposure (the version used): only the lamp tubes stay visible at 320 x 240 px. Mask with V above 50, split red and yellow by H, find tube segments with a Hough transform, and redraw them 5 px thick to close gaps.
- The redrawn lines are dilated with a 20 x 20 kernel. Inner contours above 100 px area are then fitted with rectangles to get cell centers, and the code picks the red and yellow cell closest to the previous target.
- Admitted weakness: detection is reliable only with a fixed field and steady light. Changes in exposure, white balance or lighting mean retuning the thresholds, and this caused vision problems in the competition. They suggest image equalization as a possible fix.
- Check the code before reuse: the length array has 5 elements but index 5 is read and written, which is out of bounds. The extracted text also seems to have lost its braces, so compare with the PDF.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task, camera setup and pickup box method |
| 1-4 | Pickup box detection code |
| 4-6 | Disc detection steps and code |
| 6 | Light grid: normal versus low exposure |
| 6-12 | Light grid detection code |
| 12 | Conclusions and known weaknesses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
