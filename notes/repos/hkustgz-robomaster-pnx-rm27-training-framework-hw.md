# PnX RM2027 firmware training project for the DJI Type C board (HKUST Guangzhou)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw -->
<!-- section: learning/embedded-courses -->
<!-- about: RM2027 recruit homework from PnX (HKUST Guangzhou): an STM32F407 Type C board skeleton with TODOs for drivers, PID, IMU, M2006 control and ThreadX threads. -->

Final homework for embedded control recruits of team PnX, HKUST (Guangzhou). It is an STM32F407 code skeleton with TODOs, covering peripheral wrappers, PID, the BMI088 IMU, single M2006 motor control and ThreadX threads. It is not working firmware as supplied.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw) · C · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: not stated · last change 2026-09-30

## What you need

- DJI RoboMaster Type C board (STM32F407)
- One M2006 motor on CAN for the control task
- BMI088 IMU, read over SPI
- IST8310 magnetometer (optional task)
- STM32CubeMX to configure `board/board.ioc` and generate board code
- CMake build with C and C++ enabled
- ThreadX RTOS

## Build and run

1. Fork or clone the repository and copy it into your own repository.
2. Open `board/board.ioc` in STM32CubeMX. Configure the clock tree, GPIO (three LED colors), servo PWM, both UARTs, all CAN ports, SPI, I2C, threads, and stack and heap sizes.
3. Regenerate the board code, including `board/CMakeLists.txt`. The README suggests enabling the CubeMX option that generates paired `.c/.h` files.
4. In `board/CMakeLists.txt`, enable C++ and add the sources and include paths of `bsp/`, `libs/` and `modules/`.
5. Fill in the TODOs in the order `bsp`, `libs`, `modules`, `threads`. Put each feature behind a switch or its own thread and test only a few at a time.
6. Write three threads: `alive` (semaphores check startup, IMU and motor threads; LEDs show the result), `imu` (BMI088 data) and `control` (single-motor dual-loop PID).
7. Build from `board/`, flash the board, then go through the README completion checklist.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/blob/main/README.md) | Full assignment: tasks, configuration list, submission rules, completion checklist |
| `board/board.ioc` | STM32CubeMX configuration, the starting point; `board/` is also the CMake project entry |
| [`bsp/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/tree/main/bsp) | CAN, UART and PWM wrappers to complete; SPI and I2C must be added |
| [`libs/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/tree/main/libs) | PID to complete, plus numeric helpers and CRC |
| [`modules/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/tree/main/modules) | BMI088, DJI motor and M2006 modules to complete; the trainee also writes an LED module |
| [`threads/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/tree/main/threads) | Place for the ThreadX threads the trainee designs |
| `docs/chassis.md` | Required write-up: mecanum, omni and swerve kinematics; optional motor power model |
| `docs/ahrs.md` | Optional write-up: rotations, quaternions and attitude estimation |
| docs/spi.md, docs/iic.md | Trainee notes on learning and configuring SPI and I2C |
| `docs/logs.md` | Debugging log kept by the trainee |
| [`AGENTS.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/rm27_training_framework_hw/blob/main/AGENTS.md) | Rules file for an AI coding agent, to be written and refined by the trainee |

## Good to know

- The README warns that interfaces marked TODO are practice skeletons and must not be treated as able to drive hardware.
- Its main use to another team is as a template for a recruit assignment, not as a base for robot firmware.
- Checklist: correct BMI088 chip ID, known units, IMU communication errors detected, zero motor output in released mode, speed loop and dual loop tested separately, correct CAN IDs and byte order.
- HAL calls are meant to stay in `bsp/`. The LED module may call HAL GPIO directly, and the IMU module may call HAL SPI and GPIO directly.
- PID parameters and GPIO/SPI connections must be filled in to match the board configuration you generate.
- Chassis work is a written derivation only: wheel speeds for mecanum and omni wheels, steering angles and wheel speeds for swerve. The coding task stops at one motor.
- The README names no toolchain version, debug probe, flashing command or exact build command.
- The README links three references: Tianbot's Type C board tutorial (github.com/tianbot/RM-Board-C-Tutorial), a USTC embedded control video series and a quaternion derivation PDF.
- No license is stated, so ask the team before reusing the code. The README is in Chinese. The repository was created 2026-09-28 and last changed 2026-09-30.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
