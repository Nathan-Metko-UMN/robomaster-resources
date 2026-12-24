# LowComputer-Sentry: STM32F407 firmware for a 2023 season sentry

<!-- source: https://github.com/yuanluochen/LowComputer-Sentry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware for a 2023 sentry in Keil MDK and FreeRTOS, covering chassis, gimbal, shooter with jam detection, vision link and referee system parsing. -->

Embedded controller firmware for a RoboMaster 2023 sentry. FreeRTOS tasks in a Keil MDK project cover chassis, gimbal, shooter, vision link, referee system parsing and IMU attitude estimation. The GitHub description carries the name "Qi Qi" (romanized), possibly the team; the README names no team and gives no test results.

[Repository](https://github.com/yuanluochen/LowComputer-Sentry) · C · 2023 · license: MIT · last change 2026-09-22

## What you need

- STM32F407IGH6 main controller (STM32F4 development board or custom robot board)
- BMI088 IMU
- Chassis, gimbal, feeder wheel and friction wheel motors (models not stated)
- Motor encoders, remote control receiver and referee system serial connection
- Windows with Keil uVision 5 (MDK)
- STM32CubeMX to open or regenerate `standard_robot.ioc`
- ST-Link or J-Link debugger
- FreeRTOS and ST HAL drivers (repository has `Middlewares/` and `Drivers/` folders)
- Optional: VS Code for reading and editing

## Build and run

1. Open `MDK-ARM/standard_robot.uvprojx` in Keil uVision 5.
2. Build the project. If files are reported missing, check that the project paths to `Middlewares/` and `Drivers/` are intact.
3. Flash the STM32F407 through ST-Link or J-Link.
4. Check CAN bus communication and confirm that remote control input is read correctly.
5. Confirm the encoder directions of the gimbal and chassis motors.
6. Tune the PID parameters until control is stable.
7. Test the shooter, vision link and referee system working together.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/yuanluochen/LowComputer-Sentry/blob/Lowcomputer/readme.md) | Chinese overview: features, folder layout, build steps and debugging checklist |
| [`MDK-ARM/`](https://github.com/yuanluochen/LowComputer-Sentry/tree/Lowcomputer/MDK-ARM) | Keil project; open `standard_robot.uvprojx` here |
| [`standard_robot.ioc`](https://github.com/yuanluochen/LowComputer-Sentry/blob/Lowcomputer/standard_robot.ioc) | STM32CubeMX project configuration |
| `application/chassis_task.*` | Chassis motor control, attitude following, automatic movement |
| `application/gimbal_task.*` | Yaw and pitch control, encoder calibration, IMU feedback |
| `application/shoot_task.*` | Friction wheels, feeder wheel, closed-loop motor control and jam handling |
| `application/vision_task.*` | Handles received vision target data and outputs control commands |
| `application/referee_usart_task.*` | Referee system serial communication |
| `application/CAN_receive.*` | CAN code, by its file name; the README does not describe it separately |
| `application/detect_task.*` | Status detection and fault monitoring |
| [`components/`](https://github.com/yuanluochen/LowComputer-Sentry/tree/Lowcomputer/components) | PID, attitude estimation, Kalman filter, CRC and protocol code, in algorithm, controller, devices and support folders |
| `bsp/boards/` | Board drivers for CAN, USART, SPI, I2C, PWM, ADC, GPIO and similar peripherals |

## Good to know

- This note is based on the README and the top-level file list only. The source code was not reviewed or compiled.
- The README does not give motor models, wheel type, CAN IDs, wiring, PID values or the vision packet format. Look for these in the source before reusing it.
- Motor and mechanical parameters differ between robots. The README says to tune vision, shooter and chassis values to the actual assembly, and to test any change on a physical test platform first.
- The README lists jam detection and barrel heat management for the shooter, but does not explain the method or thresholds for either.
- The code is split by layer: robot tasks in `application/`, board drivers in `bsp/`, and reusable algorithms and device code in `components/`.
- The README mentions autonomous navigation as a learning topic and automatic chassis movement as a feature, but describes no navigation algorithm or onboard computer software.
- It was written for the 2023 season. Check the referee system parsing against the current protocol before using it.
- MIT License: reuse and modification are allowed if the copyright and license notice are kept.
- The repository was created on 2023-07-10, last changed on 2026-09-22 and has 3 stars. The README does not say what changed after the 2023 season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
