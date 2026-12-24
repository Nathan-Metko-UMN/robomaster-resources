# Vision Training 10: Classical Armor Plate Detection with OpenCV (CSU FYT, 2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/armor-detection -->
<!-- about: Training handout on classical light bar armor plate detection in C++ OpenCV, with code snippets, threshold trade-offs and a practice assignment. -->

Handout for the tenth vision group training session of team FYT, Central South University, dated 2023-12-23 for the 2024 season. It teaches light bar armor detection in C++ and sets the first hands-on assignment for recruits.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD10-OpenCV3.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 12 pages · FYT, Central South University · 2024

## Key points

- The pipeline is: binarize the image, find light bars, pair them into armor plates, then read the number. The team still teaches this classical method because it is efficient compared with deep learning detectors. Number recognition is only a commented-out placeholder here.
- Three ways to binarize are compared. Red/blue channel subtraction is fast but sensitive to lighting; HSV thresholding tolerates lighting changes but its color conversion is slow; plain grayscale brightness thresholding is what the team uses.
- Reason for the brightness choice: exposing an industrial camera enough to read the plate number overexposes the light bar centers, so red and blue values become equal. Channel subtraction then gives broken contours that need morphological repair.
- Color is decided after detection: red and blue pixel values are summed along each light bar contour and the larger sum wins. The code expects RGB channel order, while OpenCV loads images as BGR by default.
- Light bars come from external contours fitted with minimum-area rotated rectangles, then filtered by width-to-length ratio and tilt angle.
- Every pair of light bars in the enemy color is tested as a possible plate. Suggested checks are parallelism, similar length and a plausible plate aspect ratio; results are typed as small, large or invalid. The body of that check is not given.
- The assignment is a program that reads a video, detects plates in each frame and draws the results. It needs separate pipeline and detector classes in their own files, algorithm code in an rm namespace, a minimal main function and functions of roughly 120 lines at most.
- Parameters must be loaded from a YAML file with yaml-cpp. The sample config uses a binary threshold of 100, minimum light bar area of 20 and maximum tilt of 40 degrees.
- Treat the code as teaching snippets, not a buildable project: there are missing braces, misspelled names and a tilt angle field that is declared under a different name. The sample ratio limits of 1.0 to 5.0 also do not suit the code's short/long ratio, which is below 1.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Detection pipeline and why to binarize |
| 3-4 | Channel subtraction, HSV and brightness thresholding compared |
| 4-6 | Light bar detection, geometry checks and color decision |
| 7 | Pairing light bars into armor plates |
| 8-9 | Detector class structure |
| 9-10 | Training assignment, flowchart and code requirements |
| 10-11 | YAML config example and yaml-cpp usage |
| 11-12 | OpenCV in Python with numpy arrays |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
