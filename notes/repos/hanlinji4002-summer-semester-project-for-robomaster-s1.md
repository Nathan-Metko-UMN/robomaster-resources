# RoboMaster EP summer course scripts: line following, marker photos, red-light stop (2026)

<!-- source: https://github.com/hanlinji4002/Summer-Semester-Project-for-Robomaster-S1 -->
<!-- section: s1-ep/projects -->
<!-- about: Summer course Python scripts for the DJI RoboMaster EP: PID line following, ArUco marker photos, red-light stopping and lap timing. -->

Python scripts by Hanlin Ji for a summer-term course on the DJI RoboMaster EP education robot. They cover PID line following, ArUco marker photos, red/green light stopping and lap timing, plus a combined final project. This is coursework, not code for a competition robot.

[Repository](https://github.com/hanlinji4002/Summer-Semester-Project-for-Robomaster-S1) · Python · 2026 · license: not stated · last change 2026-08-07

## What you need

- DJI RoboMaster EP robot
- Computer with a Wi-Fi connection to the robot
- Python 3.7 or newer
- DJI RoboMaster SDK (`robomaster` package, version not stated)
- OpenCV (`opencv-python`, version not stated)
- NumPy (version not stated)
- Blue or purple guide line and ArUco markers on the course

## Build and run

1. Install the libraries: `pip install robomaster opencv-python numpy`.
2. Connect the computer to the RoboMaster EP over Wi-Fi.
3. Open the script you want and edit the settings block at the top: `V_BASE` (base forward speed), `KP_LINE` (line-following proportional gain), `PITCH_DEG` (gimbal down angle), `MARKER_TARGET_ID` (marker to react to).
4. Start the combined demo with `python robot_finalproject.py`. The other scripts are run the same way, one at a time.

## Where things are

| Path | What is there |
|---|---|
| [`robot_finalproject.py`](https://github.com/hanlinji4002/Summer-Semester-Project-for-Robomaster-S1/blob/main/robot_finalproject.py) | Final project: follows the blue line, stops at the target marker, centers on it, takes a photo, then resumes the line |
| [`README.md`](https://github.com/hanlinji4002/Summer-Semester-Project-for-Robomaster-S1/blob/main/README.md) | Chinese overview: table of scripts, short method descriptions, install command, tuning parameters |

## Good to know

- Every script except `robot_finalproject.py` has a Chinese file name; the README table explains each. They cover photos of markers 1 to 5, multiple markers, stop at marker, centered photo, line-loss recovery, red-light stop, a racing version, and blue-line and purple-line lap timers.
- Line following uses PID on the line's offset in the camera image to set chassis rotation speed. Forward speed adapts to the size of the offset.
- Markers are detected by the RoboMaster SDK's built-in vision module. The chassis and gimbal then center the marker horizontally and vertically before the photo.
- Traffic lights are detected by measuring red and green areas in HSV color space against a threshold: red stops the robot, green lets it continue. This script also follows the blue line.
- The README gives no tuned gain values, speeds, lap times or detection accuracy.
- The code depends on the RoboMaster SDK, so using it on a custom-built robot would mean replacing the camera, chassis, gimbal and marker detection calls.
- The README lists a `marker_photos/` output folder, but it is not in the repository's file list. Check whether the scripts create it.
- No license is stated, and there is no `requirements.txt` that pins library versions. Ask the author before reusing the code.
- The GitHub repository name says S1, but the README names only the RoboMaster EP as the hardware. S1 support is not described.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
