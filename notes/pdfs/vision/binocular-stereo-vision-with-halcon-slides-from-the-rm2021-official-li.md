# Binocular stereo vision with HALCON: slides from the RM2021 official livestream, session 6

<!-- source: https://bbs.robomaster.com/wiki/4577/7853 -->
<!-- section: vision/tutorials -->
<!-- about: Slide outline of stereo camera calibration, rectification, matching and depth reconstruction in HALCON, from an RM2021 official livestream. -->

A 37-page slide deck from the Beijing image vision branch of China Daheng Group, used in the sixth RM2021 official livestream (machine vision and algorithms, December 2020). It introduces 3D measurement and two-camera depth reconstruction with the commercial HALCON library.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202101/08/185805jz2f675axhtuzwzx.attach/%E5%8F%8C%E7%9B%AE%E7%AB%8B%E4%BD%93%E8%A7%86%E8%A7%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/7853) · 37 pages · China Daheng Group, Beijing image vision branch (company, not a team) · 2021

## Key points

- The slides are mostly diagrams with short labels. The extracted text has no formulas, accuracy figures, camera product names or code, so treat it as an outline of the method rather than a full tutorial.
- Three reasons are given for using 3D sensing: getting the depth of an object, rebuilding its shape, and separating objects that are hard to segment in a 2D image.
- Stereo vision is placed among other 3D methods: coordinate measuring machines, slicing, X-ray, radar and sonar, and optical methods such as time of flight, triangulation, interferometry, confocal and light field.
- The reconstruction order is: calibrate both cameras for intrinsics and extrinsics, rectify the images along epipolar lines, search for matching points, compute depth, then rebuild the surface.
- Rectification comes before matching. The diagrams cover the epipolar constraint, then rectification, then a window search along the epipolar line at a disparity offset d.
- HALCON offline step: supply starting camera parameters (pixel size, lens focal length, image center) and the calibration plate dot positions from both images. The result is two sets of intrinsics and the right-to-left camera transform.
- HALCON online step: the calibration results produce a rectification map for each camera. Rectified image pairs then give a disparity image and 3D coordinates.
- The example programs listed cover single and stereo calibration, image stitching, disparity images, point clouds and 3D matching. The list also names a matched-point method and a grid method, but the text does not show which task they belong to. The program code is not in the extracted text.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | Reasons to use 3D measurement |
| 7-11 | Overview of 3D measurement methods |
| 13-15 | What stereo reconstruction is and its steps |
| 16-21 | Calibration workflow: plate images, distortion correction, camera pose, depth image |
| 22-24 | Pinhole model and world-to-image coordinate conversion |
| 25-26 | How two cameras measure distance |
| 27-29 | Epipolar constraint and rectification |
| 30 | Matching point search |
| 31 | HALCON calibration data flow, before reconstruction |
| 32 | HALCON online reconstruction data flow |
| 33-34 | List of example programs |
| 35-36 | Application cases: 3D reverse engineering and autonomous driving |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
