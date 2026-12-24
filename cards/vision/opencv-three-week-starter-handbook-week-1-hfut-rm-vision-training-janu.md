# OpenCV Three-Week Starter Handbook, Week 1 (HFUT RM vision training, January 2026)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: vision/tutorials -->
<!-- about: Day-by-day first week of an OpenCV course for new vision members, with Python samples, checklists and a C++ week project. -->

Self-study plan for new vision group members who already know basic Python and C++. It comes from the hfut_rm_vision_training_materials repository. Version 1.0.0 covers only setup and days 1 to 7; week 2 was still being written and week 3 is only outlined.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/OpenCV%20%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8%E6%89%8B%E5%86%8C%20%EF%BC%88%E7%AC%AC%E4%B8%80%E5%91%A8%EF%BC%89.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 16 pages · HFUT (Hefei University of Technology) · 2026

## Key points

- Language plan: prototype each algorithm in Python, then move the key parts to C++ for speed on the robot. C++ setup can wait at first, but the group's final assessment requires C++.
- Each day has the same four parts: key concepts and API names, reading links, a skills checklist, and a small coding task. The tasks are optional and do not count toward the final assessment.
- Setup uses a conda environment with Python 3.10 plus opencv-python, opencv-contrib-python, numpy and matplotlib. Members keep one folder per day and are advised to push daily progress to Git.
- Week 1 order: image read/write, color spaces, resize/ROI/warps, thresholding, morphology, filtering, then video. Short Python samples accompany every day; only day 1 also has a C++ version.
- The day 2 task isolates a green ball in HSV. The sample range is H 35-85, S 80-255, V 40-255, to be tuned for the actual image.
- Day 4 compares a fixed threshold of 127, Otsu, and adaptive Gaussian (block 11, constant 2) on one image. Adaptive thresholding is the suggested choice for uneven lighting.
- Filter choice on day 6: Gaussian blur for Gaussian noise, median for salt-and-pepper noise, bilateral when edges must stay sharp.
- Week 1 project: turn a video into ASCII art. The Python sample shrinks frames to 120x40 and uses 2 characters; the C++ assignment asks for smooth playback and suggests 10 gray levels.
- Porting notes: both languages use BGR order, numpy arrays correspond to cv::Mat, and data types must match. The authors estimate C++ is usually 3 to 10 times faster on many frames.
- The outline is reusable as a syllabus. Week 2: edges, contours, HOG+SVM digits, color tracking. Week 3: SIFT/ORB, camera calibration, PnP, stereo, AprilTag, and a target-locating project.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Goals, learning strategy, recommended reading |
| 2-3 | Three-week schedule and expected results |
| 3-4 | Folder layout and Git routine |
| 5-6 | Day 0: Python and C++ setup |
| 6-7 | Day 1: image read, show, save |
| 8-9 | Day 2: color spaces and HSV segmentation |
| 9-10 | Day 3: resize, ROI, geometric transforms |
| 10-11 | Day 4: thresholding |
| 12-13 | Day 5: morphology |
| 13-14 | Day 6: filtering and noise removal |
| 14-15 | Day 7: video and ASCII art task |
| 16 | Week 1 checklist, C++ porting tips, week project |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
