# rm_auto_aim_tutorial: annotated notes on the rm_auto_aim ROS 2 auto-aim code (MA team)

<!-- source: https://github.com/RM-MA/rm_auto_aim_tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Chinese code notes on the serial driver and armor detector node setup in PIONEER's rm_auto_aim ROS 2 project, written for the MA vision group; no tracker or build guide. -->

Chinese study notes for the MA vision group on rm_auto_aim, the auto-aim project open-sourced by South China Normal University's PIONEER team. The README comments the constructors of the serial driver and armor detector nodes. It stops there: the tracker is not explained.

[Repository](https://github.com/RM-MA/rm_auto_aim_tutorial) · Makefile · MA (University of South China) · license: not stated · last change 2023-10-23

## What you need

- ROS 2 Humble (implied by the package name in the install command)
- ROS 2 serial driver package: `ros-humble-serial-driver`
- OpenCV, `cv_bridge` and `image_transport` (included by the detector)
- `tf2` and `tf2_geometry_msgs`
- C++ compiler that accepts designated initializers (a C++20 feature, per the notes)
- A serial link to the embedded controller; no board or camera model is named

## Build and run

1. Install the one dependency the README gives a command for: `sudo apt install ros-humble-serial-driver`.
2. Set the serial port in `serial_driver.yaml` (in the `config` folder of `rm_serial_driver`): device name, baud rate, `flow_control` (none, hardware, software), `parity` (none, odd, even), `stop_bits` (1, 1.5, 2).
3. Set the detector parameters for your camera and opponent: `detect_color` (0 red, 1 blue), `binary_thres` (default 160), and the `light.*` and `armor.*` limits.
4. Set the `debug` parameter to true to publish the binary, number and result images under `/detector/`. A callback lets you switch it while the node runs.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-MA/rm_auto_aim_tutorial/blob/main/README.md) | The tutorial: package layouts and commented code for the serial driver and armor detector nodes |
| [`src/`](https://github.com/RM-MA/rm_auto_aim_tutorial/tree/main/src) | Source folder; its contents are not shown in the listing used for this note |
| [`algorithm_SolveTrajectory.cpp`](https://github.com/RM-MA/rm_auto_aim_tutorial/blob/main/algorithm_SolveTrajectory.cpp) | Separate C++ file, by its name a trajectory solver; the README does not mention it |
| build/, install/, log/ | By their names, committed workspace build output; not useful for reading |

## Good to know

- The README has no build or launch commands and no measured results such as frame rate, latency or hit rate.
- Coverage is node setup only: parameters, publishers, service clients and opening the port. Packet format, CRC code, light bar matching, PnP pose solving and the tracker are not explained.
- Detection path: binary threshold, light bar and armor plate geometry limits, then a multilayer perceptron (`mlp.onnx`) that classifies the plate number, with a default confidence threshold of 0.7.
- Default armor limits: small plate center distance 0.8 to 3.2, large plate 3.2 to 5.5, maximum angle 35. Light bars: ratio 0.1 to 0.4, maximum angle 40. The README gives no units.
- The snippets are not compilable as printed: function bodies are pasted inside the constructor between asterisk lines. One repeated snippet calls `is_open()` where the original code calls `open()`.
- The printed `getParams()` declares `baud_rate` but never reads it from a parameter. Check the real source before relying on this section.
- Many topics (TF, QoS, services, RViz markers) are deferred to another document, `MA_vision_advanced.md`. The README links https://github.com/pym96/MA_training for the serial driver notes.
- The README says the original PIONEER author has stopped working on the project. The last change listed for this repository is 2023-10-23.
- No license is stated for this repository. Check the terms of the original rm_auto_aim project before reusing code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
