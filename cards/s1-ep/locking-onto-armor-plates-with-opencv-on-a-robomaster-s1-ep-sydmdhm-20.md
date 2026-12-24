# Locking onto armor plates with OpenCV on a RoboMaster S1/EP (sydmdhm, 2022)

<!-- source: https://github.com/sydmdhm/RoboMaster-EP-OPencv -->
<!-- section: s1-ep/projects -->
<!-- about: Short beginner guide to setting up Python and OpenCV and finding armor plates by contours on a RoboMaster S1/EP. -->

A 5-page beginner guide from the GitHub repo sydmdhm/RoboMaster-EP-OPencv, dated February 2022. It covers Python setup and outlines a classical contour method for finding armor plates on the RoboMaster S1/EP education robots, not competition robots.

[Chinese PDF](https://raw.githubusercontent.com/sydmdhm/RoboMaster-EP-OPencv/main/%E4%BD%BF%E7%94%A8opencv%E5%AE%9E%E7%8E%B0%E8%A3%85%E7%94%B2%E6%9D%BF%E9%94%81%E5%AE%9A.pdf) · [Repo](https://github.com/sydmdhm/RoboMaster-EP-OPencv) · 5 pages

## Key points

- Environment: Anaconda with a dedicated Python 3.8.12 environment. The author picks that version because the RoboMaster SDK needs it, so vision results can later drive the robot.
- Library versions are pinned: opencv-python and opencv-contrib-python, both 4.5.4.60, installed with pip. NumPy is added by hand only if it did not install with them.
- The outline uses classical image processing: smooth each frame with a mean or Gaussian filter, make an outline image, extract contours, then filter by size and discard stray lines and open shapes. No threshold values are given.
- Remaining contours are simplified to polylines with fewer points to check the shape. A bounding box then gives the plate's center point.
- The center point is meant to feed PID control of the gimbal so the robot locks onto the plate. The PDF gives no gains, detection or control code, or test results.
- The author develops on a pre-recorded video instead of a live robot, and reads the frame width and height first so the target position can be expressed as a proportion of the screen.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Anaconda, PATH setup and the Python 3.8.12 environment |
| 4 | Image arrays, Fourier transform basics and pip install commands |
| 5 | Ten-step armor plate detection outline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
