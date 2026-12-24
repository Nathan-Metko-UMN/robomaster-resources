# South China Tiger (SCUT) RM2023 engineer vision: ore exchange pose and gold ore 6D pose

<!-- source: https://bbs.robomaster.com/wiki/4577/9478 -->
<!-- section: vision/engineer-vision -->
<!-- about: SCUT's 2023 engineer vision notes: exchange slot pose from four corners, hand calibration of a wide lens, and building a 6D pose dataset for gold ore. -->

Engineer robot vision write-up from South China Tiger (SCUT) for the 2023 season. It covers exchange slot pose by classic vision and gold ore pose by neural network. The slot code is not released, but the author says low-exposure match video will be shared. Check current rules, as the exchange station may have changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/21/164708mm1rx1b42b1209ub.attach/RM2023-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E5%B7%A5%E7%A8%8B%E8%A7%86%E8%A7%89%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/9478) · 24 pages · South China Tiger, South China University of Technology · 2023

## Key points

- Camera: MindVision MV-SUA133GC industrial camera with a 2.8 mm CS lens (1/2.5 inch). The camera sits far forward and works at about 500 mm, so a very wide view is needed to cover all five exchange difficulty levels.
- Calibration: OpenCV chessboard calibration did not work well on this heavily distorted lens. They tuned the 5 distortion values by hand with sliders until straight lines looked straight, then adjusted f/dx and f/dy until the solvePnP z matched a measured distance. Reported mean error is 2 mm at 500 mm.
- Slot detection: red and blue channels are combined before thresholding, so one pipeline handles both sides. Corner contours must have an aspect ratio under 4.5, an area of 400 to 12000 px and a polygon fit of 6 to 8 edges. Exactly four must remain.
- Corner points: a triangle is fitted to each contour. An angle above 130 degrees marks the true corner; otherwise the vertex farthest from the slot center is used. This handles perspective, where the simple rules fail.
- Corner order: the top-right corner is found from two small squares beside it (area 50 to 200 px). If neither is visible, that corner must be the far one, so the smallest contour is taken.
- Pose: SOLVEPNP_IPPE_SQUARE on four points was faster and more accurate in their tests than IPPE on 12 points, and tolerated slight jitter. Smoothing is applied to the image points before PnP (0.9 previous, 0.1 new), not to the quaternion.
- False detections came from light leaking out of their own practice station, not on the real field. Checks: quadrilateral angles of 40 to 130 degrees, area above 30000 px, quaternion x below 0.05, and a result that differs from the previous frame.
- Real ore dataset (Linemod format): print ArUco markers around the ore, keep the camera still and rotate the ore for about 50 s, giving about 1100 images. Stay under 70 s or memory runs out. The mesh is cleaned by hand in MeshLab, and opencv-python must be 4.6.
- Rendered dataset (BlenderProc): install bop_toolkit first, or the code fails later and the setup must be redone. About 50 background textures are enough. One run made over 200,000 image sets in 30+ hours without finishing.
- Training lesson: real data alone overfit and failed on the live camera, while rendered data alone converged poorly. They pretrained on 2,000 real images, then trained on 20,000 composited real images over 10 scenes plus 30,000 rendered ones over 48 scenes.
- Network: EfficientPose at its smallest size (phi=0), chosen because only a small RGB camera fits on the front of the 3-axis mechanism. If a depth camera fits, they advise an RGB-D method. They name PVNet as an example, but PVNet is normally an RGB method.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Camera and lens choice, manual calibration |
| 2-3 | Exchange slot detection, corner ordering, PnP and validity checks |
| 4-5 | Real ore dataset: setup and capture |
| 6-15 | Point cloud cleanup in MeshLab and mask generation |
| 16-18 | Scripts to convert the data to Linemod format |
| 18-21 | Rendered dataset with BlenderProc |
| 21-22 | Comparison of both datasets and the training mix |
| 22-23 | Pose network choice: EfficientPose and RGB-D options |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
