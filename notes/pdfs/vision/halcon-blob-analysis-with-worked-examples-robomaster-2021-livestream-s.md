# HALCON Blob Analysis with Worked Examples, RoboMaster 2021 Livestream Slides (Daheng)

<!-- source: https://bbs.robomaster.com/wiki/4577/7853 -->
<!-- section: vision/tutorials -->
<!-- about: Daheng slides from a RoboMaster 2021 livestream on blob analysis in HALCON: thresholding, morphology and shape features, with industrial examples. -->

Slides by the Beijing imaging branch of China Daheng Group for episode 6 (machine vision and algorithms) of the official RoboMaster 2021 livestreams, dated December 2020. A general course on blob analysis in HALCON, a commercial vision library. The examples are industrial or medical, not RoboMaster robots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202101/08/185810r1h411kyh4zoextc.attach/BLOB%E5%88%86%E6%9E%90%E4%B8%8E%E5%AE%9E%E4%BE%8B%E6%BC%94%E7%A4%BA.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/7853) · 63 pages · China Daheng Group, Beijing Image Vision Technology Branch (company, not a team) · 2021

## Key points

- The workflow has three stages: segment the image, clean the regions with morphology, then compute shape features and select regions by them. The slides name the HALCON operator for most steps.
- Try a plain global threshold first when target and background differ in gray level. It is simple and fast, and in a stable environment the limits can be set once offline.
- If lighting varies, derive the threshold from the histogram: find the most common gray value and cut a fixed distance from it. The sample code keeps pixels from 0 up to the peak minus 25.
- binary_threshold picks its own threshold by Otsu's method or by smoothing the histogram until a minimum lies between two peaks. The second only suits two-peaked histograms. On the sample image the two methods return different values, 137 and 123.
- For uneven backgrounds, dyn_threshold compares the image with a smoothed copy. Make the smoothing mask larger than the object, about 2 x diameter + 1; too large a mask merges close neighbors. The example uses a 21 x 21 mean filter and an offset of 15.
- var_threshold separates foreground from background more cleanly and tolerates poor parameters, but runs slower than dyn_threshold. In the character example, dyn_threshold leaves halos around the characters.
- Plain watershed segmentation usually needs a smoothed image first. watersheds_threshold merges neighboring basins with low contrast between them, so it copes with noise without that filter and keeps shapes more accurate.
- Morphology examples: opening suppresses noise and isolates solder joints, closing helps find protruding defects, and a distance transform plus skeleton measures conductor width on circuit boards.
- Second-order moments give an equivalent ellipse, whose axis ratio measures elongation regardless of scale. Orientation is undefined for circles and squares, and holes in the region shift the ratio.
- Roundness, circularity and compactness are poor at picking out rectangles; HALCON has a separate rectangularity feature. For shapes with no clear direction, such as squares, it can read up to 10% too low.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Global and automatic thresholds |
| 9-13 | Local thresholds for uneven backgrounds |
| 14-18 | Watershed segmentation |
| 19-22 | Cell, pill and metal examples; pixel classifiers |
| 24-36 | Set operations, dilation and erosion definitions |
| 37-40 | Opening and closing with uses |
| 41-43 | Distance transform, skeleton, circuit board check |
| 46-50 | Area, moments and equivalent ellipse |
| 51-53 | Compactness, convexity, circularity, rectangularity |
| 54-56 | Enclosing and inscribed rectangles and circles |
| 57-62 | Region selection and feature examples |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
