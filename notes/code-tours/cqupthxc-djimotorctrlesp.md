# Code tour: DJIMotorCtrlESP: ESP32 driver for DJI M3508, M2006 and GM6020 motors (HXC, CQUPT)

<!-- source: https://github.com/CQUPTHXC/DJIMotorCtrlESP -->
<!-- section: embedded/drivers -->
<!-- about: ESP32 Arduino library that controls DJI M3508, M2006 and GM6020 motors over CAN with position and speed PID, from team HXC. -->

C++ Arduino library that runs DJI motors from an ESP32 with one CAN transceiver, using FreeRTOS tasks for position, speed and current output. It is a motor library only, with no robot logic. The CAN driver is a separate dependency, and one of the two examples names a class that does not exist.

[Repository](https://github.com/CQUPTHXC/DJIMotorCtrlESP) · HXC (Chongqing University of Posts and Telecommunications) · license: GPL-3.0 · commit `65ad56b` of 2025-10-31 · [README notes](../repos/cqupthxc-djimotorctrlesp.md)

## How it runs

1. `examples/location_ctrl/location_ctrl.ino`: the sketch creates `HXC_TWAI CAN_BUS(8, 18)` (TX, RX pins) and `M3508_P19 MOTOR(&CAN_BUS,1)`, then calls `CAN_BUS.setup()` and `MOTOR.setup()`.
2. `src/DJIMotorCtrlESP.cpp`: the `DJI_MOTOR` constructor accepts IDs 1-8, loads the PID gains and registers `DJI_MOTOR_DATA::update_data` as the CAN callback for feedback ID `0x200+ID`.
3. `src/DJIMotorCtrlESP.cpp`: `setup()` starts the bus at 1 Mbit/s if needed, starts one `update_current_task` per CAN bus, stores the motor in `can_bus_map` and starts one `speed_contral_task` per enabled motor.
4. `include/DJIMotorCtrlESP.hpp`: each feedback message fills `can_data`: `angle`, `speed`, `current`, `tempertrue` and the multi-turn `location` in encoder counts (8192 per rotor turn).
5. `src/DJIMotorCtrlESP.cpp`: `set_location()` starts `location_contral_task`, whose PID turns position error into `target_speed` (rotor RPM). `set_speed()` deletes that task and sets the speed directly.
6. `src/DJIMotorCtrlESP.cpp`: `speed_contral_task` applies the optional acceleration limit, then integrates target speed into a moving position target, `speed_location_taget`.
7. `src/DJIMotorCtrlESP.cpp`: its error is speed error plus `speed_location_K` (1000 RPM per rotor turn) times position lag. PID output plus `location_to_current_func` (default 0) becomes `set_current`.
8. `include/PID_CONTROL.hpp`: `PID_CONTROL::control()` applies the dead zone, measures elapsed time with `micros()`, and limits the integral and the output to `_max_value`.
9. `src/DJIMotorCtrlESP.cpp`: `update_current_task` packs currents into 8-byte frames: `0x200` for motors 1-4, `0x1FF` for 5-8, `0x1FE` for GM6020 1-4 and `0x2FE` for GM6020 5-7.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/README.md) | Chinese API reference: usage order, CAN functions, every motor class and method. Some names differ from the code. |
| [`examples/location_ctrl/location_ctrl.ino`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/examples/location_ctrl/location_ctrl.ino) | Smallest example: one M3508 moves between 0 and 8192*20 counts every 5 s. |
| [`examples/speed_ctrl/speed_ctrl.ino`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/examples/speed_ctrl/speed_ctrl.ino) | M3508, M2006 and GM6020 switch between 200 RPM and 0 every 5 s. Needs a class name fix before it compiles. |
| [`include/DJIMotorCtrlESP.hpp`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/include/DJIMotorCtrlESP.hpp) | All class declarations: `DJI_MOTOR`, `M3508_P19`, `M2006_P36`, `GM6020`. Also default gains, current limit, task priorities and stack sizes. |
| [`src/DJIMotorCtrlESP.cpp`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/src/DJIMotorCtrlESP.cpp) | Implementation: setup, enable and disable, speed task, position task, CAN current frames and motor subclasses. |
| [`include/PID_CONTROL.hpp`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/include/PID_CONTROL.hpp) | `pid_param` struct and `PID_CONTROL` class, header only. |
| [`IDFCompatible/Arduino.h`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/IDFCompatible/Arduino.h) | Small replacement for the Arduino header under ESP-IDF: math macros plus `delay`, `millis`, `micros`. |
| [`IDFCompatible/Arduino.c`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/IDFCompatible/Arduino.c) | Implements those three functions with `esp_timer_get_time()` and `vTaskDelay()`. |
| [`IDFCompatible/README.md`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/IDFCompatible/README.md) | Notes for the ESP-IDF folder. Its text was not available for this tour. |
| [`library.json`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/library.json) | PlatformIO package file. Its text was not available; check here for the `HXC_CAN` dependency. |
| [`library.properties`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/library.properties) | Arduino library package file. Its text was not available for this tour. |
| [`.github/workflows/compile-examples.yml`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/65ad56bd979e303c464d6668c3ded6e8fa0a023a/.github/workflows/compile-examples.yml) | CI job that compiles the examples for board `esp32:esp32:esp32`. |

