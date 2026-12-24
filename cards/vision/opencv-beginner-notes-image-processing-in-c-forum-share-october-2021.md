# OpenCV Beginner Notes: Image Processing in C++ (forum share, October 2021)

<!-- source: https://bbs.robomaster.com/article/8596 -->
<!-- section: vision/tutorials -->
<!-- about: C++ OpenCV cheat sheet covering thresholding, morphology, edges, Hough, contours and shape fitting, with argument notes for each call. -->

A 39-page C++ cheat sheet of OpenCV image processing calls, shared on a forum in October 2021 by an author who names no team. It covers general OpenCV, not a robot or a season's rules. The feature detection chapter is only a heading on the last page.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202110/06/122342luuaas6zk4adsqdd.attach/opencv%E7%AC%94%E8%AE%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/8596) · 39 pages

## Key points

- Format: 33 short sections, each giving a function call, what every argument means and often a small code sample. It works as a parameter lookup, not as a course with theory.
- Most useful for armor plate detection: the contour section explains retrieval modes and marks external-only and full-tree as the common choices, with the simple approximation that keeps only corner points.
- Shape fitting follows directly: upright and rotated rectangles, enclosing circle, fitted ellipse, convex hull, then area, arc length and centroid from moments (m10/m00, m01/m00).
- Thresholding covers five fixed modes plus the automatic Otsu and Triangle options. Morphology tips: opening removes small specks, closing fills small holes, both assuming a black background.
- Edge detection recipe: Gaussian blur 3x3, convert to gray, Sobel or Laplacian with 16-bit signed output, then take absolute values. For Canny, set the low threshold to 1/2 or 1/3 of the high one.
- Hough advice: run Canny before line detection, and median filter before circle detection because it is sensitive to noise. Suggested line settings are 1 pixel, 1 degree and a threshold of 10.
- Template matching: methods 0 and 1 put the best match at the minimum, the others at the maximum. Methods 1, 3 and 5 are already normalized; normalize the rest before viewing the result.
- Check code before copying. The invert sample on page 4 writes red into channel 1 instead of 2, page 3 swaps the row and column comments, and several function names are misspelled.
- Some constants use the old CV_ prefix (contour modes, morphology, fonts). In OpenCV 4 use the names without it, such as RETR_EXTERNAL and MORPH_OPEN.
- It has no auto-aim pipeline, camera calibration, pose solving or neural network content, so pair it with an armor detection resource.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Table of contents |
| 2-5 | Load, show, convert, save; Mat creation, pixel access, blending |
| 6-8 | Brightness, contrast and drawing shapes or text |
| 9-10 | Blur filters, erosion and dilation |
| 11-14 | Morphology, thresholding, image pyramids |
| 14-16 | Border padding |
| 16-19 | Sobel, Laplacian and Canny edges |
| 19-21 | Hough line and circle detection |
| 22-24 | Remapping, histogram equalization, channel split |
| 24-25 | Template matching |
| 26-28 | Finding and drawing contours |
| 28-30 | Convex hull and fitted shapes |
| 31-33 | Moments, area, arc length, centroid |
| 33-34 | Point-in-contour test |
| 35-38 | Distance transform and watershed segmentation |
| 39 | Feature detection heading only |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
