# 8006dog: STM32F4 quadruped robot firmware for Damiao 8006 motors (ROBOCON, team not stated)

<!-- source: https://github.com/zi-yuan-1/8006dog -->
<!-- section: embedded/drivers -->
<!-- about: STM32F4 HAL firmware for ROBOCON quadruped robots with Damiao 8006 motors, built on a driver library for the RoboMaster Type A board. -->

Embedded control code for four-legged robots, which the README says was used in ROBOCON quadruped challenge, obstacle and cross-country events. It extends a general STM32F4 HAL driver library written for the RoboMaster Type A board. It is not code for a RoboMaster competition robot. The README gives no test results.

[Repository](https://github.com/zi-yuan-1/8006dog) · C · license: not stated · last change 2026-10-20

## What you need

- RoboMaster Development Board Type A (STM32F427, per the library's clone URL)
- Damiao 8006 motors
- Keil (ARM Cortex-M IDE), version not stated
- STM32CubeMX, for generating initialization code
- STM32F4 HAL library
- Git; VS Code is listed as a text editor

## Build and run

1. Clone this repository from `https://github.com/zi-yuan-1/8006dog`. The README's own clone command points to a different Gitee repository, `mybsp_for_stm32f427`, which appears to be the base library.
2. For a new project on the shared library, create a `/Project` folder in the repository root and keep your project folders there, as the README suggests.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zi-yuan-1/8006dog/blob/master/README.md) | Project purpose, library layout and software list, in Chinese |
| [`BSP/`](https://github.com/zi-yuan-1/8006dog/tree/master/BSP) | Board support: LEDs, PWM, CAN motors, switched 24 V outputs, IMU, UART, 2.4 GHz remote, USB; also external parts such as IMUs, range sensors, servos and OLED |
| [`Algorithm/`](https://github.com/zi-yuan-1/8006dog/tree/master/Algorithm) | Hardware-independent code such as PID, filters and attitude calculation |
| [`Middlewares/`](https://github.com/zi-yuan-1/8006dog/tree/master/Middlewares) | Middleware and its uses; the README discusses RTOS through the CMSIS interface, LWIP and FATFS |
| [`Manuals/`](https://github.com/zi-yuan-1/8006dog/tree/master/Manuals) | Intended place for reference manuals and self-written tutorials |
| [`noarm/`](https://github.com/zi-yuan-1/8006dog/tree/master/noarm) | Not explained in the README; possibly a robot project |
| [`one/`](https://github.com/zi-yuan-1/8006dog/tree/master/one) | Not explained in the README; possibly a robot project |

## Good to know

- The README has no build, flashing, wiring, motor ID or gait tuning instructions. It names Keil but no project file to open.
- The shared library has drivers for the M2006 motor, HWT906 and WT61C IMUs, PS2 pad, nRF24L01 radio, OLED and servos, plus PID, filter and attitude code.
- The folders `noarm/` and `one/` are not described. The README says the code was adapted to several robot dogs with different mechanics and electronics, so check which robot each folder targets.
- No leg dimensions, gait method, control rates, speeds or competition results are given.
- The base library was started because the team's older code was powerful but hard to read, which slowed training and development. Its stated aim is simple HAL drivers that are easy to understand.
- The README says the library ports easily to other STM32 chips and moves between bare metal and an RTOS with little or no change. It gives no porting steps or test evidence.
- Much of the README describes the plan for the general library, so a feature named there may not exist in the code. Check the folders before relying on one.
- For a RoboMaster team, the likely reusable parts are the Type A board drivers and the Damiao 8006 motor code. The README mentions no referee system, shooter or auto-aim support.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
