# Tianlu team: beginner armor plate detection in Python and OpenCV (2023-2024 season)

<!-- source: https://github.com/LinchCHN/RoboMaster_OpenCV -->
<!-- section: vision/armor-detection -->
<!-- about: Beginner red/blue armor plate detection in Python and OpenCV for MindVision cameras with 8 mm or 12 mm lenses; no trajectory compensation or prediction. -->

Teaching code by the Tianlu team that finds red and blue armor plates with basic classical image processing and a MindVision camera. Written for new vision group members. Detection only: trajectory compensation, armor type recognition, spinning-target prediction and power rune aiming were planned, not included.

[Repository](https://github.com/LinchCHN/RoboMaster_OpenCV) · Python · Tianlu (school not stated) · 2024 · license: not stated · last change 2024-04-02

## What you need

- MindVision camera with its driver and the official `mvsdk` Python SDK
- Lens matching the code version: 8 mm or 12 mm
- Intel NUC 8 or NUC 12 mini PC (the team's hardware)
- USB-to-TTL adapter with CH340 driver, for serial to the RoboMaster A board
- Python 3.8 (README advises at least 3.5)
- OpenCV 3.4.2, built from source by the team
- Python packages: numpy and serial
- CUDA 12.2, PyTorch and Anaconda: listed for other models; the current code hardly needs a GPU

## Build and run

1. Install Python 3.8 and OpenCV 3.4.2, then `pip install numpy`. The README says to install `serial` the same way; the usual serial port package on pip is `pyserial`.
2. Install the MindVision camera driver and make sure Python can import `mvsdk`.
3. For serial output, install the CH340 driver and connect the USB-to-TTL adapter. On the team's NUCs, the USB port nearest the power switch was always COM3.
4. Run `blueMV12mm.py` with a MindVision camera and 12 mm lens. The README calls this demo version `blue12mm`; the name suggests it looks for blue armor.
5. Adjust the lens aperture while watching the detection result on an armor plate.
6. If you package it with pyinstaller, copy `mvsdk` next to the generated exe. The team used a .bat file to start the program at boot.

## Where things are

| Path | What is there |
|---|---|
| [`blueMV12mm.py`](https://github.com/LinchCHN/RoboMaster_OpenCV/blob/main/blueMV12mm.py) | Demo version for the 12 mm lens; start here |
| [`MindVision12mm/`](https://github.com/LinchCHN/RoboMaster_OpenCV/tree/main/MindVision12mm) | Past versions with the distance function fitted to the 12 mm lens |
| [`MindVision8mm/`](https://github.com/LinchCHN/RoboMaster_OpenCV/tree/main/MindVision8mm) | Past versions with the distance function fitted to the 8 mm lens |
| [`SDK/`](https://github.com/LinchCHN/RoboMaster_OpenCV/tree/main/SDK) | Not described in the README; by its name, probably the camera SDK files |
| [`README.md`](https://github.com/LinchCHN/RoboMaster_OpenCV/blob/main/README.md) | Environment, hardware and folder notes, in Chinese |

## Good to know

- The distance function depends on the lens. The code comes in separate 8 mm and 12 mm versions, so another lens or camera will need its own distance calibration.
- OpenCV versions differ in what the contour function returns. If you get a contours error, add or remove the leading `_,` in that line.
- The README gives no accuracy, frame rate, range or latency figures, and does not document the serial message format for the A board.
- The README suggests adding YOLO or a four-point model on top of this code. It does not say that any trained model is included.
- The team had no suitable USB 3.0 slip ring, so the mini PC rides above the yaw axis. They warn that a NUC 12 needs 20 V at 6 A, with thick wires and wide traces on the expansion board.
- One more top-level folder, with a Chinese name meaning early concept tests, holds HSV color detection trials using a driver-free USB camera at short exposure or small aperture.
- No license is stated, so ask the author before reusing the code. The last change was on 2024-04-02.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
