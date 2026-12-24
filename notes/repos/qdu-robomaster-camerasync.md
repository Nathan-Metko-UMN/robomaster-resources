# CameraSync: IMU-clocked camera trigger module for LibXR, QDU RoboMaster, 2026

<!-- source: https://github.com/QDU-Robomaster/CameraSync -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ module from Qingdao University that triggers a camera from IMU timestamps and reports each trigger edge's time for image matching. -->

C++ module for the embedded controller by the Qingdao University team. It pulses one GPIO to trigger a camera, using IMU message timestamps as the clock, and reports the time of every trigger edge so the onboard computer knows when each image was triggered. No robot type is named. Protocol and timing are documented.

[Repository](https://github.com/QDU-Robomaster/CameraSync) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 · last change 2026-12-02

## What you need

- LibXR (its bundled Eigen supplies the IMU sample type)
- A microcontroller board with a LibXR BSP; no specific board is named
- One GPIO output wired to the camera's hardware trigger input
- A camera with a hardware trigger input; no model is named
- An IMU Topic of type `Eigen::Matrix<float, 3, 1>` stamped with the sensor sampling time
- `xrobot` command-line tool, used to add the module instance
- CMake and a C++ compiler on a PC to run the tests

## Build and run

1. Add the module to an XRobot/LibXR project: `xrobot instance add QDU-Robomaster/CameraSync`.
2. In the generated YAML instance, set `camera_pin` to the GPIO name registered in the BSP with `XR_REGISTER` (the example uses `CAMERA`).
3. Set `imu_topic_name` to the name your IMU module publishes. The default is `bmi088_gyro`; the example uses `gimbal_gyro`.
4. Set `trigger_period_us`. The default is 50000 (20 Hz); the example uses 20000 (50 Hz). It must not be zero.
5. From the onboard computer, send `STOP_TRIGGER` with period 0, wait for its ACK, then send `START_TRIGGER` with a non-zero period and the active level. Both need a non-zero `seq` and `reserved` 0, or they are discarded.
6. Read `camera_sync_result` and use the timestamp of each `FRAME_TRIGGER` event as the trigger time of the matching image.
7. Run the state machine tests on a PC: `cmake -S tests -B build/tests`, `cmake --build build/tests`, `ctest --test-dir build/tests`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/CameraSync/blob/master/README.md) | Chinese and English documentation: wire protocol, timing rules, parameters, configuration example |
| [`CameraSync.hpp`](https://github.com/QDU-Robomaster/CameraSync/blob/master/CameraSync.hpp) | The LibXR module: main header with the `CameraSync` class |
| [`CameraSyncStateMachine.hpp`](https://github.com/QDU-Robomaster/CameraSync/blob/master/CameraSyncStateMachine.hpp) | Trigger and command state machine, standard library only, so it can be tested on a PC |
| [`tests/`](https://github.com/QDU-Robomaster/CameraSync/tree/master/tests) | State machine tests, also usable as a standalone CMake project |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/CameraSync/blob/master/CMakeLists.txt) | Module build file |
| [`.github/`](https://github.com/QDU-Robomaster/CameraSync/tree/master/.github) | GitHub configuration; the README says module CI runs the state machine test |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- Not covered in the README: how to build and flash the full firmware, the link that carries Topics to the onboard computer, and example host code. You must supply these.
- Edges occur only on IMU messages, so the IMU rate sets the timing step and the pulse width is one IMU interval. Check that your camera accepts that width.
- Time past a deadline carries over by at most half an IMU interval. Adjacent edges are never closer than the period minus half an IMU interval, and the mean period can run slightly long.
- Wiring caution: the pin is driven low at startup whatever the active level. An active-low camera input therefore sits at its active level until the first command takes effect.
- Triggering starts by itself after power-up at the default period, active high. `START_TRIGGER` is accepted only when stopped, so the host must send `STOP_TRIGGER` first.
- Commands are 8 bytes and events 12 bytes, in native little-endian order. Keep one unacknowledged command at a time, and on timeout resend it with identical fields. Repeats do not disturb the trigger phase.
- `FRAME_TRIGGER` proves only that the pulse was sent. Dropped camera frames must be detected from gaps between the camera's own frame timestamps.
- Apache-2.0 license. The README gives no measured sync accuracy and names no tested camera or board.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
