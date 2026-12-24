# COD EC HAL Template: README for an STM32F407 C-board firmware template (2023)

<!-- source: https://github.com/ZBYQAQ/2023-USTL-ZBY -->
<!-- section: embedded/frameworks -->
<!-- about: README for a HAL firmware template on the RoboMaster Type C board, with setup fixes, USB vision link, trajectory solver and referee system notes. -->

Three-page README for a HAL firmware template on the RoboMaster Type C board, covering IMU, onboard computer link, ballistics and referee system. The copy sits in a 2023 University of Science and Technology Liaoning repo for a spinach harvester. It targets serial protocol V1.4, so check newer versions.

[Chinese PDF](https://raw.githubusercontent.com/ZBYQAQ/2023-USTL-ZBY/main/README.pdf) · [Repo](https://github.com/ZBYQAQ/2023-USTL-ZBY) · 3 pages · COD, University of Science and Technology Liaoning · 2023

## Key points

- Toolchain: Keil V5.38a with Arm Compiler V5.06u7 and VS Code on Windows 11, for the Type C board (STM32F407IGHx). Code is split into Application (API, Tasks), BSP and Components (Algorithm, Controller, Device).
- Attitude estimation is based on the inertial attitude project (Quaternion) from Harbin Engineering University's RoboMaster team. It needs the X-CUBE-ALGOBUILD DSP Library 1.3.0 enabled in STM32CubeMX.
- DSP library trap: CubeMX links arm_cortexM4l_math.lib by default. Swap it for arm_cortexM4lf_math.lib, the version that supports the floating-point unit.
- Heap trap: the default heap is only 0x0200 bytes, so malloc fails when the extended Kalman filter initializes. Raise Minimum Heap Size in the CubeMX Linker Settings.
- The onboard computer connects over Micro-USB (virtual serial port) with packets matching rm_serial_driver. Receiving is hooked into CDC_Receive_FS; sending should run in an RTOS task at 500 Hz.
- The trajectory solver runs at 500 Hz in Vision_Task.c and outputs the desired gimbal attitude. You must measure the camera's vertical and forward offsets from the yaw axis (m) and estimate the communication plus firing delay (s).
- Armor plate selection uses a yaw threshold and a threshold offset, both in rad. If the board is mounted differently on the gimbal, change the IMU macros in config.h; no change is needed if gimbal control already works.
- Referee system data uses UART DMA: double-buffer circular mode to receive, single-buffer normal mode to send. Referee_info.c decodes protocol V1.4 plus its supplement, and ui.c encodes custom client UI drawing frames.
- Layering rules for contributors: only the BSP layer may call STM32 HAL functions directly, API files must not define variables, and calls must not skip layers. Google C++ style is suggested.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Toolchain, folder layout, IMU module and DSP library setup |
| 2 | Heap size fix, onboard computer USB link, trajectory solver parameters |
| 3 | Referee system UART DMA, custom UI, layering and contribution rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
