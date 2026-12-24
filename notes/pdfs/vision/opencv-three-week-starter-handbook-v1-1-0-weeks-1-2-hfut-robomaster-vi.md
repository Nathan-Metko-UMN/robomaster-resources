# OpenCV Three-Week Starter Handbook, v1.1.0 (weeks 1-2), HFUT RoboMaster vision training

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: vision/tutorials -->
<!-- about: Day-by-day OpenCV beginner course with Python code, from image basics to HOG + SVM and color tracking; week 3 is not written yet. -->

A day-by-day OpenCV course from the HFUT RoboMaster vision training repository, dated January 2026. It is for new members who already know basic Python and C++. This version covers days 0-14; week 3 is only an outline.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/OpenCV%20%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8%E6%89%8B%E5%86%8C%20%EF%BC%88%E7%AC%AC%E4%BA%8C%E5%91%A8%EF%BC%89.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 25 pages · Hefei University of Technology (HFUT) · 2026

## Key points

- Each study block lists key concepts, links, a skills checklist and a small coding task. The tasks are optional and do not count toward the final grade, so the format is easy to copy for your own recruits.
- Language plan: prototype in Python, then port key modules to C++ for the robot. C++ setup can wait at first, but the final assessment requires C++. The authors say C++ is usually 3-10 times faster when processing many frames.
- Week 1 covers image I/O, color spaces, resizing and warps, thresholding, morphology, filtering and video. The final task is a C++ video-to-ASCII converter, with 10 gray levels suggested instead of the 2 in the Python sample.
- Filter choice on day 6: Gaussian for Gaussian noise, median for salt-and-pepper noise, bilateral when edges must stay sharp. Day 5 uses opening to remove specks and closing to fill small holes.
- Starting HSV ranges in OpenCV units: green (35,80,40) to (85,255,255), blue (100,80,40) to (130,255,255). The blue tracking demo ignores regions of 500 px or less. Tune all of these for your camera and lighting.
- Day 9 classifies shapes from Canny edges (50/150) and polygon approximation at 2% of the perimeter. Contours under 200 px in area are skipped, and anything without 3 or 4 corners is labeled a circle, so treat it as a demo only.
- Days 10-11 train a HOG + linear SVM digit classifier twice, in scikit-learn and in OpenCV's own SVM module. The authors recommend the OpenCV version for C++ because scikit-learn is tied to Python. No accuracy figures are given.
- Our check of the digit code: it multiplies 0-16 pixel values by 16 and casts to uint8, so full-brightness pixels (256) can wrap to 0. Scale by 15 or clip first. Some putText lines on pages 18, 20 and 21 are also cut off.
- Day 14 has four review tasks: your own handwritten digits, multi-color tracking, shape analysis, and tracking a target with AprilTags (tag25h9, IDs 0-3) at its corners. Tips: use the tags to find the region of interest, and try K-means or a small trained classifier for sturdier color detection.
- Limits: there is no armor plate detection, auto-aim or robot deployment here. Week 3 (corners, SIFT/ORB, calibration, PnP, stereo, AprilTag) is unwritten in this version, and most linked study material is in Chinese.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Goals, study strategy, recommended resources, three-week schedule |
| 4-6 | Folder layout, Git routine, Python and C++ setup |
| 6-9 | Days 1-2: image I/O, color spaces, HSV masking |
| 9-11 | Days 3-4: resizing, ROI, warps, thresholding |
| 11-14 | Days 5-6: morphology and noise filters |
| 14-16 | Day 7: video, ASCII-art task, Python to C++ porting tips |
| 16-18 | Days 8-9: edges, contours, shape detection code |
| 18-22 | Days 10-11: HOG + SVM digit classifier code |
| 22-23 | Days 12-13: color tracking and connected components |
| 23-25 | Day 14: review tasks and AprilTag-cornered target |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
