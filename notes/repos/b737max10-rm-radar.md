# RM-Radar: single-camera radar station software, Pikachu (Fujian Normal University), 2024

<!-- source: https://github.com/B737MAX10/RM-Radar -->
<!-- section: vision/radar -->
<!-- about: Python radar station software from Pikachu (2024) that locates and identifies robots with one camera, two-stage YOLO and a four-point homography, then sends map positions over serial. -->

Python program for the radar station by team Pikachu of Fujian Normal University, 2024 season. It finds robots of both teams in one overhead camera stream, reads their armor plate numbers, converts positions to 2D field map coordinates and sends them over serial.

[Repository](https://github.com/B737MAX10/RM-Radar) · Python · PKA Team (Fujian Normal University) · 2024 · license: not stated · last change 2025-09-03

## What you need

- One industrial camera overlooking the whole field (model not stated)
- Python with the packages in `requirements.txt` (versions not given in the README)
- OpenCV (`cv2.findHomography` is used for the map transform)
- Serial connection for sending coordinates to the competition side
- A preset 2D image of the field map

## Build and run

1. The README gives no install or launch commands. `requirements.txt` lists the Python dependencies; `main.py` and `demo.py` look like the entry points, judging by name only.
2. Calibration, part 1: load the video source and click four source points on its first frame.
3. Calibration, part 2: click the four matching points on the 2D field map. The program computes the homography and shows a mapped preview image.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/B737MAX10/RM-Radar/blob/master/README.md) | Chinese description of the detection and positioning method, with pictures |
| [`main.py`](https://github.com/B737MAX10/RM-Radar/blob/master/main.py) | Probably the main program (judged by name) |
| [`demo.py`](https://github.com/B737MAX10/RM-Radar/blob/master/demo.py) | Probably a demo run (judged by name) |
| [`radar.py`](https://github.com/B737MAX10/RM-Radar/blob/master/radar.py) | Probably the core radar logic (judged by name) |
| [`myserial.py`](https://github.com/B737MAX10/RM-Radar/blob/master/myserial.py) | Probably the serial communication code (judged by name) |
| [`crc.py`](https://github.com/B737MAX10/RM-Radar/blob/master/crc.py) | Probably checksum code for the serial messages (judged by name) |
| [`arguments.py`](https://github.com/B737MAX10/RM-Radar/blob/master/arguments.py) | Probably command line or runtime options (judged by name) |
| [`configs/`](https://github.com/B737MAX10/RM-Radar/tree/master/configs) | Probably configuration files (judged by name) |
| [`weights/`](https://github.com/B737MAX10/RM-Radar/tree/master/weights) | Probably trained network weights; contents not checked |
| [`models/`](https://github.com/B737MAX10/RM-Radar/tree/master/models) | Probably network model definitions; contents not checked |
| [`requirements.txt`](https://github.com/B737MAX10/RM-Radar/blob/master/requirements.txt) | Python dependency list |

## Good to know

- Detection has two stages: a YOLO network finds robots in the full frame and each is classed as friend or enemy, then a second network reads the armor plate number inside each robot's box to identify the robot.
- Position is the center of the robot's bounding box passed through one homography from four point pairs. The README describes no depth sensor and no height correction, so expect errors on raised ground, where a single flat mapping does not hold.
- The four point pairs are clicked by hand, so the calibration depends on click accuracy and has to be redone if the camera moves.
- The team reports a top-10 finish and a second prize. The README does not name the event and gives no detection accuracy, position error or frame rate.
- Not stated in the README: camera model, computer or GPU, operating system, YOLO version, training data, and serial port settings.
- For another season, check the field map image, the serial message format and the armor number classes against the current rules. The code dates from the 2024 season.
- No license is stated, so reuse terms are unclear. Ask the authors before reusing the code.
- The repository was created and last changed on 2025-09-03, and its GitHub description says it is for personal use. The visible text shows no sign of ongoing maintenance.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
