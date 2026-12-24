# Adam embedded framework for RoboMaster Board C, Qilu University of Technology, 2020-2023

<!-- source: https://github.com/sethome2/AdamRobomasterEmbeddedFramework -->
<!-- section: embedded/frameworks -->
<!-- about: Alpha-stage C framework for RoboMaster Board C with gimbal, chassis, IMU, referee system and supercapacitor support, used on all of the Adam team's robot types. -->

C firmware framework for the RoboMaster Development Board C from the Adam team. It trims DJI's board support code and adds gimbal, chassis, IMU, referee system and supercapacitor support. The team ran it on all of its robot types. The last version, 2.1.1 (2022-11-20), is still labelled alpha.

[Repository](https://github.com/sethome2/AdamRobomasterEmbeddedFramework) · C · Adam (Qilu University of Technology) · 2023 · license: MIT (stated in README, no license file) · last change 2022-11-21

## What you need

- RoboMaster Development Board C
- Keil MDK-ARM (project in `MDK-ARM/`)
- STM32CubeMX, to edit the `.ioc` pin and peripheral setup
- STM32 HAL library and FreeRTOS
- Optional: MyActuator X series motors, supported since 1.1.5
- Optional: Benewake lidar, supported since 1.1.5
- Optional: the team's own supercapacitor, supported since 2.0.0

## Build and run

1. The README gives no build or flash steps. The file list points to a Keil project in `MDK-ARM/`.
2. To change pins or peripherals, open `RMc_adam_GeneralRobotSystemCode.ioc` in STM32CubeMX. The README says CubeMX reconfiguration is supported.
3. For a sentry, edit the Keil project: remove `chassis_move.c` and `chassis_move.h`, then add `guard_chassic.c` and `guard_chassic.h` (spelled this way in the README).
4. Start reading at `freeRTOS.c`, where the README says all the logic is implemented. It also names `Softeware` and `Hardware` layers, but no top-level folders have those names.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/blob/master/README.md) | Short description, known problems and changelog from 1.0.0 to 2.1.1, in Chinese |
| [`RMc_adam_GeneralRobotSystemCode.ioc`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/blob/master/RMc_adam_GeneralRobotSystemCode.ioc) | STM32CubeMX configuration for pins and peripherals |
| [`RMc_adam_GeneralRobotSystemCode.pdf`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/blob/master/RMc_adam_GeneralRobotSystemCode.pdf) | PDF with the same name as the CubeMX project; contents not checked |
| [`MDK-ARM/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/MDK-ARM) | Keil project folder |
| [`Applications/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/Applications) | Application code; the changelog places `time.c` (system time) here |
| [`Algorithm/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/Algorithm) | Includes `CRC8_CRC16.c` and `fifo.c`, per the changelog |
| [`Drivers/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/Drivers) | Driver code; the changelog places `Encoder.c` (optical encoder) here |
| [`3rdLib/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/3rdLib) | Third-party libraries, judging by the name |
| [`Src/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/Src) | Source folder; contents not checked |
| [`doc/`](https://github.com/sethome2/AdamRobomasterEmbeddedFramework/tree/master/doc) | Documentation folder; contents not checked |

## Good to know

- License is unclear: the README says MIT, but no license file is listed. The author admits the license headers are missing and says that, strictly, DJI's open-source code should not be used either. Ask before reusing it.
- The author names three weaknesses: messy naming, poorly controlled global variables and macros, and offline detection left unwritten. The 1.1.5 changelog does list offline detection for motors and other devices.
- The README says the serial port code has a structural problem and that everything else should work.
- Referee system parsing and UI drawing arrived in 2.0.0. Drawing text characters was marked as not yet tested.
- The README's closing note calls 1.0.4 probably the last version and plans a team rewrite. Development continued to 2.1.1, and no link to a rewrite is given.
- The releases hold a clean project and the team's engineer match code. The author warns that the match code has many last-minute additions and is hard to read.
- USB virtual serial (CDC) is half duplex. The optical encoder driver does not calculate speed, because it has no common timer.
- IO pin roles, per the changelog: IO6 is a floating input, IO7 is an external interrupt, and IO8 uses the SPI2_CS pin as an on/off output without PWM.
- A button press can switch the team setting. Version 2.1.0 also added laser control, updated IMU calculation and error detection. The README gives no motor IDs, tuning values, toolchain versions or measured performance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
