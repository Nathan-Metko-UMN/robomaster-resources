# Distance Measurement with Binocular Stereo Vision (Changchun Univ. of Sci. and Tech. thesis)

<!-- source: https://bbs.robomaster.com/article/5037 -->
<!-- section: papers/vision -->
<!-- about: Master's thesis on two-camera distance measurement: disparity formula, edge detection, a two-stage stereo matcher and error sources. Mostly theory, with sample images but no ranging accuracy results. -->

A master's thesis from Changchun University of Science and Technology, written around 2006 and shared on the RoboMaster forum in 2018 with a post on OpenCV 3.0 stereo ranging. It is general stereo theory, not a RoboMaster design, and it predates modern OpenCV workflows.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/16/185823j0zue42uuhub62qg.attach/%E5%9F%BA%E4%BA%8E%E5%8F%8C%E7%9B%AE%E7%AB%8B%E4%BD%93%E8%A7%86%E8%A7%89%E7%9A%84%E8%B7%9D%E7%A6%BB%E6%B5%8B%E9%87%8F.pdf) · [Forum post](https://bbs.robomaster.com/article/5037) · 71 pages

## Key points

- Core ranging formula: with two parallel cameras, distance = baseline x focal length / disparity. Baseline and focal length are fixed by the rig, so ranging reduces to finding the matching pixel in the other image.
- Baseline is a trade-off. Wider camera spacing improves depth accuracy but shrinks the shared field of view and makes wrong or missing matches more likely; narrower spacing does the opposite.
- Matching is treated as the hardest step. The epipolar constraint cuts the search from 2D to a line; for parallel, aligned cameras the match lies on the same image row. Uniqueness, continuity and ordering constraints remove more false matches.
- Feature choice depends on the scene: points locate precisely but are numerous and ambiguous, while lines and regions match faster but are harder to extract and less precise. Lines or regions suit regular shapes; points suit irregular ones.
- Edge detectors compared on one test image: Roberts, Sobel, Kirsch, Laplacian and Marr (Laplacian of Gaussian). Sobel resists some noise but gives edges at least 2 pixels wide, so thinning is needed; Laplacian amplifies noise, so smooth first.
- Proposed matcher, stage 1: correlate edge points using a star-shaped window (row, column, two diagonals) instead of a full square. A 13x13 star uses 49 pixels, the same count as a full 7x7 square, but covers a wider area.
- Stage 1 uses two thresholds: a match is accepted only if the best score is high and the second-best is low. Unclear points go to stage 2, which iterates on whether neighboring edge points have similar disparity.
- The test rig design has two CCD cameras, a frame grabber and a PC, viewing a cube on graph paper over a glass plate. The cameras are set at an angle to each other, and a separate distance formula is derived for that layout.
- Error analysis: when the camera tilt is small, a small tilt error causes a large distance error, more than an error in camera position does, so angular alignment needs the most care. The two lenses should also have the same focal length, or matching gets worse.
- Main gap: the author says camera calibration was not studied in depth and 3D reconstruction was not done. The thesis gives no table of measured versus true distance, so it offers no accuracy figure to design around.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Abstract in Chinese and English |
| 11-13 | Stereo geometry and matching constraints |
| 16-18 | Camera and coordinate models |
| 18-21 | Disparity ranging formula and baseline trade-off |
| 22-35 | Image preprocessing: contrast, smoothing, sharpening |
| 36-44 | Edge detectors and comparison images |
| 44-46 | Edge thinning |
| 46-49 | Feature point extraction |
| 50-55 | Matching theory: features, constraints, area and feature methods |
| 55-60 | Proposed two-stage edge matching algorithm |
| 61-63 | Ranging rig, angled-camera formula, error analysis |
| 64-65 | Conclusions and stated limits |
| 67-69 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
