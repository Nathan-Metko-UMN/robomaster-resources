# Moving Object Tracking with OpenCV (CAMSHIFT), 2008 journal paper from a RoboMaster vision pack

<!-- source: https://bbs.robomaster.com/article/1405 -->
<!-- section: papers/vision -->
<!-- about: Short 2008 paper explaining CAMSHIFT color-histogram tracking and its OpenCV call; useful as background theory, with outdated code and no measured results. -->

A 3-page 2008 paper from the Changchun station of China's National Astronomical Observatories, in Modern Electronics Technique, shared in a RoboMaster vision post. It explains color-histogram tracking with CAMSHIFT. It is not about RoboMaster, and its OpenCV C API and VC6.0 setup are long outdated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/19/125429xe5trfmx8e863ydz.attach/%E5%9F%BA%E4%BA%8EOpenCV%E7%9A%84%E8%BF%90%E5%8A%A8%E7%9B%AE%E6%A0%87%E8%B7%9F%E8%B8%AA%E5%8F%8A%E5%85%B6%E5%AE%9E%E7%8E%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1405) · 7 pages

## Key points

- Method: convert the image from RGB to HSV to reduce sensitivity to brightness, build a hue histogram of the chosen target, then turn each frame into an 8-bit map where 255 means the pixel's color surely matches the target.
- Core loop: sum the map inside the search window (zeroth and first moments) to get the centroid, resize the window from the zeroth moment, move it to the centroid, and repeat until the shift is under a threshold or an iteration cap is hit.
- The next frame starts from the last centroid, with a window size derived from the zeroth moment. This lets the tracker follow a target that changes apparent size. Second moments give the target's long-axis angle, length and width.
- In OpenCV the work is one call, cvCamShift. It takes the histogram back projection, a start window and stop criteria, and returns the converged window plus a rotated box with size and orientation.
- The test is weak: one camera, one object selected by hand, and a few screenshots of fast motion, rotation and deformation. The authors claim real-time tracking and tolerance of partial occlusion, but show no occlusion test and give no frame rate, error figures or comparison with another tracker.
- Limits noted in abstracts of related work on pages 5-7: plain CAMSHIFT needs manual start-up, confuses targets of the same color, and is unstable on accelerating objects. Suggested fixes include Kalman or motion-based prediction and contour matching.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Abstract, motivation, HSV conversion and hue histogram model |
| 2 | CAMSHIFT flowchart, moment formulas, window update; OpenCV comparison table |
| 3 | OpenCV data types and function groups, cvCamShift parameters, test screenshots |
| 4 | References; the top of the page belongs to an unrelated GPU article |
| 5-7 | Database record and abstracts of ten related tracking works |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
