# RM Sentry: single-board STM32F407 firmware for a sentry robot (team and season not stated)

<!-- source: https://github.com/ZJK-Zhong/RM -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 FreeRTOS firmware for a complete sentry robot, based on Hunan University's basic_framework, with vision control, power control, target-loss patrol and emergency stop. -->

C firmware that runs a whole sentry robot (chassis, gimbal, shooter, remote, vision link, referee system) from one STM32F407. It is developed from basic_framework by Hunan University's team. The author's own team is not named, and no match or test results are given.

[Repository](https://github.com/ZJK-Zhong/RM) · C · license: Unclear: file holds both MIT and GPL-3.0 text · last change 2026-11-20

## What you need

- Main controller with STM32F407IGHx (Cortex-M4F); BMI088 IMU on SPI1
- Chassis: 4 x DJI M3508 motors
- Gimbal: 2 x DJI GM6020 motors (yaw and pitch)
- Shooter: 2 x DJI M3508 on friction wheels, 1 x DJI M2006 on the feeder wheel
- DT7/DR16 remote and receiver, RoboMaster referee system, supercapacitor on CAN2
- Onboard computer for vision on USART1 at 921600 bit/s; a USB CDC vision data channel also exists
- Arm GNU Toolchain and MSYS2/MinGW Make (`mingw32-make` on Windows), both on PATH; CMake optional
- DAP-Link with OpenOCD, or J-Link with J-Flash/J-Link tools
- Software stack: STM32 HAL, FreeRTOS (CMSIS-RTOS v1), CMSIS-DSP, SEGGER RTT; C11

## Build and run

1. Check the tools with `arm-none-eabi-gcc --version` and `mingw32-make --version`.
2. In `application/robot_def.h`, enable exactly one of `ONE_BOARD` (default), `CHASSIS_BOARD` or `GIMBAL_BOARD`, then set wheelbase, track width, wheel radius, gimbal zero position and shooter parameters.
3. Match CAN bus, motor IDs, directions and PID values to your robot in `application/chassis/chassis.c`, `application/gimbal/gimbal.c` and `application/shoot/shoot.c`.
4. Build with `mingw32-make -j24`. Output is `build/basic_framework.elf`, `.hex` and `.bin`. Run without `-j24` if parallel output hides errors.
5. Flash with `mingw32-make download_dap` (DAP-Link) or `mingw32-make download_jlink` (J-Link). VS Code tasks and debug configurations are in `.vscode/`.
6. First power-on: lift the chassis off the ground, remove projectiles, clear people away and start with both remote switches down (zero-force mode).
7. Check each CAN bus, motor ID and direction, then test chassis, yaw, pitch, friction wheels and feeder wheel separately. Confirm gimbal hard stops and zero position.
8. Test the remote emergency stop and the vision-offline handling before using match mode (left switch middle, right switch down).

## Where things are

| Path | What is there |
|---|---|
| `application/robot_def.h` | Board selection, robot dimensions, gimbal zero position, shooter parameters; read first |
| `application/cmd/robot_cmd.c` | Remote switch modes, emergency stop and vision-offline handling |
| `application/chassis/chassis.c` | Chassis motor setup and control |
| `application/gimbal/gimbal.c` | Yaw and pitch motor setup and control |
| `application/shoot/shoot.c` | Friction wheel and feeder wheel setup and control |
| `application/application.md` | Notes on the application layer |
| [`modules/`](https://github.com/ZJK-Zhong/RM/tree/main/modules) | Motor, IMU, remote, vision protocol, referee, message center, daemon and algorithm modules; see module.md |
| [`bsp/`](https://github.com/ZJK-Zhong/RM/tree/main/bsp) | Wrappers for CAN, USART, SPI, I2C, GPIO, PWM, USB, DWT and logging; see bsp.md |
| [`basic_framework.ioc`](https://github.com/ZJK-Zhong/RM/blob/main/basic_framework.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`Makefile`](https://github.com/ZJK-Zhong/RM/blob/main/Makefile) | Default build and flash entry point |
| [`.Doc/`](https://github.com/ZJK-Zhong/RM/tree/main/.Doc) | Architecture, setup and debugging documents, partly inherited from the older framework |

## Good to know

- Three layers: `bsp`, `modules`, `application`. The command, chassis, gimbal and shooter applications exchange commands and feedback through a publish-subscribe message center.
- FreeRTOS task periods: IMU attitude and motor control 1 ms, robot applications 5 ms, daemon 10 ms. The referee UI task is scheduled every 1 ms.
- CAN1 (1 Mbit/s) carries the chassis motors and some shooter motors. CAN2 (1 Mbit/s) carries the gimbal, feeder wheel, remaining shooter motors and supercapacitor. The remote uses USART3 and the referee system USART6.
- Remote modes (left/right switch): down/down zero-force; down/middle friction wheels only; down/up manual firing; middle/down match; up/down manual driving; up/middle spinning; up/up vision gimbal and shooter, chassis zero-force. Other combinations: safe mode.
- Barrel heat data is received from the referee system, but the README says the actual firing limit logic must be reviewed in the code before a match.
- Vision commands older than 120 ms trigger offline handling. After losing a target the gimbal runs a patrol scan. The fallback behavior is defined in `application/cmd/robot_cmd.c`.
- Emergency stop: push the remote's upper-left dial down past a threshold of 300. To recover, release the dial and set the right switch up. The gimbal target is synced to current feedback to avoid a jump.
- Some modules and documents are inherited and may be unused or outdated. The README says to trust the source, `Makefile` and `basic_framework.ioc`. CMake files are kept, but Make is the default workflow.
- The README does not name the wheel type (check `application/chassis/chassis.c`) or describe the onboard vision software. GitHub does not recognize the license (NOASSERTION), so read `LICENSE` before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
