# OpenCV Beta 4.0 C API function manual, CV and CXCORE parts (Chinese translation, shared 2015)

<!-- source: https://bbs.robomaster.com/article/1649 -->
<!-- section: vision/tutorials -->
<!-- about: Chinese translation of the manual for the old OpenCV C interface, mainly useful for reading legacy vision code. -->

A 282-page Chinese translation of the reference manual for OpenCV Beta 4.0, an early release with the old C interface (cvCanny, IplImage), not modern OpenCV 4.x. Shared on the RoboMaster forum in December 2015 as beginner material. It has no RoboMaster-specific content.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/15/213518f4ndqitneozhynb4.attach/OPENCV%E5%87%BD%E6%95%B0%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/article/1649) · 282 pages

## Key points

- Low priority for English readers: it translates the English HTML manual that shipped with the library (opencvref_cv.htm). The official English OpenCV docs cover the same ideas with current syntax.
- Its main use today is decoding old Chinese vision code that calls cv-prefixed C functions and handles IplImage, CvMat and CvSeq. Do not base new code on it: OpenCV has since moved to the C++ and Python interfaces.
- Each entry gives the C signature, a list of parameters and a short explanation, often with the formula. Longer sample programs cover Hough lines, convex hull, histograms, Kalman filtering, face detection and k-means.
- The functions closest to a classic armor plate detector are all here: color conversion, thresholding, erode and dilate, contour finding, polygon approximation, minimum-area rectangle and ellipse fitting.
- InRangeS, the usual color filter, treats the lower bound as included and the upper bound as excluded in this version. Check this when porting old threshold values.
- Contour area can come out negative because its sign follows the contour direction. The manual says to take the absolute value with fabs().
- The Kalman section lists every matrix (A, B, H, Q, R), gives the prediction equations and has a sample that tracks a rotating point by measuring only its angle. It notes that the same structure can run an extended Kalman filter if the matrices are updated each step.
- Calibration covers chessboard corner finding, camera calibration, lens undistortion with four coefficients (k1, k2, p1, p2), rotation vector conversion, and pose from known points through extrinsic parameters or POSIT.
- Memory is managed by hand: images, matrices and storage blocks need explicit release calls. This is a likely place to look for leaks when maintaining old C code.
- Quality is uneven. The translator warns of mistakes in the opening note, and some passages are left in English.

## Where to look

| Pages | Topic |
|---|---|
| 2-8 | Gradients, edges and corners: Sobel, Canny, subpixel corners |
| 8-14 | Sampling, resize, affine and perspective warps |
| 15-25 | Morphology, smoothing, color conversion, thresholds |
| 25-39 | Pyramids, flood fill, contours, moments, Hough lines, distance transform |
| 39-52 | Histograms, back projection, template and shape matching |
| 53-70 | Contour approximation, area, hulls, rectangle and line fitting, Delaunay |
| 70-80 | Motion history, mean shift, snakes, optical flow |
| 80-88 | Kalman filter with sample code, ConDensation particle filter |
| 88-96 | Haar cascade object detection |
| 97-108 | Camera calibration, undistortion, pose, epipolar geometry |
| 108-113 | Alphabetical function index and paper references |
| 113-146 | CXCORE: basic structures, images, matrices, element access |
| 147-185 | Array arithmetic, statistics, linear algebra, random numbers, DFT and DCT |
| 186-221 | Dynamic structures: memory storage, sequences, sets, graphs, trees |
| 222-229 | Drawing shapes, text and contours |
| 230-258 | XML and YAML file storage, type info, k-means, error handling |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
