# Infantry_Client_UI: operator screen UI code, RoboGrinder (Virginia Tech), RMUL NA 2022

<!-- source: https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI -->
<!-- section: embedded/referee-ui -->
<!-- about: STM32F4 FreeRTOS task from Virginia Tech (2022) that draws aim lines, auto-aim state and supercapacitor charge on the infantry and hero operator screen. -->

A FreeRTOS task in C for STM32F4 that draws a custom UI on the operator client for infantry and hero robots. It shows aim lines, auto-aim state, fire mode, ammo cover, supercapacitor charge and chassis mode. It is a set of source files to add to existing firmware, not a full project.

[Repository](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI) · C · RoboGrinder (Virginia Tech) · 2022 · license: not stated · last change 2022-07-08

## What you need

- STM32F4 main controller (exact board not stated)
- Serial port wired to the referee system user port
- MDK-ARM V5 (Keil)
- STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1
- STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1
- CMSIS-RTOS 1.02

## Build and run

1. Add `client_ui_task.c`, `client_ui_task.h` and `client_ui_coordinate_info.h` to your own STM32F4 FreeRTOS project.
2. Edit `UI_SendByte(unsigned char ch)` so it sends through the serial port your board uses for the referee system.
3. Edit `ui_coord_update()`: replace the global variables and state machine values that come from other files of the team's firmware with your own.
4. Define the thread: `osThreadDef(UI, client_ui_task, osPriorityNormal, 0, 512);`
5. Start it: `client_ui_task_handle = osThreadCreate(osThread(UI), NULL);`
6. Calibrate the aim lines for your robot: each line, from top to bottom, matches a target distance. Shift the whole set left or right to correct for camera mounting error.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI/blob/main/readme.md) | Chinese README: software versions, setup, and an explanation of each screen area for infantry and hero |
| [`client_ui_task.c`](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI/blob/main/client_ui_task.c) | UI task, drawing and refresh functions, CRC functions, `ui_coord_update()` and `UI_SendByte()` |
| [`client_ui_task.h`](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI/blob/main/client_ui_task.h) | Structures and macros for the UI, partly from the Shandong University of Technology code |
| [`client_ui_coordinate_info.h`](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI/blob/main/client_ui_coordinate_info.h) | By its name, the screen coordinates of the UI elements; the README does not describe it |
| [`doc/`](https://github.com/RoboGrinder-at-Virginia-Tech/Infantry_Client_UI/tree/main/doc) | Folder whose contents are not described in the README |
| PDF in the top folder | Referee system serial protocol appendix V1.3 (Chinese file name) |

## Good to know

- The drawing and CRC functions come from Shandong University of Technology (Qiqi team) forum code based on the 2020 serial protocol V1.1. This version fixes that code's failure to draw text and float values.
- The refresh functions read the current robot ID from the referee system user serial port and work out the matching operator client ID, so the ID is set automatically.
- Static graphics such as aim lines are always sent as 'add' operations. Changing items such as supercapacitor voltage are mainly sent as 'change', plus an 'add' at 1 Hz.
- The repeated 'add' restores the UI if the operator client or event server restarts after the robot powers on. As a side effect, the operator cannot clear the UI, only hide it.
- Aiming: fit a large armor plate between the two funnel lines, or match a small armor plate to the horizontal line. On the hero, a purple circle left of center aims the side 17 mm barrel.
- Top left shows auto-aim mode, fire mode, ammo cover, target distance (DS, 0 means no target) and muzzle speed limit (PL). For auto-aim, the blue box is the operator's choice and the white box is the mode reported by the mini PC.
- Top right shows supercapacitor voltage and percentage, normal or boost chassis mode, and gimbal follow or spinning. Code to show the supercapacitor in the screen center, which the authors recommend, is commented out.
- The code dates from July 2022 and includes protocol V1.3. Check message formats and ID rules against the current referee protocol before use.
- No license is stated, there is no English documentation, and no project file is listed. The README gives no test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
