# Purdue RoboMaster legacy control base (STM32, FreeRTOS)

<!-- source: https://github.com/PurdueRM/control-base -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of PurdueRM/control-base. -->

Archived C code shared by Purdue's robots, with algorithm, BSP and device folders. The English README covers VSCode, Arm GCC and OpenOCD setup on Windows, macOS and Linux, plus a GM6020 motor config example and debugging fixes.

[Repository](https://github.com/PurdueRM/control-base) · C · BoilerBots (Purdue University) · license: Apache-2.0 · last change 2025-03-16

## Known problems and fixes

- **How do you flash the board with OpenOCD when some people have ST-Link and others CMSIS-DAP probes?** Commit 660bcd28cc71d8db45018a768f39d12d5bd95b05 adds a download function that adapts to ST-Link or CMSIS-DAP. The authors tested it in Windows PowerShell. ([issue 28](https://github.com/PurdueRM/control-base/issues/28))
- **No UART messages are received from the Jetson Orin after a power cycle.** Closed with commit f614136f00574b9d47a721a3e5bec6563266317f. The thread does not explain the cause or report a test result, so read the commit and retest a power cycle yourself. ([issue 15](https://github.com/PurdueRM/control-base/issues/15))
- **The buzzer melody code blocks the task that plays it.** Proposed: keep a counter in a FreeRTOS task and compare it with each note's duration. Count only after a play request (use a flag in the buzzer instance) and guard against counter overflow. Commit 5fe0a2a is linked, but the issue is still open. ([issue 29](https://github.com/PurdueRM/control-base/issues/29))
- **How could PID values be tuned live over the UART debugger, e.g. by sending "chassis_pid_kp=1.44"?** Suggested, not confirmed: register a UART receive callback modelled on src/devices/src/jetson_orin.c, decode the text there and assign the value to the motor handle. Usage of the UART layer is explained at the top of src/bsp/src/bsp_uart.c. ([issue 36](https://github.com/PurdueRM/control-base/issues/36))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
