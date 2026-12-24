# Two-frame differencing motion detection for the RM defense tower (NEFU member, 2015)

<!-- source: https://bbs.robomaster.com/article/1402 -->
<!-- section: vision/tutorials -->
<!-- about: Short 2015 tutorial on finding moving robots from a defense tower camera with two-frame differencing and a 5x5 density filter in OpenCV. -->

A 9-page forum tutorial from November 2015 by a student at Northeast Forestry University's innovation lab. It finds moving robots from a defense tower camera with OpenCV 2. It is old: it targets an early-season tower and uses classical motion detection, not armor plate detection.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/18/213620cc7pm7667tiby776.attach/%E5%9F%BA%E4%BA%8E%E5%B8%A7%E5%B7%AE%E6%B3%95%E7%9A%84%E8%BF%90%E5%8A%A8%E6%A3%80%E6%B5%8B%E5%9C%A8RM%E9%98%B2%E5%BE%A1%E5%A1%94%E7%9A%84%E5%BA%94%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/1402) · 9 pages · Northeast Forestry University

## Key points

- Frame differencing was picked over optical flow because it is simpler and light enough for real time.
- It compares two frames, not the usual three. The author found three-frame differencing cleaner but too insensitive to slow, small targets, especially ones moving radially.
- Steps: convert to grayscale, take the absolute difference of the current and previous frames, then binarize. The robot outline shows up, along with a lot of salt-and-pepper noise from lighting and the sensor.
- Median filtering removed the noise but cost too much compute in the author's test, so it was dropped. No timing figures are given.
- Replacement noise filter: convolve the binary image with a 5x5 all-ones kernel to count white pixels nearby, then threshold that density map. Scattered noise has low density and robot edges have high density.
- Dilating 20 times and eroding 10 times then fills the moving region. Connected regions are filtered by contour perimeter, and boundingRect gives the target position.
- Admitted weakness: as a robot slows to a stop, detection breaks into scattered fragments and tracking is lost. Camera shake can also lose the target.
- Suggested fixes: limit how fast the target rectangle may change size and position between detections, and use template matching once the target stops. Template matching is left to a follow-up article.
- The full Visual Studio 2015 project is not included. The author offered to share it after the next article if more than 100 people showed support.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Method choice: optical flow, three-frame and two-frame differencing |
| 2 | Screenshot of the running program |
| 3-4 | Difference image, noise problem and the density idea |
| 5 | Density filter, binarization, dilation and erosion |
| 6-8 | Connected regions, perimeter filter and bounding rectangle |
| 8-9 | Failure when targets stop, rectangle limits and template matching |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
