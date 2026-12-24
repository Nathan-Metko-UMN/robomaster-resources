# mcu_ahrs: C99 rebuild of the RoboMaster C board AHRS.lib attitude library (NUAA)

<!-- source: https://github.com/nuaa-rm/mcu_ahrs -->
<!-- section: embedded/state-estimation -->
<!-- about: Plain C99 rebuild of the closed RoboMaster C board AHRS.lib: quaternion attitude from gyro and accelerometer, with the magnetometer used only for initial yaw. -->

Attitude library in plain C, rebuilt from the ARM disassembly and debug information of the closed AHRS.lib for the RoboMaster C board. It turns gyro, accelerometer and magnetometer data into a quaternion and yaw, pitch and roll. From the nuaa-rm GitHub account; not tied to one robot type.

[Repository](https://github.com/nuaa-rm/mcu_ahrs) · C · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · license: not stated · last change 2026-07-29

## What you need

- C99 compiler; the README example uses `gcc` on Linux
- Standard C math library (`-lm`); no CMSIS or ARM static library
- 3-axis gyro data in rad/s
- 3-axis accelerometer data in m/s^2
- 3-axis magnetometer data in any consistent unit, used only at initialization
- Measured time step between updates, in seconds

## Build and run

1. Add `AHRS.c`, `AHRS_middleware.c` and their headers to your project. You supply `main.c`; the repository has none.
2. Build on Linux: `gcc -std=c99 -Wall -Wextra -I. main.c AHRS.c AHRS_middleware.c -lm -o ahrs_demo`
3. Map all three sensors to the same body frame in [x, y, z] order. Convert gyro data from deg/s with `ANGLE_TO_RAD` if needed.
4. Set your site's latitude and height in `AHRS_get_latitude()` and `AHRS_get_height()`. The defaults are 22 degrees north and 0 m.
5. With calibrated sensors and the device still, call `AHRS_init(quat, accel, mag)` once.
6. Each cycle, call `AHRS_update(quat, dt, gyro, accel, mag)` with the measured `dt`. The README example uses 0.001 s (1 kHz).
7. If the update returns nonzero, call `get_angle(quat, &yaw, &pitch, &roll)`. Multiply by `RAD_TO_ANGLE` to get degrees.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/nuaa-rm/mcu_ahrs/blob/main/README.md) | Chinese documentation: build command, units, example code, algorithm and limits |
| [`AHRS.h`](https://github.com/nuaa-rm/mcu_ahrs/blob/main/AHRS.h) | Public interface |
| [`AHRS.c`](https://github.com/nuaa-rm/mcu_ahrs/blob/main/AHRS.c) | Attitude algorithm |
| [`AHRS_middleware.c`](https://github.com/nuaa-rm/mcu_ahrs/blob/main/AHRS_middleware.c) | Standard C math functions and platform settings |
| [`AHRS_middleware.h`](https://github.com/nuaa-rm/mcu_ahrs/blob/main/AHRS_middleware.h) | Header for the math and platform layer |

## Good to know

- Yaw drifts over long runs: `AHRS_update()` ignores the magnetometer, which only sets the initial yaw. Stable heading needs an added magnetometer correction with interference checks, or an outside reference such as vision.
- Filter: the cross product of measured and predicted gravity directions, times Kp, is added to the gyro rate. The quaternion [w, x, y, z] is then integrated and normalized.
- Kp is 0.2 when steady. It drops when acceleration magnitude is more than 0.1 m/s^2 off local gravity or summed absolute gyro rates exceed 0.12 rad/s. With large errors, accelerometer correction is off for that cycle.
- Local gravity is computed from latitude and height, and the filter compares accelerometer magnitude against it, so set both for your site.
- `AHRS_update()` returns 0 for null pointers or a time step that is not positive.
- If angles move the wrong way, check sensor axis mapping, swaps and signs before changing filter settings.
- The README gives no accuracy figures, CPU timing or comparison against the original AHRS.lib output. Test it against the original before relying on it.
- No microcontroller project, sensor driver or flashing steps are included. The README only shows a Linux build, so C board integration is up to you.
- No license is stated, and the code is derived from disassembly of a closed library. Ask the authors about reuse terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
