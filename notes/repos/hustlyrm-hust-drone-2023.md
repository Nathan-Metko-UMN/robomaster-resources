# HUST_Drone_2023: drone gimbal firmware, LangYa (HUST), season 2023

<!-- source: https://github.com/HUSTLYRM/HUST_Drone_2023 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F405 FreeRTOS firmware for LangYa's 2023 two-axis drone gimbal, with Kalman attitude estimation, feedforward, shooter control and referee UI drawing. -->

STM32F405 firmware for the two-axis gimbal and shooter of a RoboMaster drone, by team LangYa of Huazhong University of Science and Technology. It covers gimbal control, attitude estimation, shooting and operator UI drawing. The README says PID control meets basic match needs and lists open improvements.

[Repository](https://github.com/HUSTLYRM/HUST_Drone_2023) · C · LANGYA (Huazhong University of Science and Technology) · 2023 · license: not stated · last change 2023-09-19

## What you need

- Main controller: STM32F405RGT6 on the team's own general gimbal board or own B board
- IMU: ICM20602
- Motors: GM6020, M3508, M2006
- ESCs: C610 and C620
- J-Link debugger in SWD mode
- Keil uVision V5.30 (main firmware project)
- STM32CubeMX V6.6.1 (IMU hardware driver part)
- J-Scope (live variable plots)
- FreeRTOS and SEGGER RTT V7.84 (both listed in the source tree)

## Build and run

1. Open the Keil project under `plane__gimbal/` in Keil uVision V5.30. The README does not name the project file.
2. Set the macro that selects the drone model. The README does not say which file holds it; `MYLIB/config.h` is a likely place to look.
3. Set the software pitch and yaw limit angles and the gimbal feedforward parameters for your drone.
4. Build in Keil, then download to the board with a J-Link in SWD mode.
5. Tune the gimbal PID gains separately for IMU feedback mode and motor angle feedback mode.
6. Tune the friction wheel and feeder wheel PID gains. J-Scope is the listed plotting tool, and the tree includes `Test.jscope`.
7. Drive it by remote: right stick moves the gimbal; left stick up fires one shot, down fires continuously.

## Where things are

| Path | What is there |
|---|---|
| [`plane__gimbal/`](https://github.com/HUSTLYRM/HUST_Drone_2023/tree/main/plane__gimbal) | All firmware. The README tree calls this folder `plane`; the paths below follow that tree, inside `Gimbal_pitch_motor/` |
| `MYTASK/gimbal_task.c` | Gimbal control task |
| `MYTASK/shoot_task.c` | Shooter task |
| `MYTASK/ActionControl_task.c` | Action control task |
| `MYTASK/InsTask.c` | Attitude estimation task |
| `MYTASK/GraphicsSendTask.c` | Sends graphics for the operator UI; `CharSendTask.c` is the text counterpart |
| `MYLIB/config.h` | Configuration header |
| `MYLIB/QuaternionEKF.c` | Quaternion extended Kalman filter; see also `kalman_filter.c` and `ins.c` |
| `MYLIB/FeedForward.c` | Feedforward code |
| `MYLIB/friction.c` | Friction wheel code |
| `MYLIB/Referee.c` | Referee system code, with `bsp_referee.c` and `protocol.h` |
| `USER/main.c` | Program entry point |

## Good to know

- The controller boards are the team's own designs, and the README links no schematics or pinout. On another board, expect to change pin and peripheral setup.
- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- Control modes named in the README: motor feedback, IMU feedback, power-loss protection, remote control, keyboard and mouse, and aim assist.
- Known tradeoff: PID gains were tuned to reduce barrel shake at high muzzle speed and fire rate, which slows the pitch axis response.
- Not done yet: SD card logging, broader fault detection and handling, looser coupling between modules, and a control system better suited to aim assist and hitting ground units in flight.
- The README says modules can be moved to other projects by copying the matching .c and .h files and adjusting the API and hardware configuration.
- The README includes a C coding standard: file and function comment templates, naming rules, static scope for file-local functions and variables, and `g_` prefixes for globals.
- The attitude estimation and gimbal controller credit Wang Hongxi of Harbin Engineering University: https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example
- The README gives no PID values, limit angles, wiring, CAN IDs or measured results. The repository was created and last changed on 2023-09-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
