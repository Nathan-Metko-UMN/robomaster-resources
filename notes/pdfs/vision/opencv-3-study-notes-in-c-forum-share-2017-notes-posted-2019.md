# OpenCV 3 study notes in C++ (forum share, 2017 notes posted 2019)

<!-- source: https://bbs.robomaster.com/article/6375 -->
<!-- section: vision/tutorials -->
<!-- about: Personal OpenCV 3 C++ notes from 2017 covering Mat basics, filtering, edges, contours and feature matching, with a function recap by task. -->

One learner's personal OpenCV 3 (3.1.0) C++ notes, dated March to July 2017 and shared on a forum in August 2019. The author and team are not stated. It is general image processing with no RoboMaster code, and some of the API names are old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/21/120329erh7lpwzrtktxzwc.attach/opencv3_%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/6375) · 153 pages

## Key points

- Eleven chapters run from the Mat class to feature matching, then a 12-page recap sorts functions by task. The recap (pages 142-153) is the quickest part to use as a lookup list.
- Memory sharing is stressed: sub-regions, single rows or columns and copy-constructed Mats all point at the same pixels. Use clone() or copyTo() when you need an independent copy.
- Three ways to walk through pixels are shown with full code: at<>(), iterators and row pointers. Reading with the wrong type in at<>() compiles without a warning but gives wrong values, and Mat_ avoids this.
- For speed, it suggests precomputing a table and calling LUT() for per-pixel color mapping, and timing code with getTickCount() and getTickFrequency().
- Filter choice: Gaussian for normally distributed noise, median to keep detail at the cost of time, bilateral to protect edges. Bilateral is weak against high-frequency noise in color images.
- Canny: keep the two hysteresis thresholds at a ratio between 2:1 and 3:1. Standard and probabilistic Hough line detection need a binary edge image first, while HoughCircles runs Canny itself.
- The pieces closest to armor plate detection are channel splitting, thresholding, dilate and erode, findContours, contour area and length, and contour centers from image moments.
- Feature matching covers SURF, SIFT and ORB with brute-force or FLANN matchers, then a perspective transform to locate a known object. The notes rate ORB about 10 times faster than SURF and 100 times faster than SIFT.
- Check details against the official docs. The notes have typos in function names, one comment says ones() gives a zero matrix, and a 30 ms waitKey(30) is described as 30 seconds.
- Constants such as CV_BGR2GRAY and CV_FOURCC, and classes such as SurfFeatureDetector, are old-style and need replacing in current OpenCV.

## Where to look

| Pages | Topic |
|---|---|
| 1-14 | Mat class, pixel access, regions, matrix math |
| 15-21 | Reading and writing images and video |
| 22-28 | OpenCV modules and sample code location |
| 29-34 | Windows, trackbars, mouse callbacks |
| 35-43 | Basic types, color conversion, drawing |
| 44-58 | Lookup tables, timing, blending, channels, DFT, XML/YAML |
| 59-73 | Smoothing filters and morphology |
| 74-82 | Flood fill, pyramids, resize, thresholding |
| 83-96 | Edge detection and Hough transforms |
| 97-104 | Remap, affine transform, histogram equalization |
| 105-114 | Contours, convex hull, moments, watershed, inpainting |
| 115-124 | Histograms, back projection, template matching |
| 125-130 | Corner detection, including sub-pixel |
| 131-141 | SURF, SIFT, FLANN, ORB, perspective transform |
| 142-153 | Recap of functions grouped by task |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
