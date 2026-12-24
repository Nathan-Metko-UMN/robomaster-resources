# Code tour: TRoMaC RM2025 dart launcher firmware: homing, auto-loading, vision aiming, firing

<!-- source: https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F4 FreeRTOS firmware for TRoMaC's 2025 dart launcher: 9 motors on two CAN buses, self-homing, 4-dart auto-loading, green-light yaw aiming and referee system input. -->

Keil/CubeMX C firmware with FreeRTOS for a 4-dart launcher on an STM32F4 main controller. It runs 9 motors on two CAN buses plus a trigger servo, and reads a remote, an onboard computer and the referee system. It looks like match code, with leftovers from a 2024 sentry chassis project.

[Repository](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded) · TRoMaC (Taiyuan University of Technology) · 2025 · license: Conflicting: LICENSE file is MIT, README says all rights reserved · commit `0dd014c` of 2026-09-14 · [README notes](../repos/j-r-young-2025robmaster-flying-dart-embedded.md)

## How it runs

1. Start-up, `Core/Src/main.c`: sets up CAN1, CAN2, four UARTs and timers, starts the remote, referee system and vision links, registers 12 devices with `Device_MonitoringInit`, sets up the OLED keypad, then starts FreeRTOS.
2. Tasks, `Core/Src/freertos.c`: creates `ControlTask` (512-word stack), `debugTask`, `OLEDkeyboardTask` and an empty default task, all at `osPriorityNormal`. `RefereeTask` is never created; referee data is parsed in the USART3 interrupt.
3. Control loop, `Task/ChassisTask.c`: `ControlTask` starts PWM on TIM3 channel 1, calls `Dart_AutoHome()` once, then every 2 ms sends `ShootTarget` to the onboard computer, calls `Dart_Control()` and sends the motor commands.
4. Motor feedback, `Core/Src/can.c`: `HAL_CAN_RxFifo0MsgPendingCallback` stores position, speed and current in `motor_data`, and counts turns so that `sumPosition` is a continuous position (8192 counts per rotor turn).
5. Operator mode, `Application/Ctrl.c`: `CtrlHandle_Update` reads the switches. SwA up is `CtrlWay_Safe`. With SwA down, `Race_Mode` 1 gives match mode `CtrlWay_Copt`, SwB down gives `CtrlWay_RC`, and SwD down requests homing again.
6. Pre-match check, `Task/Auto_Load.c`: while `Fire_Detect` is 0, `Fire_Ready_Judge()` lowers the lift, pulls the slide down onto the trigger, presses in the first dart, raises the lift, returns the spring motors and checks the next dart is loaded.
7. Firing cycle, `Task/Auto_Load.c`: `Auto_Load_Control()` loops `Fire_Ready` (servo releases), `Fire_Charge` (lift drops, springs pull the slide down) and `Sliding_table_In_Place` (dart pressed in, lift and springs return).
8. Shot grouping, `Task/Auto_Load.c`: target type 3 (random moving) fires single darts. Otherwise SwB selects pairs, or three darts and then one. After the last dart, position motors hold and the yaw and friction wheel motors go to safe mode.
9. Aiming, `Task/Auto_Load.c`: `Yaw_Vision_Control()` sets yaw speed to 10.0 x `x_pixel_err` when the green light is seen, and 0 within 1 pixel. If the light is not seen during a firing window, it can sweep right at speed target 200.
10. Outputs: `Task/ChassisTask.c` sends CAN1 0x200 and CAN2 0x200, 0x1FF and 0x2FF each loop. `Task/debugTask.c` streams 10 floats in VOFA JustFloat format on UART4 every 2 ms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/README.md) | Chinese overview: features, motor counts, season results. The architecture image and portfolio link are unfilled placeholders. |
| [`Task/ChassisTask.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Task/ChassisTask.c) | `ControlTask`, the 2 ms main loop, and the CAN slot of every motor. The name is left over from a chassis project. |
| [`Task/Auto_Load.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Task/Auto_Load.c) | The core logic: pre-match check, three-state firing cycle, spring, lift, friction wheel and trigger moves, yaw aiming. |
| [`Task/Auto_Load.h`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Task/Auto_Load.h) | `Position_enum` values such as `Up`, `Mid`, `Down`, `Running` and `OK`, used all through the loader. |
| Task/Dart.c and Task/Dart.h | By name and usage, the home of `DartCtrlHandle`, `Dart_Control()` and `Dart_AutoHome()`. Contents were not in the source I read; open them early. |
| [`Application/Ctrl.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Application/Ctrl.c) | Remote switch logic that picks safe, remote or match mode. `Ctrl.h` holds the lever values and mode enums. |
| [`Core/Inc/can.h`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Core/Inc/can.h) | CAN ID of each motor on both buses. |
| [`Core/Src/can.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Core/Src/can.c) | CAN set-up, encoder feedback parsing and the `CAN_TX_*` send functions. |
| [`Libraries/TRoMaC_device/Motor.h`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Libraries/TRoMaC_device/Motor.h) | `motor_data` and `motor_pid` structures. The comments say which mechanism each motor drives. |
| [`Application/Vision.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Application/Vision.c) | USART1 link to the onboard computer: DMA double buffer, frame parsing. The frame layout is in `Vision.h`. |
| [`Task/Referee/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/0dd014c428af62fa1344d07e04fc87035576f719/Task/Referee) | Referee system parser on USART3, marked v1.8.0 (2025-04-19). It provides `Dart_info`, so this is the copy the dart code needs. |
| [`Libraries/TRoMaC_device/DR16/rc_SBUS.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Libraries/TRoMaC_device/DR16/rc_SBUS.c) | Remote decoding for the FlySky FS-i6X (25-byte frame) and the DJI DT7 (18-byte frame). |
| [`Libraries/TRoMaC_device/OLEDKeyboard/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/0dd014c428af62fa1344d07e04fc87035576f719/Libraries/TRoMaC_device/OLEDKeyboard) | OLED screen and CH455 keypad menu on software I2C, used to enter values such as dart offsets and trigger position. |
| [`Libraries/TRoMaC_common/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/0dd014c428af62fa1344d07e04fc87035576f719/Libraries/TRoMaC_common) | Helpers: device online check, software I2C, limit macros and PID (`pid.c` was not in the source I read). |
| [`Task/debugTask.c`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/0dd014c428af62fa1344d07e04fc87035576f719/Task/debugTask.c) | VOFA live plot output. Edit the `data[]` list to plot other variables. |
| [`Application/Referee/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/0dd014c428af62fa1344d07e04fc87035576f719/Application/Referee) | Older referee parser on USART1 plus client UI code. It duplicates `Task/Referee/`. |

