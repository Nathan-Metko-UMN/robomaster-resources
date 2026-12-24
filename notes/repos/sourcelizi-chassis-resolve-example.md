# chassis_resolve_example: gimbal yaw without an IMU, PIONEER (SCNU), 2021

<!-- source: https://github.com/SourceLizi/chassis_resolve_example -->
<!-- section: embedded/state-estimation -->
<!-- about: C module that computes absolute gimbal yaw angle and rate from four M3508 mecanum wheel motors and a GM6020 yaw motor, without an IMU; accuracy is still below target. -->

C example module from team PIONEER, South China Normal University, that computes absolute gimbal yaw angle and rate from four mecanum wheel motors and the yaw motor, with no IMU. It is one source file and one header, not a full firmware project. The author says accuracy is still below target after calibration.

[Repository](https://github.com/SourceLizi/chassis_resolve_example) · C · PIONEER (South China Normal University) · 2021 · license: GPL-2.0; README also bars commercial use without the author's permission · last change 2021-08-30

## What you need

- RoboMaster Development Board Type A
- 4x M3508 motors with C620 ESCs (chassis)
- 1x GM6020 motor (yaw axis)
- 4 mecanum wheels in the O-square arrangement

## Build and run

1. In `chassis_resolve.h`, set `K_XY` (horizontal plus vertical distance from wheel to gimbal center), `K_CAL` (calibration factor) and `INIT_ANG` (initial angle after reset).
2. Fill a `moto_ang_bundle_t` variable with the received M3508 angle data. Order: front right motor first, then counterclockwise seen from above.
3. Call `reset_ang_data` during initialization to set the startup absolute gimbal angle to 0.
4. Fill a `moto_speed_bundle_t` variable with the received M3508 speed data, in the same motor order.
5. Pass both variables to `get_gimbal_angle` for the absolute gimbal angle, and pass the speed variable to `get_gimbal_speed` for the absolute rate.
6. To calibrate, unpower the yaw motor, hold the yaw axis still relative to the ground, start chassis spinning, and log yaw motor speed plus the computed angle and rate on a PC.
7. Get the drift rate from the slope of the computed angle or the mean of the computed rate, then set `K_CAL` = 1 - drift rate / chassis rotation rate. Yaw motor speed stands in for chassis rate; take both rates as positive.

## Where things are

| Path | What is there |
|---|---|
| [`chassis_resolve.c`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/chassis_resolve.c) | C source of the module |
| [`chassis_resolve.h`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/chassis_resolve.h) | Header where `K_XY`, `K_CAL` and `INIT_ANG` are set |
| [`doc.md`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/doc.md) | Explanation of the principle, linked from the README |
| [`doc.pdf`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/doc.pdf) | PDF document, apparently the same write-up |
| [`cal_test.png`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/cal_test.png) | Image in the top level, apparently the calibration data plot |
| [`README.md`](https://github.com/SourceLizi/chassis_resolve_example/blob/main/README.md) | Usage steps, motor mounting assumptions and calibration method (Chinese) |

## Good to know

- Known problem: one calibration pass does not reach the accuracy the author expected. Improving the algorithm or the calibration method is listed as future work.
- `K_XY` does not need to be exact, because the later calibration step corrects for the error.
- The code assumes the side of the GM6020 with the power and CAN connectors is fixed to the chassis, and that 180 degrees (count 4096) points to chassis forward.
- If the yaw motor is mounted the other way round, change the sign of the gimbal motor terms in the code, or the angle and rate will be wrong.
- The author strongly recommends low-pass filtering the raw angle and speed data before the calculation, to improve gimbal control.
- The README gives no build steps, toolchain or CAN receive code. The file list has no project files, so you must add the module to your own firmware.
- The README gives no numeric figures for drift or accuracy.
- The license is GPL-2.0, but the README also bars commercial use without the author's permission. Ask the team if that matters to you.
- The last change was on 2021-08-30, three days after the repository was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
