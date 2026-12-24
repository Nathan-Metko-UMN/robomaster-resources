# Vision report, Group 1, RoboMaster 2015 university summer camp (drone vision)

<!-- source: https://bbs.robomaster.com/article/2273 -->
<!-- section: vision/dart-drone-vision -->
<!-- about: Short 2015 summer camp outline of drone vision: color-based target detection and heading from ground 2D codes using DCT hashes. -->

Two-page outline of the vision pipeline from Group 1 of the RM2015 summer camp, for a DJI M100 drone that picks up and drops balls and locates itself from ground 2D codes. The file is dated March 2016. The camp task is not a current RoboMaster event, so only the methods carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/07/173555lb4wqb43ze6ui66y.attach/%E5%A4%8F%E4%BB%A4%E8%90%A5%E7%AC%AC%E4%B8%80%E7%BB%84%E8%A7%86%E8%A7%89%E6%8A%A5%E5%91%8A%EF%BC%881%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/2273) · 2 pages · RM2015 summer camp Group 1 · 2015

## Key points

- Red 3x3 target grid (about 5 ms): color filter, morphological opening, contours, area check on the minimum bounding rectangle, then the grid center. Uneven lighting leaves false contours inside the cells, so a separate step removes them.
- To reject jumps, the code compares the distance between successive grid centers and locks the target over 10 detections before returning a position.
- Ball pickup frame: the group trusts color filtering over edge detection, because the camera gets so low during descent that the full frame may not be visible. A contour counts as the frame if its area is over twice that of the second largest.
- Blue detection finds centroids, then counts blue cells using thresholds at 1/4 and 3/4 of image width and height to work out direction. The page 1 diagram also names white lines, black detection and a Hough transform, but the text does not explain them.
- Ground codes: the codes on a diagonal are rotated copies of each other. The group merges four neighboring codes into one large code that looks different from each of four directions, which gives the heading.
- Code segmentation filters color in HSV, which tested better than RGB, then applies morphological closing, which also tested well. Area and aspect ratio remove noise. The gap settings used to merge four blobs into one matter a lot.
- No 2D code library is used, since the codes are fixed. Each crop is resized, turned gray and reduced to low-frequency DCT terms, which are thresholded at their mean to make a hash. Hamming distance to a stored set gives the rough heading.
- The measured rotation angle of the code refines the rough heading into an exact one. Counting the codes that pass the image center gives the relative distance flown.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Red grid, pickup frame and blue cell detection steps |
| 2 | Ground 2D code localization: segmentation, DCT hash matching, heading and distance |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
