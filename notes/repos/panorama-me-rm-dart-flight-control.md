# rm_dart: vision-guided dart flight controller, STM32F103 + OpenMV (team not stated)

<!-- source: https://github.com/Panorama-me/rm-dart-flight-control -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Guided dart prototype: STM32F103 Keil firmware for attitude and four-servo tail control, plus an OpenMV script that tracks a green target and logs flights. -->

Firmware and camera script for a guided dart. An STM32F103 handles attitude, launch detection and four X-tail servos; an OpenMV tracks a green target and records video. A prototype with 39 flights by 15 Nov 2026; the README warns its vision yaw loop is near instability. Team not named.

[Repository](https://github.com/Panorama-me/rm-dart-flight-control) · C · license: not stated · last change 2026-12-13

## What you need

- STM32F103C8 board (20 KB RAM)
- BMI088 IMU
- OpenMV camera with UART3 (model not stated)
- 4 tail servos in X layout, driven at 200 Hz PWM, 1550 us center
- FAT-formatted SD card in the OpenMV for video and CSV logs
- 3.3 V TTL serial link at 115200 8-N-1 (not RS232)
- Keil uVision (firmware uses FreeRTOS 10.0.1, CMSIS-RTOS v2, STM32F1 HAL)
- SWD programmer
- Python on a PC for the host tests

## Build and run

1. Wire OpenMV UART3 TX (usually P4) to F103 PA10, UART3 RX (usually P5) to PA9, and join the grounds. Both data lines are required, or the handshake never completes.
2. Open `rm_dart/MDK-ARM/MA_DartGuide.uvprojx` in Keil, select target `MA_DartGuide`, and press F7 to build.
3. Flash `rm_dart/MDK-ARM/MA_DartGuide/MA_DartGuide.hex` with Keil or any SWD tool.
4. Remove propulsion or restrain the airframe for first tests. Keep it still at power-up while the gyro calibrates. The LED should go blue (ready), green (IMU ready), cyan (servos ready).
5. Copy `main.py` to the OpenMV drive, or run it from OpenMV IDE, with the SD card inserted.
6. Power the F103 first, then start `main.py`. The terminal should show `handshake ok, mode = 3` and then `entered main loop, mode = 3`.
7. Check servo center, direction, travel limits and IMU axes on the bench. Tune from small gains and confirm the fins oppose hand rotation on each axis.
8. Run the PC tests with `python -m unittest discover -s tests -v`. They cover the OpenMV scripts, not the STM32 control code.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Panorama-me/rm-dart-flight-control/blob/main/README.md) | Overview, wiring, serial frame layouts, main parameters, test status (Chinese) |
| [`docs/`](https://github.com/Panorama-me/rm-dart-flight-control/tree/main/docs) | Technical manual (Chinese): pins, startup, control algorithms, full parameter table, troubleshooting, risks |
| [`main.py`](https://github.com/Panorama-me/rm-dart-flight-control/blob/main/main.py) | OpenMV program: green target tracking, serial link, video and telemetry recording |
| [`imageio_playback.py`](https://github.com/Panorama-me/rm-dart-flight-control/blob/main/imageio_playback.py) | OpenMV script to replay recordings and export MJPEG |
| [`focal_calib_main.py`](https://github.com/Panorama-me/rm-dart-flight-control/blob/main/focal_calib_main.py) | Not described in the README; the name suggests focal length calibration |
| `rm_dart/MA_DartGuide.ioc` | STM32CubeMX pin and peripheral configuration |
| `rm_dart/MDK-ARM/MA_DartGuide.uvprojx` | Keil project |
| `rm_dart/MDK-ARM/Control_Task.c` | Flight control core: launch detection, ascent hold, descent guidance (GBK encoded) |
| `rm_dart/MDK-ARM/USER/TASK/Inc/ctl_task.h` | Tuning parameters and protocol definitions (GBK encoded) |
| `rm_dart/MDK-ARM/USER/TASK/ins_task.c` | IMU sampling and attitude estimation |
| `rm_dart/MDK-ARM/USER/Components/` | PID, EKF and BMI088 driver |
| [`tests/`](https://github.com/Panorama-me/rm-dart-flight-control/tree/main/tests) | PC tests for protocol, recording logic and playback paths |

## Good to know

- The README says the vision yaw loop is still at the edge of instability, with an equivalent KP of 20 and 330 ms loop delay. Treat the gains as a starting point only.
- Flight phases: launch triggers above 22 m/s2 for 5 cycles; ascent holds yaw and roll and aims for +35 deg pitch; descent starts below 5 deg pitch and uses proportional navigation. The control loop is nominally 500 Hz.
- In 8 flights on 11 Nov 2026, ascent yaw error was 0.42 to 1.01 deg RMS and pitch compensation worked in 6 of 8. Four flights tumbled in descent near -50 deg pitch, leaving about 1.2 s for guidance.
- Those 8 flights did not test closed-loop vision guidance: no target was on the field and leaves caused false detections. The README gives no hit rate or accuracy for any flight.
- There is no magnetometer, GPS, rangefinder, ground station or loss-of-control protection, so yaw drifts over time. Landing is detected only from high rotation rate, which then stops the servo PWM.
- The README contradicts itself: host tests are 14 or 21 + 5, and landing detection is both present and absent. It lists BOTH (mode 3) as default but DEBUG as the current build, so check `DART_MODE` before flight. It says to trust the source code over documents.
- For another dart, recheck servo center (1550 us) and direction, IMU axes, launch threshold, pitch profile, all gains and the camera focal length (600 px at 320x240).
- `Control_Task.c` and `ctl_task.h` are GBK encoded. Set the editor to GBK, or the Chinese comments may be corrupted on save.
- No license is stated, so ask the author about reuse terms. The README text seen here gives no mechanical design, schematic or parts list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
