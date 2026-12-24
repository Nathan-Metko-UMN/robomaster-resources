# RM-Hunter: armor plate auto-aim for RoboMaster EP on a Huawei Atlas 200I DK A2

<!-- source: https://github.com/BlueDarkUP/AIRS-RM-2025 -->
<!-- section: s1-ep/projects -->
<!-- about: Python armor plate auto-aim for RoboMaster EP on a Huawei Atlas 200I DK A2, with YOLO detection, Kalman tracking and PID plus feedforward gimbal control, but no projectile drop compensation. -->

Python auto-aim for a DJI RoboMaster EP or EP Core with a USB camera. It detects armor plates with a YOLO model on a Huawei Ascend board, tracks them, moves the gimbal and fires. By GitHub user BlueDarkUP; no team is named. The full loop is described, but without trajectory compensation or chassis control.

[Repository](https://github.com/BlueDarkUP/AIRS-RM-2025) · Python · license: MIT · last change 2025-08-05

## What you need

- Huawei Ascend Atlas 200I DK A2 developer kit
- DJI RoboMaster EP or EP Core
- Standard USB camera
- Serial device for commands (microcontroller or USB-to-TTL module), 115200 baud, 8-N-1
- Huawei CANN toolkit installed, with its environment variables set
- Python, virtual environment recommended (no version given)
- Python packages: numpy, opencv-python, pyserial, scipy (no versions given)

## Build and run

1. Install the CANN toolkit on the Atlas board and set its environment variables.
2. Create `requirements.txt` yourself with numpy, opencv-python, pyserial and scipy (it is not in the repository), then run `pip install -r requirements.txt` in your virtual environment.
3. Keep `16.om` and `labels.txt` in the project root, or change `DEFAULT_MODEL_PATH` and `DEFAULT_LABEL_PATH` in `config.py`.
4. In `config.py`, tune the gimbal PID values (`GIMBAL_YAW_KP_INIT`, `GIMBAL_PITCH_KP_INIT` and others).
5. For distance estimation, set `PIXEL_HEIGHT_AT_CALIBRATION_DISTANCE` and `CALIBRATION_DISTANCE_METERS` in `config.py` from your own camera calibration.
6. Connect the serial device to `/dev/ttyAMA0` on the Atlas board.
7. Run `chmod +x start.sh`, then `sudo ./start.sh`. The script activates the virtual environment, loads the environment variables and starts `serial_listener.py`.
8. Send the string `1` over serial to attack blue targets, or `2` to attack red targets. The robot then finds and shoots targets by itself, and the program exits when the task is done.

## Where things are

| Path | What is there |
|---|---|
| [`config.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/config.py) | Global settings: PID values, file paths, thresholds, distance calibration |
| [`start.sh`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/start.sh) | Main start script, run with sudo |
| [`serial_listener.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/serial_listener.py) | Listens on the serial port and starts the red or blue task |
| [`main_shoot_blue.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/main_shoot_blue.py) | Task script for attacking blue targets |
| [`main_shoot_red.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/main_shoot_red.py) | Task script for attacking red targets |
| [`autoaim.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/autoaim.py) | Main auto-aim module that wraps the system's functions |
| [`detector.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/detector.py) | Detection and tracking: target processing, selection and drawing |
| [`tracker.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/tracker.py) | Tracker class with the Kalman filter and target state |
| [`Calcu_distance_api.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/Calcu_distance_api.py) | Distance estimation |
| [`GetZDgree_api.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/GetZDgree_api.py) | Angle estimation |
| [`16.om`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/16.om) | Detection model in Ascend format; its labels are in `labels.txt` |
| [`det_utils.py`](https://github.com/BlueDarkUP/AIRS-RM-2025/blob/main/det_utils.py) | Low-level detection helpers such as non-maximum suppression |

## Good to know

- The target robot is the commercial RoboMaster EP, not a student-built competition robot. Using it elsewhere would mean at least replacing the gimbal and shooter control and retuning the PID values.
- There is no trajectory model for projectile drop. The README lists drop compensation by distance as future work, along with chassis following or dodging, multi-robot targeting and a web monitor.
- Target choice scores distance, angle and area. The current target is kept unless another scores clearly higher, which limits gimbal swinging between plates.
- A Kalman filter smooths target position and estimates velocity. That velocity is used to lead the target and as feedforward on top of the gimbal PID.
- After lock-on, an HSV color check confirms whether the plate is red or blue. The state machine has four states: idle patrol, searching, tracking and coasting after target loss.
- The model is supplied as an Ascend `.om` file. No training data, training code or source model is listed, so retraining or moving to another accelerator needs your own model.
- The README gives no measured results: no frame rate, latency, hit rate or range.
- The README says to rename `start.sh.txt` to `start.sh`, but the file list already has `start.sh`, so skip that step. It also does not say how the EP connects to the Atlas board or name a robot SDK.
- MIT license. The repository is archived, was last changed on 2025-08-05 and has 4 stars, so do not expect fixes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
