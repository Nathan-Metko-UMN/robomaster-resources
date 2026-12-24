# RoboMaster_Infantry: dual-board infantry firmware, MechaX (Chongqing University), 2023

<!-- source: https://github.com/WRtidE/RoboMaster_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: MechaX (Chongqing University) 2023 infantry firmware for two STM32F407 boards linked by CAN, with FreeRTOS, PID motor control and separate RMUC and RMUL versions. -->

STM32F407 firmware for infantry robot No. 5 of team MechaX, Chongqing University. Chassis and gimbal boards sync over CAN. FreeRTOS tasks run cascaded position, speed and torque PID. Separate versions exist for the 2023 University Championship (RMUC) and University League (RMUL). Embedded control only.

[Repository](https://github.com/WRtidE/RoboMaster_Infantry) · C · MechaX (Chongqing University) · 2023 · license: not stated · last change 2026-05-14

## What you need

- Main controllers: STM32F407 (Cortex-M4, 168 MHz), one for the chassis and one for the gimbal
- 3508 motors: listed as 4+2 for chassis drive and ammo feed
- 6020 motor: 1, for gimbal yaw
- BMI088 6-axis IMU over SPI
- IST8310 magnetometer over I2C
- RC remote control and receiver
- Keil MDK-ARM 5.x on Windows
- STM32CubeMX, only to change the hardware configuration
- ST-Link or J-Link debugger

## Build and run

1. Pick the season folder: one top-level folder is for RMUC 2023 (two firmware folders), the other for RMUL 2023 (three firmware folders).
2. Open the board's `.uvprojx` file in Keil uVision.
3. Select the STM32F407xx target and press F7 to build. The README says the `.hex` file is written under `MDK-ARM/`.
4. Connect an ST-Link or J-Link and press F8 in Keil to flash. Repeat for each remaining board.
5. Check that the CAN IDs in the code match the IDs set on your ESCs.
6. Run `keilkilll.bat` to delete intermediate build files (the file name is spelled this way in the README).

## Where things are

| Path | What is there |
|---|---|
| `chassis_board_c/` | Chassis board firmware, inside the RMUC 2023 folder |
| `gimbal_board_c/` | Gimbal board firmware, inside the RMUC 2023 folder |
| `chassis_board_a/` | Chassis board firmware, inside the RMUL 2023 folder; its two sibling folders with Chinese names hold gimbal and friction wheel firmware |
| `chassis_board_c/Core/Src/StartTask02.c` | Remote control task |
| `chassis_board_c/Core/Src/StartTask03.c` | Speed PID for the four 3508 chassis motors |
| `chassis_board_c/Core/Src/StartTask04.c` | 6020 gimbal yaw angle control and gimbal following |
| `chassis_board_c/Core/Src/StartTask05.c` | Shooter task: friction wheels, ammo feed and yaw compensation |
| `chassis_board_c/User/PotocaLayer/` | CAN communication protocol layer (folder name spelled this way) |
| `chassis_board_c/User/AlgorithmLayer/` | PID and filters |
| `gimbal_board_c/User/BMI088driver.c` | IMU driver; `BMI088Middleware.c` and `ist8310driver.c` are beside it |
| `gimbal_board_c/User/pid_imu.c` | PID control based on IMU attitude |

## Good to know

- This note is based on the README and the top-level file list. The source code was not checked, and the inner paths come from the README's own folder tree.
- README PID values: chassis 3508 Kp 30, Ki 0.5, Kd 10, output limit +/-16384; gimbal 6020 Kp 60, Ki 10, Kd 5, output limit +/-30000. The README says to retune for a different robot.
- Source files use GBK encoding. Set your editor to GBK, or Chinese comments will be unreadable.
- The README lists chassis power limiting with buffer energy monitoring, and barrel heat monitoring with fire rate limiting. The heat logic must be adapted to the referee system rules in force.
- The README's motor table lists no pitch motor and does not name separate friction wheel motors. It assigns the 3508s to chassis drive and ammo feed (4+2), so check the code before wiring.
- The README does not state the wheel type, wiring, a CAN ID table, or any measured performance, and it does not mention auto-aim.
- No license file is listed. The README describes the code as internal team firmware, for study and reference only. Ask the authors before reusing it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
