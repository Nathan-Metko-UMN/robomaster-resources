# DM_02_Hero: hero robot firmware for the DM02 board (STM32H723), CLion/CMake build

<!-- source: https://github.com/Shen-Jiewen/Hero-Clion -->
<!-- section: embedded/robot-code -->
<!-- about: Hero robot C firmware for the DM02 board (STM32H723), adapted from the official infantry code and moved from Keil to CLion, CMake and OpenOCD. -->

C firmware for a RoboMaster hero, adapted from the official infantry robot code to the DM02 development board and moved from Keil to CLion. It covers chassis, gimbal, shooter, referee system link and operator UI. Three developers are listed; no team is named and the README does not say how complete it is.

[Repository](https://github.com/Shen-Jiewen/Hero-Clion) · C · license: MIT (stated in README) · last change 2025-03-11

## What you need

- DM02 development board (STM32H723VG, Cortex-M7)
- Motors with drivers in the code: DJI 3508, DJI 6020, DM4310
- Sensors with drivers in the code: BMI088 IMU, IST8310 magnetometer
- Supercapacitor module (model not stated)
- Debug probe: DAPLink, ST-Link or J-Link
- CLion and STM32CubeMX (versions not stated)
- GNU Arm Embedded Toolchain and OpenOCD (versions not stated)
- STM32H7 HAL library and FreeRTOS (`Drivers/` and `Middlewares/` folders)

## Build and run

1. Install CLion, STM32CubeMX, OpenOCD and the GNU Arm Embedded Toolchain.
2. Open the repository folder in CLion as a CMake project (`CMakeLists.txt` is at the top level).
3. Set the CLion toolchain to the GNU Arm Embedded Toolchain.
4. Set up an OpenOCD run configuration and select the file in `User_Config/` for your probe: `daplink.cfg`, `stlink.cfg` or `jlink.cfg`.
5. Click Build to compile, then Run to flash the board and start the program.
6. To debug, connect a J-Link and use Ozone. Serial output is available through the board's virtual COM port.

## Where things are

| Path | What is there |
|---|---|
| `User/application/module/` | Main robot logic: chassis, gimbal, shooter, IMU, sensor detection, referee system, UI and system tick modules |
| `User/application/module/chassis_power_control.c` | Chassis power management |
| `User/application/module/shoot.c` | Shooter control |
| `User/application/task/` | Task files for chassis, gimbal, shooter, IMU, sensor detection, referee system, remote control, USB, UI, buzzer, LED and system monitoring |
| `User/bsp/` | DM02 board drivers: ADC, CAN, CRC32, GPIO, PWM, timers, UART |
| `User/components/algorithm/` | Quaternion EKF, Kalman filter, Mahony attitude filter and math helpers |
| `User/components/controller/` | PID controller |
| `User/components/device/` | Drivers for BMI088, IST8310, DJI 3508, DJI 6020, DM4310, supercapacitor and WS2812 LEDs |
| `User/components/support/` | FIFO, CRC8/CRC16, VOFA+ protocol code and shared type definitions |
| [`User_Config/`](https://github.com/Shen-Jiewen/Hero-Clion/tree/master/User_Config) | OpenOCD configuration files for DAPLink, ST-Link and J-Link |
| [`DM_02_Hero.ioc`](https://github.com/Shen-Jiewen/Hero-Clion/blob/master/DM_02_Hero.ioc) | STM32CubeMX project with the chip configuration |
| [`CMakeLists.txt`](https://github.com/Shen-Jiewen/Hero-Clion/blob/master/CMakeLists.txt) | Build definition; `CMakeLists_template.txt` sits beside it |

## Good to know

- The code is based on the official RoboMaster infantry firmware. Chassis and gimbal each have a control module and a separate behavior state machine (`chassis_behaviour.c`, `gimbal_behaviour.c`).
- The README gives no wiring diagram, CAN IDs, motor assignment, wheel type, shooter layout or PID tuning guide. Check the source for IDs, motor assignment and gains before running it on a robot.
- No test results, match use or known problems are reported.
- Tool and library versions are not stated, so a build with current tools may need adjustment.
- Both a Mahony filter and a quaternion EKF are included for attitude estimation. The README does not say which one is active.
- The README says MIT License, but the top level has no license file and GitHub shows none. Ask the authors to confirm before reusing the code.
- The last recorded change is 2025-03-11. Check the referee system protocol in `protocol.h` against the current season's version before use.
- The README lists the startup file as `startup_stm32h723vgtx.s` under `Core/`, but the top level has `startup_stm32h723xx.s`. Other README paths may also be out of date.
- Paths in this note below the top level come from the README. Only the top-level file list was checked, and the source code was not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
