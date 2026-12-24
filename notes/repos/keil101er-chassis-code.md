# chassis_code: STM32F407 chassis firmware for a wheel-legged balancing infantry

<!-- source: https://github.com/keil101er/chassis_code -->
<!-- section: embedded/balance-control -->
<!-- about: STM32F407 and FreeRTOS chassis firmware for a wheel-legged balancing infantry, with virtual model control, cascaded PID balance, DM8009 joint motors and supercapacitor-aware power limiting. -->

Embedded control source for the chassis of a RoboMaster wheel-legged balancing infantry, published by GitHub user keil101er (team not stated). It covers balance, leg force control, attitude estimation, power limiting and a jump sequence. The README describes features and layout only, with no test data.

[Repository](https://github.com/keil101er/chassis_code) · C · license: not stated · last change 2026-07-01

## What you need

- STM32F407 main controller (exact board not stated)
- DM8009 leg joint motors, driven with the MIT protocol
- Wheel hub motors (model not stated)
- BMI088 IMU and IST8310 magnetometer
- Laser distance sensor for step detection (model not stated)
- Supercapacitor module and RoboMaster referee system data
- Remote control receiver using DBUS
- FreeRTOS (included under `Middlewares/`)
- Keil MDK, or VS Code with the EIDE extension

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/keil101er/chassis_code/blob/main/README.md) | Feature list and folder layout, in Chinese |
| `application/chassis_task.c` | Main chassis task: state machine and balance PID loops |
| `application/INS_task.c` | Attitude estimation task |
| `application/dm_8009_drv.c` | DM8009 joint motor driver using the MIT protocol |
| `application/detect_task.c` | Monitors devices for loss of connection and handles protection |
| `application/remote_control.c` | Remote control and DBUS parsing |
| `components/algorithm/` | VMC calculation, EKF, Mahony filter and CRC |
| `components/controller/` | PID and power control |
| `components/devices/` | Drivers for BMI088, IST8310 and an OLED display |
| `bsp/boards/` | Board support for CAN, SPI, USART, PWM and ADC |
| [`chassis_task.ioc`](https://github.com/keil101er/chassis_code/blob/main/chassis_task.ioc) | STM32CubeMX project file; check pins and peripherals here |
| [`MDK-ARM/`](https://github.com/keil101er/chassis_code/tree/main/MDK-ARM) | Keil MDK project folder; README also places the VS Code EIDE configuration here |

## Good to know

- The README gives no build, flashing, wiring, CAN ID or tuning instructions. Expect to work these out from `MDK-ARM/`, `chassis_task.ioc` and the source.
- Leg control uses virtual model control: leg kinematics and a Jacobian matrix turn a desired virtual spring-damper force into joint motor torques.
- The README names both five-bar and four-bar linkage models and does not say which one the robot uses. Confirm this in the code before reusing the leg math.
- Balance uses cascaded PID loops for angle, speed and position, based on an inverted pendulum model.
- The README claims stable climbing and autonomous jumping on 200 mm steps, using a laser distance sensor and a charge, take-off, leg retraction and landing sequence. It gives no measured results.
- Attitude is stated to update at 1 kHz from BMI088 and IST8310 data. The README lists EKF and Mahony together without saying which is active.
- Wheel motor power is limited using referee system data and supercapacitor state. The README claims no health loss from exceeding the power limit but shows no data.
- For another robot, expect to change leg geometry, mass-dependent gains, motor settings and pin mapping. The README lists no robot dimensions, mass or gains.
- No license is stated, so reuse terms are unclear; ask the author. The repository was created 2026-03-08 and last changed 2026-07-01.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
