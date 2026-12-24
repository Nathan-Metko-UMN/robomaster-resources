# NERV: C11 motor, chassis and gimbal control library for STM32H7 (LIMITI, UESTC)

<!-- source: https://github.com/UESTC-LIMITI-RM/NERV -->
<!-- section: embedded/frameworks -->
<!-- about: C11 library from UESTC's LIMITI team for STM32H7 with one API for Damiao and DJI motors, omni/mecanum chassis control and 4-axis gimbal control; you supply the hardware hooks. -->

Embedded C library from the LIMITI team at UESTC that drives Damiao and DJI motors through one API and adds omni or mecanum chassis control and 4-axis gimbal control. It is a library, not full robot firmware: you write the hardware hooks and the application.

[Repository](https://github.com/UESTC-LIMITI-RM/NERV) · C · LIMITI (University of Electronic Science and Technology of China) · license: MIT · last change 2026-11-04

## What you need

- STM32H7 main controller, or another platform through `NERV_PLATFORM_CUSTOM`
- FDCAN bus for the motors
- C11 compiler; Keil is the README's example project setup
- Supported motor: Damiao DM-J4310-2EC (MIT, position-velocity or velocity mode)
- Supported motor: DJI M3508 with C620 ESC (current mode)
- Supported motor: DJI M2006 with C610 ESC (current mode)
- Supported motor: DJI GM6020 (current or voltage mode)
- No RTOS and no dynamic memory required

## Build and run

1. In `config/Inc/config.h`, set `NERV_PLATFORM` to `NERV_PLATFORM_STM32H7` or `NERV_PLATFORM_CUSTOM`. The default, `NERV_PLATFORM_NONE`, stops the build with an error.
2. In the same file, switch modules on or off with `NERV_USE_MOTOR`, `NERV_USE_CHASSIS`, `NERV_USE_GIMBAL`, `NERV_USE_MOTOR_DM` and `NERV_USE_MOTOR_DJI`.
3. Add to your project the `.c` files in `public/Src`, `module/motor/Src`, `module/motor/driver` (plus `DM` and `DJI`), `module/chassis/Src` and `module/gimbal/Src`, and `config/Src/config_check.c`.
4. Add include paths: `public/Inc`, `config/Inc`, `bsp/Inc`, `module/motor/Inc`, `module/motor/driver` (plus `DM` and `DJI`), `module/chassis/Inc`, `module/gimbal/Inc`.
5. Write the FDCAN init, start, stop, filter and transmit functions, and put them in a `NERV_FDCAN_OpsTypeDef` table used by your bus instance.
6. Fill a `NERV_Motor_ConfigTypeDef` (driver, bus, device ID, offline timeout, temperature limit), then call `NERV_Motor_Init`, `NERV_Motor_Enable` and `NERV_Motor_SetControl`.
7. Call `NERV_Motor_UpdateGroup` periodically with a millisecond tick. In the FDCAN receive interrupt, route each frame by `frame.id` to the matching motor with `NERV_Motor_OnRx`.
8. For a chassis, set `NERV_CHASSIS_TYPE`, supply the translate, rotate and wheel PID configs, call `NERV_Chassis_Init` and `NERV_Chassis_SetVelocity`, then call `NERV_Chassis_Update` periodically.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/UESTC-LIMITI-RM/NERV/blob/main/README.md) | Setup steps, API examples, motor table and configuration macros (Chinese) |
| `config/Inc/config.h` | Compile-time settings: platform, modules, chassis type, odometry |
| `config/Src/config_check.c` | Compile-time checks of those settings |
| `bsp/Inc/` | Hardware interfaces to implement: `nerv_fdcan.h`, `nerv_gpio.h`, `nerv_pwm.h`, `nerv_time.h` |
| `module/motor/` | Common motor API, with Damiao drivers in `driver/DM` and DJI drivers in `driver/DJI` |
| `module/chassis/` | Four-wheel omni and mecanum kinematics, speed control, odometry |
| `module/gimbal/` | 4-axis gimbal control |
| [`public/`](https://github.com/UESTC-LIMITI-RM/NERV/tree/main/public) | Utilities, math, PID, unit conversion, logging, status codes |
| [`AGENTS.md`](https://github.com/UESTC-LIMITI-RM/NERV/blob/main/AGENTS.md) | Maintainer notes: development rules, naming and module design |
| [`LICENSE`](https://github.com/UESTC-LIMITI-RM/NERV/blob/main/LICENSE) | MIT license text |

## Good to know

- Chassis control is cascaded: body speed loops correct the target in m/s and rad/s, inverse kinematics gives wheel speeds, and a speed loop per wheel outputs current in A. All three PID configs are mandatory, and the README gives no example gains.
- The gimbal module runs the large yaw in velocity mode and the small yaw and pitch in position mode. Roll uses a speed loop to seek its position and has a stall-hold function; the README does not explain the details. It has no gimbal code example.
- Errors are reported two ways: return values for the current call, and sticky status bits for offline motor, over-temperature, failed transmit and chassis faults. Reading the bits does not clear them; for motors, call `NERV_Motor_ClearError`.
- `NERV_Motor_UpdateGroup` also checks for offline and overheated motors. It groups commands by bus and frame ID and sends one frame per group each cycle.
- Feedback is in rad, rad/s and degrees Celsius.
- Defaults to check: the chassis type is omni, so mecanum robots must change it, and odometry is disabled.
- The README says no CMake or Makefile is provided, but the top level contains a `CMakeLists.txt`. Its purpose is not explained, so inspect it before relying on it.
- Porting is meant to need only the four `bsp/Inc` interfaces, with no module changes. The README shows no swerve or wheel-legged support, power limit, referee system or shooter code.
- Very new: created 2026-10-26, last changed 2026-11-04, 2 stars. The README gives no test results, robot it has run on, or complete example project. MIT license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
