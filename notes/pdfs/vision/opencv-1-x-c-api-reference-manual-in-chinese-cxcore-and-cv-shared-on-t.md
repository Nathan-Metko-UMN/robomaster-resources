# OpenCV 1.x C API reference manual in Chinese (CXCORE and CV), shared on the forum in 2015

<!-- source: https://bbs.robomaster.com/article/1649 -->
<!-- section: vision/tutorials -->
<!-- about: Chinese translation of the legacy OpenCV C API reference, useful mainly for reading old vision code; new projects should use the official English docs. -->

A 239-page Chinese translation of the old OpenCV C function reference, posted in a 2015 beginner thread. The file name says OpenCV2, but the pages cover the legacy C API (IplImage, CvMat, cv* calls). It is not RoboMaster-specific, and current OpenCV code uses the C++ or Python API instead.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/15/213459nc2j344bkc219e2c.attach/opencv2%E8%AE%A1%E7%AE%97%E6%9C%BA%E8%A7%86%E8%A7%89%E7%BC%96%E7%A8%8B%E6%89%8B%E5%86%8C%28%E4%B8%AD%E6%96%87%29.pdf) · [Forum post](https://bbs.robomaster.com/article/1649) · 239 pages · not stated

## Key points

- Low priority for English readers: this is a translated function reference, and the official OpenCV documentation covers the same algorithms in English. Its main use is decoding old C-style vision code.
- Do not copy its code into a new project. It relies on manual memory handling (cvCreateImage, cvReleaseImage, CvMemStorage), which cv::Mat and standard containers replace in the C++ API.
- The translators of the CV half say outright that it contains a fair number of errors and some imprecise terms (page 137). Some entries are left partly in English, so check any detail against the official docs.
- Part 1 (CXCORE) covers data structures, array math, matrix inversion and SVD, random numbers, DFT/DCT, sequences and graphs, drawing, XML/YAML file storage, k-means and error handling.
- Part 2 (CV) includes the classic steps behind armor plate detection: color conversion, thresholding, erosion and dilation, contour finding, polygon approximation, minimum-area rectangles and ellipse fitting.
- The tracking section explains mean shift, CamShift, optical flow, the Kalman filter and the ConDensation particle filter. The Kalman entry gives the state and measurement equations and a worked rotating-point example.
- Object detection means boosted Haar cascades only. For faster video detection it suggests scale_factor 1.2, min_neighbors 2 and Canny pruning, against slower, more accurate defaults of 1.1, 3 and no flags.
- The camera part covers calibration, lens undistortion, chessboard corners, extrinsic parameters, POSIT pose estimation and the fundamental matrix. It uses four distortion coefficients: k1, k2, p1 and p2.
- For timing code, it recommends cvGetTickCount together with cvGetTickFrequency, which returns ticks per microsecond.

## Where to look

| Pages | Topic |
|---|---|
| 1-26 | Basic structures, image and matrix creation, element access |
| 26-62 | Array operations, statistics, linear algebra, random numbers, DFT/DCT |
| 62-91 | Memory storage, sequences, sets, graphs, trees |
| 91-98 | Drawing shapes, text and contours |
| 99-118 | XML/YAML file storage and type information |
| 119-132 | K-means, sequence partition, error handling, timing, memory |
| 133-136 | Alphabetical function index for CXCORE |
| 137-149 | Gradients, corners, resizing, affine and perspective warps |
| 150-162 | Morphology, filtering, color conversion, thresholds, pyramids, flood fill |
| 163-172 | Contours, moments, Hough lines, distance transform |
| 173-184 | Histograms, back projection, template matching |
| 185-201 | Contour analysis, shape fitting, convex hull, Delaunay |
| 201-216 | Motion history, mean shift, CamShift, optical flow, Kalman, ConDensation |
| 217-224 | Haar cascade object detection |
| 225-234 | Camera calibration, pose estimation, epipolar geometry |
| 235-239 | Function index for CV and bibliography |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
