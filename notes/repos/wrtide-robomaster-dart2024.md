# RoboMaster_Dart2024: dart launcher firmware, Qianli (Chongqing University), 2024

<!-- source: https://github.com/WRtidE/RoboMaster_Dart2024 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F446 and FreeRTOS firmware for Qianli's 2024 friction-wheel dart launcher, with pin map, CAN layout, PID gains and SBUS remote mapping. -->

Embedded control firmware for the 2024 dart launcher of team Qianli, Chongqing University. It runs the friction wheels, dart push, magazine switching and pitch/yaw gimbal from an SBUS remote. The README describes manual control only and gives no test results.

[Repository](https://github.com/WRtidE/RoboMaster_Dart2024) · C · MechaX (Chongqing University) · 2024 · license: No formal license; README says for study and reference only · last change 2026-05-13

## What you need

- STM32F446 main controller, 168 MHz, 8 MHz HSE crystal
- 2x 3508 motors for the friction wheels (CAN1)
- 2x 2006 motors: dart push and magazine switching (CAN1)
- 6020 motors for the gimbal (CAN2): indices 5 and 6 pitch, 7 yaw; index 4 has no stated role
- SBUS remote and receiver on UART3 (PC10/PC11, DMA)
- Keil MDK-ARM v5 or later, ARM Compiler 5 or 6
- STM32F4xx DFP pack for Keil
- FreeRTOS v10.3.1 (in the project)
- ST-Link or J-Link programmer

## Build and run

1. Check that every motor's CAN ID matches the code before power-on, and pair the SBUS remote with its receiver.
2. Open `Dart_2024/MDK-ARM/Dart_2024.uvprojx` in Keil.
3. Select the target configuration (Debug or Release) and build with F7.
4. Flash over ST-Link or J-Link with Keil's download command (F8).
5. On the first run, calibrate the gimbal zero position.
6. Set switch s[0] for friction wheel speed: 1 = -3600, 2 = -3580, 3 = -3100. Set s[1] to 1 or 3 to enable the wheels, 2 to stop them.
7. Use the sticks: ch[0] yaw, ch[1] pitch, ch[2] magazine switching, ch[3] dart push.

## Where things are

| Path | What is there |
|---|---|
| `Dart_2024/MDK-ARM/Dart_2024.uvprojx` | Keil project file |
| `Dart_2024/Dart_2024.ioc` | STM32CubeMX pin and peripheral configuration |
| `Dart_2024/MDK-ARM/Task/Friction_task.c` | Friction wheels, dart push and magazine switching, 1 kHz task |
| `Dart_2024/MDK-ARM/Task/Dart_task.c` | Pitch/yaw gimbal control and remote data handling, 1 kHz task |
| `Dart_2024/MDK-ARM/App/PID.c` | Speed and position PID: `pid_calc()` and `pos_pid_calc()` |
| `Dart_2024/MDK-ARM/App/can_user.c` | CAN communication wrapper |
| `Dart_2024/MDK-ARM/App/motor.c` | Motor data processing |
| `Dart_2024/MDK-ARM/App/remote_control.c` | SBUS remote parsing |
| `Dart_2024/MDK-ARM/Bsp/` | Low-level CAN and remote receiver drivers |
| `Dart_2024/Core/` | CubeMX-generated HAL setup, including `main.c` and `freertos.c` |

## Good to know

- PID gains: friction wheel speed loop Kp 10, Ki 0, Kd 0; gimbal position loop Kp 1, Ki 0, Kd 1. The position loop handles wraparound of the 14-bit angle. Retune for other hardware.
- The speed table calls -3580 the low setting and -3100 the medium one, but -3580 is nearly as fast as the high setting (-3600). Units are not stated. Check the values in the code.
- Pins: CAN1 on PA11/PA12, CAN2 on PB12/PB13, magazine motor output on PC14. A different board needs these changed in the CubeMX project.
- Listed protections: position limits on gimbal and dart push, stop on motor overcurrent, switch-based angle zeroing, and a speed ramp in `speed_ramp()`. Motor output is capped at +/-16,000.
- The README also gives an `st-flash write` command that takes the `.axf` file. `st-flash` normally expects a raw binary, so use Keil's download or convert the file first.
- The overview describes the push mechanism as pneumatic/mechanical, while the motor table assigns it a 2006 motor. No air cylinder or solenoid valve is listed.
- The README mentions no vision aiming, referee system link, muzzle speed or accuracy data.
- No CAD, wiring diagram or parts list is mentioned.
- No standard license is given. The README says the project is for competition use and for study and reference only.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
