# DragoPass 2026 gimbal and auto-aim training template for RoboMaster C board

<!-- source: https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim -->
<!-- section: embedded/tutorials -->
<!-- about: DragoPass 2026 training template in C for the RoboMaster C board, where trainees complete dual-loop PID gimbal control, USB communication and auto-aim trajectory solving. -->

Exercise template from the DragoPass embedded control (EC) group, 2026 season. Trainees fill in gimbal motor control, USB communication with an onboard computer, and trajectory solving on top of the SEML library. It is a starting point, not finished robot firmware.

[Repository](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim) · C · DragoPass (The Chinese University of Hong Kong, Shenzhen) · 2026 · license: not stated · last change 2025-09-29

## What you need

- RoboMaster Development Board Type C (project file `RobomasterBoardTypeC.ioc`)
- DJI motors for yaw and pitch (models not stated)
- Onboard computer that sends target positions over USB CDC
- Keil MDK-ARM, implied by the `MDK-ARM/` folder (version not stated)
- STM32CubeMX to edit the `.ioc` file (version not stated)
- SEML library, listed as a folder in the repository

## Build and run

1. Clone the repository. A `.gitmodules` file is present, so check whether any submodules need to be fetched.
2. Keep all of your changes inside `SEML/`, as the README requires.
3. Follow the program structure: each process has an Init function that runs once at startup and a Task function that runs in a loop, as the README describes for `main.c`.
4. Gimbal task: initialize the motors and an angle loop plus a speed loop PID for both yaw and pitch, then read the target angles, run both loops and send motor current.
5. USB task: define the `SendPacket` and `ReceivePacket` structs, check the header and CRC on received data, and add a CRC before sending.
6. Auto-aim task: pass IMU data and the target position to your trajectory solver, then publish the desired gimbal angles as global messages.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/blob/main/README.md) | Assignment rules, task flow and SEML interface examples, mostly in Chinese |
| [`SEML/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/SEML) | Library and the only folder trainees should edit; the README names `Robo_Gimbal.c`, `Robo_AA.c`, `Robo_USB.c` and `Dji_Motor.c` as the files to work on |
| [`Src/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/Src) | Source folder at the top level, next to `Inc/` |
| [`Inc/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/Inc) | Header folder at the top level |
| [`MDK-ARM/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/MDK-ARM) | Keil project folder |
| [`RobomasterBoardTypeC.ioc`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/blob/main/RobomasterBoardTypeC.ioc) | CubeMX configuration for the C board |
| [`Drivers/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/Drivers) | Driver code |
| [`Middlewares/`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/tree/main/Middlewares) | Third-party middleware |
| [`.gitmodules`](https://github.com/LareinaWeii/26-orin-Gimbal-AutoAim/blob/main/.gitmodules) | Git submodule configuration |

## Good to know

- The trajectory solver, USB packet structs and control code are left for the trainee to modify, add or complete. Trainees may also build their own framework.
- Tasks exchange data by string tag: `Robo_Push_Message_Cmd("power", power)` writes a value and `Robo_Get_Message_Cmd("power", power)` reads it from any file.
- `Motor_Send_Data` takes current in mA. The README declares its data argument as `float *` but its example passes the number 10000 directly, so check the source before copying it.
- Gimbal attitude comes from the `AHRS` struct in `AHRS.h`, for example `AHRS.euler_angle.yaw`. It also holds acceleration, angular rate, magnetometer data and a quaternion.
- Helpers include `get_CRC16_check_sum` (example initial value `0xffff`), RMS and moving-average filters, and matrix and vector math. A Kalman filter is not packaged.
- The README gives no build or flash steps, wiring, motor IDs, PID gains, packet layout or test results.
- The README text says there are six processes but names only three: gimbal, USB and AA (auto-aim).
- No license is stated. The assignment allows collaboration, online sources and generative AI, but requires the origin to be cited in code comments.
- The repository was created and last changed on 2025-09-29, so it shows no later development.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
