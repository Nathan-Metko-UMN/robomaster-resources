# Vision Training 8: OpenCV Part 2, Image Processing (Central South University FYT, 2024)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Beginner OpenCV C++ lesson on thresholding, filtering, morphology, edges and contours, leading into armor plate detection. -->

Lesson 8 of the 2024 season vision training by team FYT, Central South University, dated 2023-12-23. It is an 18-page beginner handout on classic OpenCV image processing in C++, with short code samples, and it leads into the team's first armor plate detection exercise.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD8-OpenCV2.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 18 pages · FYT, Central South University · 2024

## Key points

- The lesson order follows a classic detection pipeline: mask, threshold, crop a region of interest, filter noise, clean up shapes, find edges, extract contours. Most steps come with a short C++ sample you can run on a test image.
- Thresholding: the sample uses a fixed gray level of 100. The handout suggests Otsu's method, which picks the threshold automatically, when a good value is hard to choose.
- Filter choice: median filtering suits salt-and-pepper noise, and Gaussian filtering suits Gaussian noise such as night-photo grain. All of the filters shown also blur the image.
- Morphology: erosion removes small white specks and dilation fills holes. Opening (erode, then dilate) separates touching regions; closing (dilate, then erode) fills small holes and can join nearby shapes.
- Canny is explained in five steps and shown with threshold pairs 50/100 and 100/200 for comparison. Canny only marks edge pixels, so findContours() is needed to get point coordinates.
- RotatedRect is covered along with Point and Rect. It stores center, size and angle, and gives the four corners or an upright bounding box. That makes it useful for tilted shapes such as armor plate light bars (our remark, not in the handout).
- Watch for slips. The mask comment on page 1 says the region ends at (200,200), but Rect(100,100,200,200) ends at (300,300). On page 16 the mode and method table labels look swapped; the code sample has the right order.
- The hand-written Sobel sample keeps the 8-bit output type, so negative gradients are cut to zero and edges of one polarity vanish. Use a signed or float output type in real code (our remark, not in the handout).
- There is no coding homework. Trainees are asked how to find the armor plate on a pictured infantry robot, which plate features to use and which OpenCV functions might help. No solution is given here.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Masks and bitwise operations |
| 2-3 | Thresholding and Otsu's method |
| 3-4 | Drawing circles, lines, rectangles and text |
| 5-6 | Point, Rect and RotatedRect |
| 6-7 | Cropping a region of interest |
| 7-9 | Noise types and convolution |
| 10-11 | Mean, median and Gaussian filters |
| 11-13 | Erosion, dilation, opening and closing |
| 13-14 | Sobel edge detection |
| 15 | Canny edge detection |
| 16-17 | Finding and drawing contours |
| 17 | Armor plate detection questions for trainees |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
