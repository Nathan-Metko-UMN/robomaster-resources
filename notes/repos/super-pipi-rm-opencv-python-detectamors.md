# Rm_Opencv-python_DetectAmors: beginner Python OpenCV armor plate detection in a video file

<!-- source: https://github.com/Super-PiPi/Rm_Opencv-python_DetectAmors -->
<!-- section: vision/armor-detection -->
<!-- about: Beginner Python OpenCV script that finds armor plate light bars in a video file by blue-channel threshold and contour pairing, then outlines the plate. -->

A beginner script by GitHub user Super-PiPi that finds the two light bars of an armor plate in a recorded video and draws a green quadrilateral between them. It covers 2D detection only, for no specific robot. The README walks through the code step by step.

[Repository](https://github.com/Super-PiPi/Rm_Opencv-python_DetectAmors) · Python · license: not stated · last change 2025-07-11

## What you need

- Python (version not stated)
- OpenCV for Python (`cv2`, version not stated)
- NumPy
- A recorded video of an armor plate, such as an .mp4 file
- A desktop display, since results appear in an OpenCV window

## Build and run

1. Install OpenCV for Python and NumPy. The README gives no install command or versions.
2. Open the code in `shibiezhuangjiaban/`. The script file name is not given in the README.
3. Change the path in `cv2.VideoCapture(...)` to your own video. The README version points to a file in the author's home directory.
4. Run the script with Python. Frames appear in a window with the quadrilateral drawn in green. In the README code, a frame with no matching box prints an error and is skipped, so it is not shown.
5. Press `q` in the window to quit. The key is only checked on frames that are shown.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Super-PiPi/Rm_Opencv-python_DetectAmors/blob/main/README.md) | Step-by-step explanation in Chinese with nearly all of the code in snippets |
| [`shibiezhuangjiaban/`](https://github.com/Super-PiPi/Rm_Opencv-python_DetectAmors/tree/main/shibiezhuangjiaban) | Project folder; the name is pinyin for "recognize armor plate". Its contents were not listed |

## Good to know

- Preprocessing: takes the blue channel, sets pixels above 220 to white and the rest to black, then applies a 5x5 Gaussian blur.
- Filtering: looks at the 5 largest contours and keeps bounding boxes with height at least 2 times width and height over 10% of the image height. Distant plates with smaller light bars are therefore missed.
- Pairing: picks the two boxes with the smallest area difference, if it is under 10000 square pixels. Otherwise it uses the first box twice and draws only a line. Angle, spacing and height alignment are not checked, so unrelated bright objects can be paired.
- There is no team color check. Only the blue channel is thresholded, so white or other bright areas also pass, and red light bars may not be detected reliably without changing the channel or threshold.
- The corner points come from upright bounding boxes, not rotated ones, so the quadrilateral is less accurate when the plate is tilted.
- The README describes no number recognition, distance or pose estimate, tracking, trajectory calculation, or serial link to a gimbal. It is not a complete auto-aim system.
- `cv2.waitKey(45)` adds a wait of up to about 45 ms per frame, which limits display to roughly 22 frames per second. No speed or accuracy results are given.
- The README snippets have lost some indentation, one `try` uses a full-width colon, and no check for the end of the video is shown. Start from the file in the folder instead of pasting the snippets.
- No license is stated. The repository was created on 2025-07-10 and last changed on 2025-07-11.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
