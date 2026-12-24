# Radar Counter-UAV: laser aiming at drone modules, PnX (HKUST Guangzhou), 2026

<!-- source: https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Counter-UAV -->
<!-- section: vision/radar -->
<!-- about: Python code for a 2026 radar station that detects the lit module on a drone with classical vision and aims a laser gimbal at it over serial, with boresight calibration and video replay. -->

Python runtime for the radar station that finds the lit counter-drone module on an enemy drone with classical vision and steers a laser gimbal over serial. By PnX, HKUST Guangzhou. Includes runtime, tests, and calibration tools, but no hardware design is listed.

[Repository](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Counter-UAV) · Python · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2026 · license: not stated · last change 2026-05-31

## What you need

- Hikvision industrial camera (model not stated); a Python wrapper for the Hikvision MVS SDK on Linux is included
- Linux for the live camera path (the wrapper folder is `MvImport_Linux`)
- Gimbal carrying a camera and laser, controlled over serial (example port `/dev/ttyACM0`)
- Gimbal firmware that accepts the `simple_gimbal_a5_fixed` serial protocol
- Python with the packages in `runtime/requirements.txt` (versions not given in the README)

## Build and run

1. Install dependencies: `cd runtime`, then `python -m pip install -r requirements.txt`.
2. Try it without a camera: `python -m aiming.app --config aiming_config.yaml --mode video --source samples/replay.mp4 --show`. Supply your own video; no `samples` folder appears in the README's directory tree.
3. Test the gimbal serial link: `python simple_gimbal_link_test.py --port /dev/ttyACM0 --role vision --mode txrx`.
4. Fix the camera, laser and gimbal rigidly with camera and laser as parallel as possible. Put a visible target near the real engagement distance, usually over 10 m, and turn the laser on.
5. Calibrate the boresight from `runtime`: `python boresight_calibration.py --config aiming_config_competition_hik.yaml --show`.
6. In the calibration window, move the crosshair onto the laser spot and press `s`. This saves `boresight.u_L` and `boresight.v_L` to the config.
7. Start the competition setup with the Hikvision camera: `python -m aiming.app --config aiming_config_competition_hik.yaml --show`.

## Where things are

| Path | What is there |
|---|---|
| `runtime/aiming/` | Main program, pixel-angle control and gimbal serial protocol |
| `runtime/module_detection/` | Classical vision detector for the lit module |
| `runtime/tracking/` | State machine, delay prediction and tracking helpers |
| `runtime/aiming_config_competition_hik.yaml` | Competition configuration for the Hikvision camera |
| `runtime/aiming_config.yaml` | Configuration template for local video and debugging |
| `runtime/boresight_calibration.py` | Tool that records where the laser lands in the image |
| `runtime/simple_gimbal_link_test.py` | Serial link test for the gimbal |
| `runtime/hik_camera.py` | Hikvision camera code |
| `runtime/uav_detection/` | Region-of-interest compatibility helpers only; no drone detection model |
| `runtime/tests/` | Unit tests for the runtime |
| [`calibration/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Counter-UAV/tree/main/calibration) | Camera calibration script, its configuration and a separate README |

## Good to know

- Detection extracts the module's glowing regions, groups the light bars into an upper and a lower row, then checks for a valid 4-point or 6-point structure. The default setup needs no model weights or training data.
- Aiming uses the pixel offset between the module center and the calibrated laser spot, converted to small yaw and pitch corrections with the camera intrinsics. The image center is not used as the aim point.
- Default settings: `pipeline.mode: module_only`, `uav_detection.enabled: false`, `aiming.solve_mode: pixel_angle`, `serial.protocol: simple_gimbal_a5_fixed`.
- The README estimates that a 5 cm camera-to-laser offset at 10 m is 0.286 degrees. Calibrating at long range absorbs this offset for targets near the calibration distance.
- Remaining error sources named: target distance differing from calibration distance, camera and laser not parallel, loose mounting, manual selection of the laser spot, and module center detection error.
- Repeat the boresight calibration whenever the camera, laser or gimbal shifts. For another robot, also calibrate your own camera intrinsics and match the serial protocol on the gimbal side.
- The README gives no measured hit rate, detection range, frame rate or latency.
- The README does not cover gimbal mechanics, laser model, embedded firmware, the serial frame layout, or how to install the Hikvision SDK.
- No license is stated, so ask the team before reusing the code. The repository was created and last changed on 2026-05-31.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
