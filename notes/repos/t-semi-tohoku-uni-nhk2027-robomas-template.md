# nhk2027_robomas_template: STM32G474 control for four RoboMaster motors, T-semi, 2027

<!-- source: https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template -->
<!-- section: embedded/drivers -->
<!-- about: STM32G474 template from T-semi (Tohoku University, NHK Robocon 2027) that runs four RoboMaster motors over CAN with current, speed and position control plus limit-switch homing; in development. -->

STM32G474 firmware template by T-semi (Tohoku University) for an NHK Robocon 2027 mechanism, not a RoboMaster robot. It drives four RoboMaster motors over CAN with current, speed or position control and homes two of them on limit switches. Still in development.

[Repository](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template) · C · T-semi (Tohoku University) · 2027 · license: not stated · last change 2026-12-24

## What you need

- STM32G474 microcontroller
- Isolated RoboMaster CAN board v3.1 (named in the README; no schematic in the file list)
- Up to four RoboMaster motors with ESCs at feedback IDs 0x201 to 0x204; motor model not stated
- Limit switches on PC0 (motor 0x202) and PC1 (motor 0x201)
- For CAN input: a host on FDCAN1 set up for CAN FD with bit rate switching
- CMake; STM32CubeMX to edit the .ioc file

## Build and run

1. Pick the command source in `User/Inc/app_config.h`: `APP_INPUT_MODE` is `APP_INPUT_CAN` by default; use `APP_INPUT_TEST` for bench tests.
2. For a bench test, write commands in `test_command_update()` in `User/Src/test_command.c`, after the loop that stops all motors. Index 0 to 3 is ID 0x201 to 0x204.
3. Set current and speed limits, PID gains, the 36:1 reduction ratio, homing speed and switch polarity for your mechanism.
4. Build with the Debug or Release preset in `CMakePresets.json`, then flash. The README gives no exact commands.
5. Connect at least one motor. `setup()` waits until one sends feedback, then zeroes all positions 100 ms later and starts the 1 ms loop.
6. Check the UART log for `Command input: CAN` or `Command input: TEST`.
7. With motors undriven, check switch levels and feedback. Then test that a stop command during homing holds the current at 0.
8. Test current control, then speed, then position. Tune the speed loop before the position loop.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/README.md) | Japanese manual: control flow, CAN IDs, settings, limits, test order |
| [`README_SEPARATION.md`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/README_SEPARATION.md) | Details of the split between generated code and user code |
| [`User/Src/user_main.c`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Src/user_main.c) | setup(), loop(), mechanism settings, HAL callbacks, CAN command parsing, homing, logging |
| [`User/Src/motor_control.c`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Src/motor_control.c) | PID, multi-turn position and command handling, independent of HAL and CAN |
| [`User/Inc/motor_control.h`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Inc/motor_control.h) | Motor and MotorCommand structures, control period, encoder constants |
| [`User/Src/can_comms.c`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Src/can_comms.c) | CAN start-up, sending, packing of motor current commands |
| [`User/Src/command_source.c`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Src/command_source.c) | Stores CAN commands and selects CAN or test input |
| [`User/Src/test_command.c`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Src/test_command.c) | Place to write bench test commands |
| [`User/Inc/app_config.h`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/User/Inc/app_config.h) | Switch between CAN and test input |
| [`Core/Src/`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/tree/main/Core/Src) | CubeMX code for FDCAN, GPIO, timer, UART and interrupts |
| [`nhk2027_robomas_template.ioc`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/nhk2027_robomas_template.ioc) | STM32CubeMX configuration |
| [`CMakePresets.json`](https://github.com/T-semi-Tohoku-Uni/nhk2027_robomas_template/blob/main/CMakePresets.json) | Debug and Release build presets |

## Good to know

- Host commands never time out: the last target is held. The host protocol has no stop, speed or current packet, only ID 0x230: two big-endian int32 output-shaft angles in degrees, first for 0x202, then for 0x201.
- A failed motor CAN send is only counted in `can_tx_error_count`; there is no stop or recovery.
- A motor silent for over 500 ms gets zero output, then resumes its held command when feedback returns, without a PID reset. If 0x201 is silent for over 1200 ms, the microcontroller restarts.
- 0x201 and 0x202 home at 500 rpm on their first drive command, in test mode too. There is no homing timeout or switch debounce. Polarity differs: PC0 triggers on LOW, PC1 on HIGH. PC0 also re-zeroes 0x202 on every later rising edge.
- Defaults: position kp 1.2; speed kp 5, ki 1; limits 16384 (raw ESC current) and 5200 rpm. The README does not guarantee them for any mechanism. There is no acceleration limit.
- Current mode sends a raw value and relies on the ESC's own current loop. Values are not amps or Nm. Stopping means zero current, not braking or holding position.
- Motor count and IDs are fixed at four. A send branch for 0x205 to 0x208 exists, but eight motors need changes to the array, IDs and receive code.
- Test commands run inside the 1 ms interrupt, so avoid `HAL_Delay()`, wait loops and `printf()`. They repeat every cycle with no automatic stop.
- No license is stated, and the README reports no measured results. It describes no gimbal, shooter or referee system code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
