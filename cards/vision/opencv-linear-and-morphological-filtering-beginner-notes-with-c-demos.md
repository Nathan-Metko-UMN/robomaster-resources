# OpenCV Linear and Morphological Filtering: Beginner Notes with C++ Demos (2017 forum post)

<!-- source: https://bbs.robomaster.com/article/3880 -->
<!-- section: vision/tutorials -->
<!-- about: Beginner OpenCV notes on box, mean and Gaussian filters plus morphology operations, with three C++ demos, two of them with live sliders. -->

Nine-page beginner tutorial on OpenCV image filtering in C++, shared as a forum post in December 2017. The author's team is not stated; the sample image path points to a vision group's armor detection folder. It is general OpenCV material and does not depend on any season's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201712/15/172319lyiyvcksp4pv1kiy.attach/opencv%E6%BB%A4%E6%B3%A2%E4%B9%8B%E7%BA%BF%E6%80%A7%E4%B8%8E%E5%BD%A2%E6%80%81%E5%AD%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/3880) · 9 pages

## Key points

- Linear filters covered: box (boxFilter), mean (blur) and Gaussian (GaussianBlur). The author treats them as near-identical in use, differing mainly in parameters. Median and bilateral filters are named as nonlinear options but get no code.
- Demo 1 applies a 5x5 box filter to one image. Demo 2 puts all three linear filters in separate windows with sliders from 0 to 40, so you can compare blur strength live. Press q to quit.
- Kernel sizing in demo 2: box and mean use slider + 1, while Gaussian uses slider x 2 + 1, which keeps the size odd as GaussianBlur requires.
- Erosion and dilation act on the bright regions of an image. Listed uses are removing noise, separating or joining neighboring elements, finding bright or dark extremes, and computing the image gradient.
- Opening (erode, then dilate) removes small bright objects and splits shapes at thin necks. Closing (dilate, then erode) fills small dark holes.
- Gradient (dilated minus eroded) keeps outlines. Top hat (source minus opening) isolates patches brighter than their surroundings; black hat (closing minus source) isolates darker ones. All run through morphologyEx.
- Demo 3 has sliders (0 to 21) for open/close, erode/dilate and top hat/black hat. Below 10 runs the first operation of each pair; 10 and above runs the second. Distance from 10 sets kernel size, so 10 itself is a 1x1 kernel.
- In demo 3, keys 1, 2 and 3 choose an ellipse, rectangle or cross kernel, space cycles them, and q or Esc quits. The sliders are labeled as iterations but actually change kernel size.
- Fix the code before use: braces can vanish when copied from the PDF, the getStructuringElement sample has full-width punctuation, and image paths are hard-coded. In demo 2 the Gaussian slider's window name has an extra space, so it may not attach. No armor detection results or recommended kernel values are given.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Filter types, purpose of filtering, linear filter functions, basic box filter demo |
| 3-4 | Slider demo comparing box, mean and Gaussian filters |
| 4-5 | Erosion and dilation: uses, function parameters, kernel creation |
| 5-6 | Opening, closing, gradient, top hat, black hat and morphologyEx |
| 7-9 | Interactive morphology demo with sliders and kernel shape keys |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
