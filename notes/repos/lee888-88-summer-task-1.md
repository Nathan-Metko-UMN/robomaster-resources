# Summer-Task-1: two-board gimbal and chassis training project on STM32F103

<!-- source: https://github.com/lee888-88/Summer-Task-1 -->
<!-- section: embedded/tutorials -->
<!-- about: Training project that models an infantry gimbal and chassis control chain on two STM32F103C8T6 boards linked by CAN, with FreeRTOS, a motor speed loop and stall protection. -->

Bench model of a RoboMaster infantry control chain, by GitHub user lee888-88 (team not stated). A gimbal board reads a joystick and drives a servo; a chassis board receives commands over CAN and runs one motor in closed loop. It is a training exercise, not robot firmware.

[Repository](https://github.com/lee888-88/Summer-Task-1) · C · license: not stated · last change 2026-08-26

## What you need

- 2x STM32F103C8T6 boards, 8 MHz crystal, 72 MHz system clock
- CAN link between the boards on PA11/PA12 at 1 Mbit/s (transceiver model not stated)
- Gimbal board: analog X/Y joystick with push button, continuous-rotation servo
- Chassis board: MG310 motor with Hall encoder, TB6612 motor driver
- Chassis board: SSD1306 OLED on I2C1 (PB8/PB9)
- External LED on PA3 of each board; 0.1 uF capacitor to ground on each joystick ADC input
- ST-Link over SWD, with OpenOCD
- CMake and Arm GNU Toolchain, C11
- STM32Cube FW_F1 V1.8.7, FreeRTOS V10.3.1 with CMSIS-RTOS2

## Build and run

1. Wire both boards from the README pin table. Gimbal: joystick PA0/PA1, button PA4, servo PA6. Chassis: motor PWM PA2, encoder PA8/PA9, TB6612 PB12 to PB14, OLED PB8/PB9.
2. Build the gimbal firmware with CMake preset `gimbal`; the output is `build-gimbal/final_gimbal.elf`.
3. Build the chassis firmware with CMake preset `chassis`; the output is `build-chassis/final_chassis.elf`.
4. Flash each ELF to its board with ST-Link and OpenOCD. `stm32f103c8_blue_pill.cfg` in the root appears to be the OpenOCD configuration; the README gives no flash command.
5. Set joystick, encoder, PID and protection values for your parts in `Core/Inc/config/app_config.h`, then rebuild.
6. At power-up, joystick X drives the servo and Y drives the motor. Press the button to switch to fixed spin mode (servo +20 RPM, motor +200 RPM); press again to return.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lee888-88/Summer-Task-1/blob/main/README.md) | Full design description in Chinese: pins, tasks, CAN frames, control formulas, parameters |
| `Core/Inc/config/app_config.h` | All tunable application parameters: speeds, PID, feedforward, timeouts, fault thresholds |
| `Core/Inc/config/board_role.h` | Checks that exactly one board role is selected per build |
| `Core/Src/app/` | Application layer: app_start, app_gimbal and app_chassis with tasks, modes and fault handling |
| `Core/Src/middleware/` | CAN message encoding and validation (board_can_protocol) and the PID controller |
| `Core/Src/bsp/` | Drivers for joystick, servo, CAN, encoder, motor, OLED and status LED |
| [`CMakePresets.json`](https://github.com/lee888-88/Summer-Task-1/blob/main/CMakePresets.json) | Build presets; the README names `gimbal` and `chassis` |
| [`final.ioc`](https://github.com/lee888-88/Summer-Task-1/blob/main/final.ioc) | STM32CubeMX project shared by both boards |
| [`stm32f103c8_blue_pill.cfg`](https://github.com/lee888-88/Summer-Task-1/blob/main/stm32f103c8_blue_pill.cfg) | Board configuration file, apparently for OpenOCD |

## Good to know

- One source tree builds both firmwares through the macros `BOARD_GIMBAL` and `BOARD_CHASSIS`. Code is split into BSP, middleware and application layers, and application code does not touch HAL handles directly.
- Control frame `0x101` goes gimbal to chassis every 10 ms: 8 bytes, little-endian, with status bits, sequence number and protocol version 4. Heartbeat `0x102` returns every 20 ms with a 1-byte counter.
- With no valid control frame for 100 ms, the chassis sets the motor target to 0. If the gimbal board gets no heartbeat for 100 ms, its PA3 LED starts a breathing pattern.
- The motor loop runs every 10 ms with feedforward plus PID: Kp 0.10, Ki 0.20, Kd 0. Feedforward is 0.18 x RPM + 3.0 percent, fitted from no-load tests. Target is limited to +/-400 RPM and duty to 90 percent.
- Stall protection: with a target of at least 30 RPM, feedback below 10 RPM or in the wrong direction for 500 ms latches a fault and disables the TB6612. Returning the target to 0 clears it.
- Calibration is specific to the author's parts: 1061 encoder counts per output shaft turn, and joystick centers at ADC 3270 to 3330 (X) and 3140 to 3200 (Y). Measure your own.
- Servo RPM on the OLED is estimated from pulse width (about +/-38 RPM at the limits), not measured. The servo has no speed feedback.
- To use it on a real infantry you would have to add what the README does not cover: referee system, IMU, RoboMaster motors and ESCs, multi-wheel chassis kinematics, shooter and power limit. Input is a wired joystick, not an RC receiver.
- No license is stated. The README has no exact build or flash commands, wiring diagram, CAN transceiver model or closed-loop test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