## To run it on your robot

- Motor IDs, `Core/Inc/can.h`: CAN1 has trigger mover 0x201, left spring 0x202, right spring 0x203. CAN2 has small friction wheel 0x201, friction wheels 0x202 and 0x203, lift 0x204, loader 0x205, yaw 0x20A.
- Motor slots, `Task/ChassisTask.c`: the argument order in each `CAN_TX_*` call must match the ESC IDs. Changing `can.h` alone only changes feedback, not which motor receives a command.
- Loader tuning, `Task/Auto_Load.c`: friction wheels 6300 in and 1200 out, small friction wheel 2000, spring target step 800 then 600 counts per call (switch at 950000 counts), spring speed limit 7300. All are plain numbers.
- Loader timing, `Task/Auto_Load.c`: delays are loop counts, for example `Fire_After_Time` > 300, `Servo_Time` 250 and `Press_In_After_Time` 70. At one call per 2 ms these are about 600, 500 and 140 ms. Changing the loop period changes them all.
- Travel limits and gains: `PositionZero`, `PositionEnd` and `Pull_Spring_Dif` depend on your mechanism. `Motor_PID_ParamInit` is declared in `Motor.h` but not defined in `Motor.c`; look for these values in `Task/Dart.c` and `Dart.h`.
- Remote: set `RC_FRAME_LENGTH` in `rc_SBUS.h` to 25u (FS-i6X) or 18u (DT7). For a DT7 also rewrite the switch logic in `Application/Ctrl.c` and `Task/Auto_Load.c`: both read channels 5 and 7, which the DT7 branch never fills.
- Vision link, `Application/Vision.h`: the onboard computer must send 10 packed bytes: `IdentifyFlag`, float `x_pixel_err`, float `x_distance_err`, `tail`. It receives one target-type byte (1 fixed, 2 random fixed, 3 random moving).
- Pins: trigger microswitch PA5, CAN1 PA11/PA12, CAN2 PB12/PB13, keypad I2C PB10/PB11, servo PWM on TIM3 channel 1. Change them in `2025_Flying_Dart.ioc`, plus `Auto_Load.c` and `OLEDkeyboard_Config.h`, where they are hard-coded.

