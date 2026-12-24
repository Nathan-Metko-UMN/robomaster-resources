# RoboMaster EP Vision Patrol: line following with marker and red light detection

<!-- source: https://github.com/Ryankreys/RoboMaster-EP-Vision-Patrol-Target-Recognition -->
<!-- section: s1-ep/projects -->
<!-- about: Python program for the DJI RoboMaster EP that follows a blue line, aims the gimbal at numbered red markers, and stops at round red lights. -->

A single Python program for the DJI RoboMaster EP education robot. It follows a blue line, searches when the line is lost, aims the gimbal at numbered red markers, and stops at round red lights. The original file names call it a final-term code and report, so it appears to be coursework, not a competition robot project.

[Repository](https://github.com/Ryankreys/RoboMaster-EP-Vision-Patrol-Target-Recognition) · Python · license: not stated · last change 2026-06-07

## What you need

- DJI RoboMaster EP
- Computer with Wi-Fi to join the robot's access point
- Python 3.8+
- RoboMaster Python SDK (`robomaster`)
- OpenCV (`opencv-python`)
- NumPy
- Pillow

## Build and run

1. Install the libraries: `pip install robomaster opencv-python numpy pillow`
2. Power on the EP and switch it to AP connection mode.
3. Connect the computer to the EP's Wi-Fi network.
4. Run `python code.py` from the repository folder. The README gives an older Chinese file name that is not in the file list; `code.py` appears to be the same program.
5. Press `q` in the OpenCV window to stop.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Ryankreys/RoboMaster-EP-Vision-Patrol-Target-Recognition/blob/main/README.md) | Setup, run steps and method notes, in both English and Chinese |
| [`code.py`](https://github.com/Ryankreys/RoboMaster-EP-Vision-Patrol-Target-Recognition/blob/main/code.py) | The only code file: line patrol, marker detection, red light detection and robot control |
| [`marker1.png`](https://github.com/Ryankreys/RoboMaster-EP-Vision-Patrol-Target-Recognition/blob/main/marker1.png) | Visual marker image 1; `marker2.png` to `marker5.png` are the others |

## Good to know

- Line and marker detection come from the EP's built-in vision through the SDK (`sub_detect_info`), so those parts do not carry over to a custom competition robot.
- Line following drives forward at `x=0.2` and steers from the line's horizontal offset through `drive_speed`. The README gives no controller gains.
- When the line is lost, the robot rotates left and right, then tries to recover using the last direction in which the line was seen.
- For a red marker with ID 1 to 6, the chassis stops, the gimbal centers on it, and a boxed screenshot is saved as `02photo_*.png`. Only marker images 1 to 5 are included.
- Red light detection uses HSV range [0, 100, 100] to [10, 255, 255], Gaussian blur, then `cv2.HoughCircles`. Checking shape as well as color is meant to avoid stopping at red markers. Screenshots are saved as `02red_*.png`.
- The HSV range covers only the low end of red hue. Reds near hue 170 to 180 in OpenCV fall outside it, so expect to retune for your light and camera exposure.
- The README lists a project report and a driving video, but neither is in the top-level file list.
- No license is stated. The README gives no accuracy, speed or reliability results, and names no team or season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
