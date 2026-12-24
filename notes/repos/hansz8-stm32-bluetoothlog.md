# STM32_BluetoothLog: Bluetooth telemetry and tuning library, Dream Chaser, 2022 season

<!-- source: https://github.com/HansZ8/STM32_BluetoothLog -->
<!-- section: embedded/tools -->
<!-- about: Dream Chaser's C library for streaming STM32 variables over a Bluetooth serial module to an Android app, with first-version support for receiving tuning values. -->

Small C library for STM32 robot boards that streams chosen variables over a Bluetooth serial module to Dream Chaser's Android app for live monitoring. It includes a trimmed generic version and the original infantry version. Receiving tuning values from a phone is a first version only.

[Repository](https://github.com/HansZ8/STM32_BluetoothLog) · C · DreamChaser (Beijing Institute of Technology) · 2022 · license: bachelor License, Version fff.0 (joke license) · last change 2022-09-28

## What you need

- STM32 board with a free UART (the example uses `huart6`)
- STM32 HAL (the code uses `UART_HandleTypeDef`)
- Keil project to add the files to
- Bluetooth serial module, renamed with AT commands so its name contains `RoboMaster` or `RM`
- Android phone with the Dream Chaser debug client: https://gitee.com/bitrm2022hardware/dream-chaser-debug
- DreamChaser Debugger V2.0+ for Int8, Int16 and Int32 values

## Build and run

1. Set the Bluetooth UART to 115200 baud, 8 data bits, no parity, 1 stop bit (the infantry settings), or match your own module.
2. Use AT commands to give the module a name containing `RoboMaster` or `RM`; otherwise the Android client will not find it.
3. Add `debug_BTlog.c` and `debug_BTlog.h` to the Keil project and work through the TODO marks in the C file.
4. Set the UART handle in `debug_BTlog.c`: `UART_HandleTypeDef* Const_BTlog_UART_HANDLER = &huart6;`
5. In `Uart_RxIdleCallback()`, call `BTlog_RXCallback(huart)` when `huart == Const_BTlog_UART_HANDLER`.
6. In `BTlog_Init()`, register each variable, for example `ADD_SEND_DATA(imu->angle.pitch, Float, "imu->angle.pitch");`. Pass the variable itself, not a pointer. Make system time the first variable.
7. Call `BTlog_Init()` at the end of startup, after all data sources are initialized.
8. Call `BTlog_Send()` from a timer interrupt or on chosen events. Set the minimum interval with `Const_BTlog_HEART_SENT_PERIOD` (10 ms in the example).

## Where things are

| Path | What is there |
|---|---|
| [`debug_BTlog.c`](https://github.com/HansZ8/STM32_BluetoothLog/blob/master/debug_BTlog.c) | Generic version: UART handle, send interval, variable registration and TODO marks |
| [`debug_BTlog.h`](https://github.com/HansZ8/STM32_BluetoothLog/blob/master/debug_BTlog.h) | Header for the generic version |
| [`debug_BTlog_forInfantry.c`](https://github.com/HansZ8/STM32_BluetoothLog/blob/master/debug_BTlog_forInfantry.c) | Original infantry code with custom features and many conditional compilation blocks |
| [`readme.md`](https://github.com/HansZ8/STM32_BluetoothLog/blob/master/readme.md) | Setup, usage and troubleshooting, in Chinese |

## Good to know

- Supported types are BYTE, uInt8, uInt16, uInt32, Float, Char, Int8, Int16 and Int32. Display names are cut off after 19 characters.
- The README advises against send rates above 500 (unit not stated, probably Hz), because the Bluetooth link can block. Raising the module's baud rate helps.
- The authors calculate a theoretical 7.6k samples per second at 921600 baud when sending the tick time plus one 4-byte value. No measured result is given.
- To receive values, register them with `ADD_RECV_DATA(...)` in exactly the same order as in the phone app. The README points to a third-party Bluetooth debugger app for this, and says that app in theory cannot read the data this library sends.
- Blank phone screen: check that board-side receiving is set up (it is mandatory), that the module works and that the baud rate matches. Stuck on the first frame: check the variable types.
- If the phone cannot plot against exact time, check that the first registered variable is system time.
- The sample code uses the team's own names, such as `Uart_RxIdleCallback()`, `__FN_IF_ENABLE` and `Ins_GetIMUDataPtr()`. Expect to replace them with your firmware's equivalents.
- The license text is a joke modeled on Apache 2.0 ("bachelor License", copyright 2021 GDDG08), and GitHub lists no license. Ask the author before reusing the code.
- There is no example project, and no STM32 model or Bluetooth module is named. The last changelog entry (2022-04-30) fixes a pointer precedence bug and adds a remote controller demo. The last repository change is 2022-09-28.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
