# Zhulong 2026 hero firmware (STM32F407, based on Hunan University basic_framework)

<!-- source: https://github.com/no-saying/2026_ZZU_Hero -->
<!-- section: embedded/robot-code -->
<!-- about: Zhengzhou University's 2026 hero firmware for the RoboMaster C board, based on Hunan University's basic_framework with VT13 remote support and USB, USART and build fixes. -->

Embedded control code for the 2026 hero robot of team Zhulong, Zhengzhou University. It covers gimbal, chassis, shooter and supercapacitor on one RoboMaster C board. It is a modified copy of Hunan University's basic_framework; the README gives no test or match results.

[Repository](https://github.com/no-saying/2026_ZZU_Hero) · C · WGSPARK (Zhengzhou University) · 2026 · license: MIT · last change 2026-05-24

## What you need

- Main controller: RoboMaster C board (STM32F407IGHx) with onboard BMI088 IMU
- Chassis: 4 M3508 motors
- Gimbal: 2 GM6020 motors (yaw and pitch)
- Shooter: 2 M3508 friction wheel motors and 1 M2006 feeder wheel motor
- VT13 remote control over the video link
- Team-built supercapacitor (no design linked in the README)
- arm-none-eabi-gcc 13.x or newer
- CMake 3.16 or newer, with MinGW Makefiles or Ninja
- J-Link or ST-Link debugger; VSCode with Cortex-Debug and clangd, or Segger Ozone

## Build and run

1. Edit `application/robot_def.h`: choose the board type (`ONE_BOARD`, `CHASSIS_BOARD` or `GIMBAL_BOARD`) and set wheel track, wheelbase and feeder wheel capacity.
2. For a clean build, delete the old output with `rm -rf build`, then configure with `cmake -B build -G "MinGW Makefiles"`.
3. Compile with `cmake --build build`. Use the same command for incremental builds.
4. Collect the output in `build/`: `RM_hero_ctype-241124_-main.elf`, `.hex` and `.bin`.
5. Flash the board. The build has a J-Flash step after compiling that is skipped if unavailable; `openocd_dap.cfg` and `openocd_jlink.cfg` are also in the root.
6. Debug with VSCode and Cortex-Debug for breakpoints, Segger Ozone for live plots and PID tuning, or Segger SystemViewer for task timing.
7. To test one driver or module, comment out `RobotInit()` in `main.c`, include `bsp_init.h`, call `BSPInit()`, initialize the part and test it in the `while(1)` loop.

## Where things are

| Path | What is there |
|---|---|
| `application/robot_def.h` | Board type and mechanical parameters; edit this first |
| [`application/`](https://github.com/no-saying/2026_ZZU_Hero/tree/main/application) | Robot apps: robot_cmd (commands), gimbal, chassis and shoot, plus a guide to writing apps |
| [`modules/`](https://github.com/no-saying/2026_ZZU_Hero/tree/main/modules) | Drivers for motors, IMU, remote, referee system and supercapacitor, plus PID, filters and CRC |
| `modules/remote/crtc_remote.h` | VT13 remote support added by this team |
| [`bsp/`](https://github.com/no-saying/2026_ZZU_Hero/tree/main/bsp) | Wrappers over STM32 HAL: usart, spi, i2c, can, usb, gpio, pwm, adc, dwt, flash, log |
| [`Src/`](https://github.com/no-saying/2026_ZZU_Hero/tree/main/Src) | STM32 source folder, with the matching headers in Inc/ |
| [`basic_framework.ioc`](https://github.com/no-saying/2026_ZZU_Hero/blob/main/basic_framework.ioc) | STM32CubeMX project for pins and peripherals |
| [`CMakeLists.txt`](https://github.com/no-saying/2026_ZZU_Hero/blob/main/CMakeLists.txt) | Main build script, including the sorted source list fix |
| [`STM32F407IGHx_FLASH.ld`](https://github.com/no-saying/2026_ZZU_Hero/blob/main/STM32F407IGHx_FLASH.ld) | Linker script for the C board chip |
| [`.Doc/`](https://github.com/no-saying/2026_ZZU_Hero/tree/main/.Doc) | Guides on architecture, VSCode and Ozone setup, PID tuning and bug finding |

## Good to know

- Three layers: bsp (hardware access), module (devices and algorithms) and app (robot behavior). Apps exchange data only by publish and subscribe messages, so chassis, gimbal and shooter code stay separate.
- Task rates: IMU attitude and motor control at 1000 Hz, main robot control at 200 Hz, module online checks at 100 Hz, referee system UI at 10 Hz.
- The VT13 driver reads sticks, switches, mouse, keyboard, wheel and trigger over USART, with a CRC16 check on each frame. Chassis mode switching follows the VT13 button layout, so another remote needs remapping.
- USB fix: `MX_USB_DEVICE_Init()` moved from a FreeRTOS task with a 512-byte stack to `main()`, because stack overflow stopped USB and serial from working.
- Other fixes to the base code: `USARTIsReady()` now uses `&` instead of `|` to detect a busy transmitter, CMake sources are sorted for a stable link order, and linker discard rules that broke `malloc()` were removed.
- The README also lists reworked gimbal and auto-aim trigger logic, shooter control and supercapacitor strategy, but gives no details or measurements.
- For another robot, change `application/robot_def.h` and check motor setup, PID values and supercapacitor code. The chassis app is listed for mecanum or omni wheels; the README does not say which this hero uses.
- The README gives no wiring diagram, CAN ID list, supercapacitor design or explicit flashing command. Its linked guides have Chinese file names and are probably in Chinese.
- MIT License. The repository was created and last changed on 2026-05-24, so it shows no later maintenance. Compare it with the original HNUYueLuRM/basic_framework before choosing a base.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
