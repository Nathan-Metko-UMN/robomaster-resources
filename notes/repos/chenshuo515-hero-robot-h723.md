# Hero_Robot_H723: hero robot firmware for STM32H723 by Chenshuo (Gleam)

<!-- source: https://github.com/Chenshuo515/Hero_Robot_H723- -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 FreeRTOS firmware in C for a mecanum hero robot, with gimbal, shooter, supercapacitor and referee system tasks, based on Hunan University's framework. -->

Embedded control firmware for a RoboMaster hero with a mecanum chassis, written in C on FreeRTOS. It covers chassis, gimbal, shooter, supercapacitor, referee system and onboard computer link. The author, Chenshuo (Gleam), reworked it from Hunan University's H723 framework. No test results are given.

[Repository](https://github.com/Chenshuo515/Hero_Robot_H723-) · C · license: not stated · last change 2026-06-28

## What you need

- Main controller with STM32H723VGT6 (Cortex-M7, 480 MHz)
- BMI088 IMU, read over SPI
- DJI motors and DM motors on FDCAN (models not stated)
- DBUS or SBUS remote control receiver
- Supercapacitor module and referee system, both on UART
- FreeRTOS V10.3.1, STM32 HAL, ARM CMSIS DSP
- CMake 3.16 or newer and `arm-none-eabi-gcc`
- STM32CubeMX for peripheral setup; CLion or VSCode suggested
- ST-Link, J-Link or another OpenOCD-compatible probe

## Build and run

1. Install CMake 3.16 or newer and the GCC ARM toolchain (`arm-none-eabi-gcc`).
2. Set the feature macros in `USER/Task/Robot_Config/rm_config.h`, for example `BSP_USING_DJI_MOTOR`, `BSP_USING_RC_DBUS`, `BSP_USING_SUPERCAP`, `BSP_CHASSIS_MECANUM_MODE`.
3. Go to the build folder: `cd cmake-build-debug`
4. Configure: `cmake ..`
5. Build: `make -j$(nproc)`
6. Flash `cmake-build-debug/CtrBoard-H7_ALL.elf` with ST-Link, J-Link or OpenOCD. The README gives no exact flash command.

## Where things are

| Path | What is there |
|---|---|
| `USER/Task/Robot_Config/rm_config.h` | Macro switches for motors, remote control, supercapacitor and chassis type |
| `USER/Task/Cmd/` | Merges remote control and onboard computer commands, then sends them to the other tasks |
| `USER/Task/Chassis/` | Mecanum chassis control task |
| `USER/Task/Gimbal/` | Yaw and pitch gimbal control task |
| `USER/Task/Shoot/` | Shooter task: friction wheels and feeder wheel |
| `USER/Task/Ins/` | Attitude estimation task using the IMU |
| `USER/Task/Transmission/` | Data exchange with the onboard computer |
| `USER/Task/Supercap/` | Supercapacitor charge management and power buffering |
| `USER/Module/` | Drivers: DJI and DM motors, BMI088, FDCAN, remote control, referee system, operator UI, Vofa+ debugging, messaging |
| `USER/Algorithm/` | PID, Kalman filter, Mahony, quaternion EKF, filters, ramp, CRC, FIFO, matrix math |
| [`CtrBoard-H7_ALL.ioc`](https://github.com/Chenshuo515/Hero_Robot_H723-/blob/main/CtrBoard-H7_ALL.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`CMakeLists.txt`](https://github.com/Chenshuo515/Hero_Robot_H723-/blob/main/CMakeLists.txt) | Build script; the change log says CMake was made independent of CubeMX |

## Good to know

- No license is granted: the README lists it as TBD and GitHub shows none. Ask the author before reusing code.
- Tasks exchange data by publish and subscribe messages: the INS task publishes attitude, the motor task publishes motor state, and the control tasks subscribe.
- The onboard computer, referee system and supercapacitor connect over UART. USB CDC is a virtual serial port for debugging.
- Mecanum is the only chassis mode the README lists. A swerve or omni wheel chassis would probably need new kinematics code.
- Power limit support is a compile-time option, `BSP_USING_POWER_LIMIT`. The README does not explain the algorithm.
- The README gives no wiring diagram, motor models, CAN IDs, PID values, muzzle speed or test data. Look for these in the source and the `.ioc` file.
- The board is not named beyond its chip. Check the pinout in `CtrBoard-H7_ALL.ioc` against your own board before flashing.
- The `cmake-build-debug/` folder is committed. If CMake reports cached paths from another computer, configure in a new empty build folder.
- The change log lists a 2025 rework into hero code and supercapacitor support added in 2026. The last repository change was 2026-06-28. The team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
