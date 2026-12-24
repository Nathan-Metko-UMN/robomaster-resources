# Notes on Detecting Moving Objects in Video (OpenCV 1.x era, 2015)

<!-- source: https://bbs.robomaster.com/article/1709 -->
<!-- section: vision/tutorials -->
<!-- about: Short 2015 study note comparing background subtraction, frame differencing and optical flow for detecting moving objects, with old OpenCV C calls. -->

A 13-page Chinese study note, dated December 2015, on classic moving-object detection with a fixed camera. Shared in a post about learning vision algorithms; no team is named. It is general theory with old OpenCV C calls, not RoboMaster code. Its text gives no test results; pages 6 and 8-10 had no readable text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/18/164607hwkuypkiriii8x4a.attach/%E8%A7%86%E9%A2%91%E4%B8%AD%E7%89%A9%E4%BD%93%E6%A3%80%E6%B5%8B%E6%96%B9%E6%B3%95%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1709) · 13 pages

## Key points

- Pipeline: capture video, convert format, denoise, extract the foreground, reduce environmental error, extract features, then track. Thresholds must be retuned for each scene and lighting condition.
- Filter trade-offs: a neighborhood mean removes more noise as the window grows but blurs more. Weighting pixels near the center more heavily keeps edges better. Nonlinear filters such as the median preserve local detail but run slower. The document wrongly calls the Gaussian filter nonlinear.
- Cleanup after filtering: erosion removes small noise specks, dilation fills gaps inside the target, and flood fill completes a shape when only its edge was found. The example target is a small ball whose center is the mean of its pixel coordinates.
- Background subtraction is described as fast, accurate and easy to implement, but it depends on a good background image. The note takes the first frame as background and keeps updating it with cvRunningAvg, where alpha sets the weight of each new frame.
- Frame differencing compares adjacent frames and adapts well to changing scenes, but it leaves holes inside the moving object, so the foreground cut-out is less accurate.
- Optical flow gives each pixel a velocity vector and looks for breaks in the flow field. It needs no prior scene knowledge and carries 3D structure information, but most versions are too slow for real-time use.
- The code uses the old OpenCV C interface (cvSmooth with a 3-wide Gaussian, cvErode, cvDilate, cvRunningAvg). Use the modern C++ or Python equivalents instead of copying it.
- Limit for robot use: background subtraction assumes a still camera, so it does not carry over directly to a camera on a moving gimbal. This is our comment, not a claim in the document.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Overview of background and frame differencing |
| 2-3 | Pipeline, smoothing filters, erosion, dilation and fill |
| 3-4 | Background setup and updating, OpenCV calls |
| 5 | Edge detection and segmentation types |
| 7 | Threshold segmentation |
| 11-12 | Tuning advice, frame differencing |
| 12 | Background subtraction |
| 12-13 | Optical flow, strengths and limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