## Worth reusing

- Firing cycle in `Task/Auto_Load.c`: a worked order of operations for a spring launcher with a lift and friction wheel loader. It depends on `DartCtrlHandle`, `motor_data` and the `*_SetCtrlMode` functions.
- 2025 referee structures and command IDs in `Task/Referee/Referee.h`, with the parser in `Referee.c`. Needs `crc.c` and `referee_usart.c`; remove the `hCtrl` lines.
- Remote decoder `rc_SBUS.c` with key press detection in `monitoring_key.c` (single, double, long press). Needs USART2 receive DMA; remove the `DartCtrlHandle` line in `sbus_to_rc`.
- Device online check `DeviceCheck.c`: call `Device_Update` on each message and `Device_OnlineCheck_ALL` every 1 ms. A device goes offline about 150 ms after its last message at full health.
- OLED and keypad menu in `OLEDKeyboard/` with `Simiic.c`: change settings on the robot without a PC. Needs TIM10 as the delay counter and two GPIO pins.
- CRC8 and CRC16 functions in `Task/Referee/crc.c`: drop `headfiles.h` from `crc.h` and they stand alone. Avoid the CRC32 functions in `Application/CRC_Check.c`: they cut the running value to 16 bits.

## Watch out

- Motion at power-up: `ControlTask` calls `Dart_AutoHome()` before its loop, with no remote check in `ChassisTask.c`. If the PA5 microswitch never closes, `Compress_the_spring()` has no timeout, only travel limits. Keep clear when powering on.
- Not checked: `Dart.c`, `pid.c`, `usart.c`, `stm32f4xx_it.c` and part of `Auto_Load.c` were missing from the source I read. The README's four firing interlocks and its homing method are therefore the author's claims.
- Chip and project names disagree: the README says both STM32F427 and STM32F407, while the startup file is for the F407. Build files are named `2024_Sentinel_Chassis`. The README's `Project.uvprojx` is not in the file list I had.
- Duplicate code: `Application/Referee/` and `Task/Referee/` define the same functions, and the older one takes the USART1 interrupt that vision uses. Build only `Task/Referee/`. `CRC_Check.c` also repeats the CRC function names.
- Per-dart aim offset: `Yaw_Vision_Control()` computes `Pixel_Offset` from the keypad value, but the subtraction in the yaw speed line is commented out, so it does not change yaw there.
- Lost target: the comment says yaw waits 1.6 s before sweeping, but `Vision_Time` is 8000 counts. At one count per 2 ms loop that is 16 s, longer than the 15 s firing window.
- Two likely bugs: `Yaw_Return()` sets the lift motor to position mode instead of yaw. In `rc_SBUS.c`, `SBUS_callback` clears the buffer bit on `DMA1_Stream1` instead of on the remote's own DMA stream.
- Vision frames are checked by length only, not by `tail` or a checksum, and `Vision.c` never reports the link to the online check. License conflict: `LICENSE` is MIT, but the README bans changes, sharing and competition use without permission.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
