# dji-dev: RoboMaster C-board firmware, bootloader and motor tester (snapshot 2026-12-06)

<!-- source: https://github.com/Junglece/dji-dev -->
<!-- section: embedded/robot-code -->
<!-- about: Keil C firmware for the RoboMaster C-board: serial bootloader, starter app, gimbal and chassis apps for two omni-wheel infantry, a motor tester and a Python tuning tool. -->

C firmware for the RoboMaster C-board (STM32F407IGH6): a serial bootloader, a starter app, gimbal and chassis apps for a generic and a folding omni-wheel infantry, and a motor tester. A Python PC tool handles updates and tuning. Basic gimbal and chassis control has run on hardware; full-robot tests are open. Team not stated.

[Repository](https://github.com/Junglece/dji-dev) · C · license: not stated · last change 2026-12-06

## What you need

- RoboMaster C-board (STM32F407IGH6); the generic gimbal and chassis talk over CAN, one app per board
- Generic infantry gimbal: GM6020 motors on yaw and pitch, driven in voltage mode
- Folding infantry gimbal: yaw motor plus two Damiao 4340 motors
- Four omni wheels on the chassis, wheel motors on CAN2
- J-Link (SWD) for the first flash
- 3.3 V USB-TTL adapter for USART1 (TX PA9, RX PB7, 921600 baud, 8N1)
- Keil MDK, ARM Compiler 5.06 update 6, STM32F4 device pack
- Python with pyserial, psutil, PySide6-Essentials, pyqtgraph, numpy

## Build and run

1. Open `firmware/bootloader/MDK-ARM/RM_F407_Bootloader.uvprojx` in Keil and build. CubeMX is not needed unless you change peripherals.
2. Connect J-Link SWDIO, SWCLK, GND and VTref (NRST advised), power the board separately, and flash the bootloader HEX at `0x08000000`.
3. Build one app project, for example `firmware/generic_omni_infantry_gimbal/MDK-ARM/RM_F407_Generic_Omni_Infantry_Gimbal.uvprojx`. The build calls `make_bin.cmd` to export a BIN.
4. Flash the app HEX over SWD with Erase Sectors selected so the bootloader stays, then do a hardware reset. The app starts at `0x08020000`.
5. Or update over serial: install the Python dependencies per `host_tool/README.md`, run `host_tool/run_gui.cmd`, pick the C-board and COM port, and send the app BIN from the OTA page.
6. With the app running, load the variable list in the PC tool to read values and tune in RAM. Copy final values into the Service source files, because a reset restores the defaults.
7. If an app hangs, hold the user key (PA0) while resetting or powering on to force the bootloader. A slow yellow blink means it is waiting for an update.

## Where things are

| Path | What is there |
|---|---|
| `docs/README.md` | Architecture, task table, file duties and where parameters live |
| `docs/protocol/README.md` | PC tool messages and robot CAN data formats |
| `firmware/bootloader/` | Bare-metal bootloader: serial update, image check, jump to app |
| `firmware/app/` | Starter app for new projects; creates no motion motors by default |
| `firmware/generic_omni_infantry_gimbal/User/README.md` | Code map of the generic infantry gimbal app |
| `firmware/generic_omni_infantry_chassis/` | Four-omni-wheel chassis control with a group power limit |
| `firmware/folding_omni_infantry_gimbal/` | Folding infantry gimbal: yaw, two Damiao 4340 motors, separate position interface |
| `firmware/folding_omni_infantry_chassis/` | Folding infantry chassis, reusing the generic chassis logic |
| `firmware/motor_test/README.md` | Motor tester guide and protocol; its web page is `firmware/motor_test/web/index.html` |
| `host_tool/README.md` | Setup and use of the Python GUI and command-line tool |
| [`shared/`](https://github.com/Junglece/dji-dev/tree/main/shared) | PC protocol, encoding and bootloader handover constants |
| [`AGENTS.md`](https://github.com/Junglece/dji-dev/blob/main/AGENTS.md) | Entry point for AI coding agents, paired with the project skill in `skills/` |

## Good to know

- Still to be verified on hardware, per the README: current generic gimbal parameters, intermittent CAN1 dropouts, the match UI and full-robot integration.
- Auto-aim: the gimbal sends yaw, pitch and validity to the vision computer and takes absolute angle targets, returning to remote control when a target is invalid or stale. Bench-checked only; tracking with a real camera is untested.
- Control runs at 1 kHz under FreeRTOS. Both yaw loops use IMU feedback; both pitch loops use motor encoder feedback. The README warns not to swap them.
- Pitch gravity feedforward exists but is off by default. The shooter control module and its stop protection are built into the generic gimbal app.
- Flash layout: bootloader 48 KB at `0x08000000`, app 896 KB at `0x08020000`. Never write an app BIN to `0x08000000`. No app version runs without the bootloader.
- The motor tester drives up to 8 DJI motors on CAN2, with tuning in RAM from its own serial web page.
- Serial updates are checked with CRC32 only, with no signature or authentication. Stopping telemetry does not stop the motors.
- No license is stated for the project's own code. ST HAL, CMSIS and FreeRTOS keep their own licenses; see `THIRD_PARTY_NOTICES.md`. Ask the author before reusing code.
- No prebuilt firmware or EXE is provided. A wireless interface is reserved, but its ESP32 firmware is not included. The README does not name the wheel motor model.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
