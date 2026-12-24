# OpenCV Three-Week Starter Handbook, Week 1 (v1.0.0), HFUT RM vision training

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: vision/tutorials -->
<!-- about: Seven-day OpenCV beginner syllabus with short Python samples and checklists for new vision group members; weeks 2 and 3 are only outlined. -->

A 15-page self-study plan for new vision group members who already know basic Python and C++, from a repository named hfut_rm_vision_training_materials, dated January 2026. Only week 1 (image basics) is written; weeks 2 and 3 exist only as an outline.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/OpenCV%20%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8%E6%89%8B%E5%86%8C%EF%BC%88%E7%AC%AC%E4%B8%80%E5%91%A8%EF%BC%89.ver.1.0.0.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 15 pages · Hefei University of Technology (HFUT) · 2026

## Key points

- Language strategy: prototype each algorithm in Python, then move the key modules to C++ for the robot. The handbook says C++ is usually 3 to 10 times faster on large numbers of frames.
- C++ setup is optional at first, but the final assessment requires C++. The daily exercises are optional and do not count toward the final grade.
- Every day has the same format: key functions, reading links, a skills checklist and a small coding task. This is easy to copy for your own recruit training.
- Week 1 order: image read/write, color spaces, resize/ROI/warps, thresholding, morphology, filtering, then video. All seven days include short Python samples; only Day 1 also has a C++ version.
- The color segmentation sample isolates a green ball in HSV with a lower bound of (35, 80, 40) and an upper bound of (85, 255, 255), to be tuned to the actual image.
- Filter advice: Gaussian blur for Gaussian noise, median blur for salt-and-pepper noise, bilateral filter when edges must stay sharp. The exercise compares them side by side with a mean filter.
- The week 1 project turns a video into ASCII art. The Python sample uses 2 characters on a 120 x 40 grid at about 30 fps; the C++ task asks for smooth playback and suggests 10 gray levels.
- Planned but not written here: week 2 covers edges, contours, HOG+SVM digit recognition and color tracking; week 3 covers feature matching, camera calibration, PnP, stereo and AprilTag, ending in a target positioning system.
- There is no RoboMaster-specific content such as armor plate detection. Most linked reading is in Chinese, so English readers gain mainly from the syllabus and code; the official OpenCV docs cover the same functions.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Goals, Python/C++ strategy, reading list, three-week outline |
| 4-5 | Folder layout and Git routine |
| 5-6 | Python and C++ environment setup |
| 6-7 | Day 1: image read, display, save |
| 8-9 | Day 2: color spaces and HSV segmentation |
| 9-10 | Day 3: resize, ROI, geometric transforms |
| 10-11 | Day 4: global, OTSU and adaptive thresholds |
| 11-12 | Day 5: morphology |
| 12-13 | Day 6: filtering and noise removal |
| 13-15 | Day 7: video processing and ASCII art sample |
| 15 | Week 1 checklist, C++ porting tips, C++ project |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