## To run it on your robot

- CAN pins: change TX and RX in the `HXC_TWAI CAN_BUS(8, 18)` line of your sketch to match the wiring of your ESP32 and CAN transceiver.
- CAN driver: install the separate `HXC_CAN` module, which provides `HXC_CAN.hpp` and `HXC_TWAI.hpp`. For another CAN controller, write a class that inherits from `HXC_CAN`.
- Motor type and ID: pick `M3508_P19`, `M2006_P36` or `GM6020` in your sketch and pass the ID set on the ESC or motor (GM6020: 1-7 only, the table has 7 slots). Use base class `DJI_MOTOR` for an M3508 or M2006 without a gearbox.
- Gains: base class defaults in `include/DJIMotorCtrlESP.hpp` are position {0.1, 0.1, 0, dead zone 2000, max 3000} and speed {5, 1, 0.01, dead zone 1, max 10000}. Override with `set_location_pid` and `set_speed_pid`.
- Units: `set_location` takes rotor encoder counts (8192 per rotor turn), not output shaft angle. Multiply by your reduction ratio in the sketch. `set_speed` on the M3508 and M2006 classes takes gearbox output RPM.
- Current limit: the base class default for `max_curunt` is 10000 raw units. Subclass constructors were not visible, so set a limit for each motor with `set_max_curunt` (up to 16384) in your sketch.
- Arms and other gravity loads: pass a position-to-current function to `add_location_to_current_func`. It returns raw current units and is added after the PID output limit, so the total can exceed `max_curunt`.
- ESP-IDF: add the `IDFCompatible` files to the build and set the FreeRTOS tick rate to 1000 Hz. The loop delay is `configTICK_RATE_HZ / control_frequency`, which becomes 0 at lower tick rates with the default 1000 Hz loop.

## Worth reusing

- `include/PID_CONTROL.hpp`: header-only PID with dead zone, time-based integral and derivative, and output limit. It needs only `micros()` and `<cmath>`.
- Speed loop with position lag in `speed_contral_task` (`src/DJIMotorCtrlESP.cpp`): holds position under load at zero speed. It needs FreeRTOS and multi-turn encoder feedback.
- Current frame packing in `update_current_task` (`src/DJIMotorCtrlESP.cpp`): shows the CAN IDs and byte order for the ESCs and GM6020. It depends on `HXC_CAN_message_t`.
- `IDFCompatible/Arduino.h` and `Arduino.c`: small shim for other simple Arduino code under ESP-IDF. It depends on `esp_timer` and FreeRTOS.

## Watch out

- Stop hazard: `update_current_task` skips a frame when all its currents are 0, so a zero command is never sent once every motor in that group is at 0. `stop()` and `unload()` are affected. Test what your ESC does with no new frame.
- `reset_location()` does not update the targets used by the control tasks. On an enabled motor, the changed position looks like a large error and can cause a sudden move. Call `unload()` first, then reset, then `load()`.
- `set_speed()` enables the motor again, even after `stop()` or `unload()`. `set_location()` does not restart the speed task, so after `unload()` you must call `load()` before position control works.
- `setPram` ignores zeros, so a gain cannot be set back to 0, and the position `Kd` (default 0) can stay uninitialized in motors created on the stack or heap. Declare motors as globals. `set_speed_pid` also lets current limits above 16384 through.
- ESP-IDF only: `speed_contral_task` keeps time in a 32-bit `int`, but the shim `micros()` is 64-bit. After about 36 minutes the time step becomes wrong by over 4000 s, which can drive the motor to its current limit.
- `examples/speed_ctrl/speed_ctrl.ino` uses `M2006_P19`, but the header defines `M2006_P36`. The README also has errors: `get_taget_speed` should be `get_target_speed`, and one CAN callback uses `twai_message_t` instead of `HXC_CAN_message_t`.
- Safety gaps: an ID outside 1-8 makes the base constructor return silently with `can` unset, and `setup()` then uses it. If a motor goes offline, its error is set to 0 but the PID integral stays, so current can still be commanded.
- Part of `src/DJIMotorCtrlESP.cpp` was not visible for this tour: the end of the current task, feedback decoding, online timeout and the motor subclasses, including `set_angle`. Read these before use. The license is GPL-3.0.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
