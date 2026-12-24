# Yumud: C++20 embedded framework for low-cost CH32 microcontrollers

<!-- source: https://github.com/Left-Hand/Yumud -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 embedded library for low-cost CH32V2/V3 chips with fixed-point math, device drivers, stepper FOC and DJI motor drivers; the API is unstable and STM32 is not supported. -->

General-purpose C++20 library covering peripherals, device drivers, fixed-point math, image processing and motor control on very cheap microcontrollers. One developer began it in late 2023 as a student. It is not RoboMaster-specific, but it lists drivers for DJI M2006, M3508, M6020 and DR16. The author calls it early and unstable.

[Repository](https://github.com/Left-Hand/Yumud) · C++ · license: Apache-2.0 · last change 2026-11-24

## What you need

- Microcontroller: WCH CH32V2 or CH32V3 series, the only fully supported chips
- Chips used in the author's examples: CH32V203 and CH32V307
- Compiler with C++20 support
- Compiler settings recommended by the author: at least O2, link-time optimization on, exceptions and RTTI off

## Build and run

1. Read `doc/setup_environment.md` for the development environment. The README gives no build or flash commands itself.

## Where things are

| Path | What is there |
|---|---|
| [`doc/`](https://github.com/Left-Hand/Yumud/tree/master/doc) | Documentation, including `setup_environment.md` for the development environment |
| [`hal/`](https://github.com/Left-Hand/Yumud/tree/master/hal) | Hardware abstraction layer: GPIO, UART, SPI, I2C, CAN, ADC, timers, flash, USB virtual serial port |
| [`drivers/`](https://github.com/Left-Hand/Yumud/tree/master/drivers) | Device drivers: IMUs, magnetic encoders, gate drivers, displays, power chips, radios, range sensors |
| [`robots/`](https://github.com/Left-Hand/Yumud/tree/master/robots) | Robotics code: stepper FOC, DJI motor and DR16 drivers, CANopen, mecanum chassis, wheel-legged kinematics, Mahony attitude filter |
| [`dsp/`](https://github.com/Left-Hand/Yumud/tree/master/dsp) | Signal processing and control: PID, LQR, ADRC, Kalman and Butterworth filters, sensorless motor observers |
| [`digipw/`](https://github.com/Left-Hand/Yumud/tree/master/digipw) | Power electronics: space-vector PWM, current controllers, phase-locked loops, solar MPPT |
| [`ral/`](https://github.com/Left-Hand/Yumud/tree/master/ral) | Register access layer for CH32 and PY32 parts; STM32 entries are unchecked in the README |
| [`core/`](https://github.com/Left-Hand/Yumud/tree/master/core) | Not described under this name in the README; open it to see which base utilities it holds |
| [`middlewares/`](https://github.com/Left-Hand/Yumud/tree/master/middlewares) | Not described under this name. The README's algo, types, nvcv2 (image processing) and sys sections have no matching top-level folder, so look here and in core/ |
| [`targets/`](https://github.com/Left-Hand/Yumud/tree/master/targets) | Not described in the README; check here for chip-specific or application code |
| [`Yumud.code-workspace`](https://github.com/Left-Hand/Yumud/blob/master/Yumud.code-workspace) | VS Code workspace file |

## Good to know

- The API may change at any time. A stable release is planned only after drivers move to C++20 coroutines, more chips are verified, and the build moves to a tool such as xmake or CMake.
- STM32 is not supported: its register-layer and ARM Cortex-M entries are unchecked. A team using STM32 main controllers would have to port the hardware layers first.
- Author's figures for stepper FOC on a CH32V203: current, speed and position loops at 40 kHz or more, using 36 KB / 64 KB. FOC for brushless motors is not finished.
- Other author figures: a CH32V307 vision controller board runs its vision algorithm at 60 fps (93 KB / 192 KB); a 9-axis sensor node on a CH32V203 takes 6 microseconds per solution (22 KB / 32 KB).
- Fixed-point numbers replace floating point, using a template class based on TI's IQmath with normal arithmetic operators. This suits chips without a floating-point unit.
- Errors are returned as Rust-style Result values. Exceptions are disabled, and the author rules out ever supporting an RTOS, so code built on FreeRTOS tasks would need restructuring.
- Listed as unfinished: BMI088 IMU driver, DMA for SPI and I2C, CAN FD in the hardware layer, MPC, and serial-leg and parallel-leg dynamics. Wheel-legged kinematics are marked done.
- The README does not mention use on a RoboMaster competition robot. It lists awards from other Chinese contests, including a national first prize in the 2025 undergraduate electronic design contest.
- License is Apache-2.0. The repository has a `.gitmodules` file, so check whether submodules must be fetched when cloning. Last change listed: 2026-11-24.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
