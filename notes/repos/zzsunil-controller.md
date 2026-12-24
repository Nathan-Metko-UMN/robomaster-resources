# GKD RM2023 infantry: C board firmware (2023 season)

<!-- source: https://github.com/zzSunil/controller -->
<!-- section: embedded/robot-code -->
<!-- about: GKD's 2023 infantry firmware for the DJI C board, based on DJI's standard robot code, with FreeRTOS, CMake and Make builds, and notes on gimbal and chassis control. -->

Embedded control firmware for the 2023 infantry robot of team GKD (University of Chinese Academy of Sciences). It extends DJI's standard robot code and runs chassis, gimbal, shooter, referee link and vision input on one DJI C board. Supercapacitor support is only planned.

[Repository](https://github.com/zzSunil/controller) · C · GKD (University of Chinese Academy of Sciences) · 2023 · license: not stated · last change 2023-12-01

## What you need

- DJI C board (STM32F407IGHx)
- 4 M3508 motors for the chassis on CAN1
- 2 GM6020 motors for gimbal yaw and pitch on CAN2
- 1 M2006 motor for the feeder wheel on CAN2
- 2 M3508 motors for the friction wheels
- Remote control receiver on USART3; referee system on USART6 (board label UART1)
- NX onboard computer for auto-aim, connected over CAN2
- STM32CubeMX 6.4.0 and STM32CubeF4 firmware package V1.26.0
- FreeRTOS; CMake or Make on macOS or Linux

## Build and run

1. Choose the robot variant with the conditional-compile macro in `struct_typedef.h`. The README names two variants, translated literally as "ring" and "Zhang" infantry.
2. CMake build from the repository root: `mkdir build && cd build`, then `cmake ..`, then `make -j8`. A `build/` folder is already in the repository, so if `mkdir` fails, run `cd build` on its own.
3. Or build with the Makefile from the repository root: `make -j`.
4. If you regenerate `CMakeLists.txt`, turn hardware floating point on again and add the libraries and source files back.
5. Flash the board: the README gives no steps. The root has `flash.sh`, `dap_link.cfg` and `stlink.cfg`; read the script before you run it.
6. Select the mode with the right switch: up is spinning, middle is normal driving, down is vision control. The README lists this for the "ring" variant, dated 2022-01-19.
7. Drive with the right stick or WASD and aim with the left stick or mouse. R toggles spinning, Shift holds it, F toggles friction wheels, G toggles the ammo cover, B switches single and continuous fire.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zzSunil/controller/blob/master/README.md) | Chinese notes: port use, change log, task call order, control modes, key bindings |
| [`application/`](https://github.com/zzSunil/controller/tree/master/application) | Probably the robot tasks (chassis, gimbal, shooter), as in DJI's standard code; contents not listed |
| [`components/`](https://github.com/zzSunil/controller/tree/master/components) | Probably shared algorithms and support code; contents not listed |
| [`bsp/`](https://github.com/zzSunil/controller/tree/master/bsp) | Board support code, judging by the name |
| [`standard_robot.ioc`](https://github.com/zzSunil/controller/blob/master/standard_robot.ioc) | CubeMX project with pin and peripheral setup |
| [`CMakeLists.txt`](https://github.com/zzSunil/controller/blob/master/CMakeLists.txt) | CMake build |
| [`CMakeLists_template.txt`](https://github.com/zzSunil/controller/blob/master/CMakeLists_template.txt) | Template for the CMake build file |
| [`Makefile`](https://github.com/zzSunil/controller/blob/master/Makefile) | Make build |
| [`MDK-ARM/`](https://github.com/zzSunil/controller/tree/master/MDK-ARM) | Keil project folder |
| [`flash.sh`](https://github.com/zzSunil/controller/blob/master/flash.sh) | Flashing script, not explained in the README |
| [`dap_link.cfg`](https://github.com/zzSunil/controller/blob/master/dap_link.cfg) | Debugger configuration for DAPLink |
| [`stlink.cfg`](https://github.com/zzSunil/controller/blob/master/stlink.cfg) | Debugger configuration for ST-Link |

## Good to know

- The gimbal and chassis tasks share one sequence: handle mode changes, update feedback, set targets, run the PID loops. Behavior mode (what the robot does) is separate from motor mode (which control loop is used). The shooter loop is listed as a step of the gimbal task.
- Each gimbal axis has three PIDs: absolute angle (gyro), relative angle (encoder) and angular rate. The rate PID always runs together with one of the two angle PIDs.
- The README warns not to combine `CHASSIS_INFANTRY_FOLLOW_GIMBAL_YAW` with `GIMBAL_RELATIVE_ANGLE`. The listed switch modes use a chassis that does not follow the gimbal, with gyro-based gimbal control.
- In vision mode the NX sends stick values to the C board, which become gimbal angle increments. The message format is not described in the README.
- The README is unclear on friction wheel control: it lists the two M3508 motors on CAN2, then says they are driven by PWM. Check the code before wiring. PWM0 drives the ammo cover.
- The July 2023 port to macOS and Linux fixed header case, replaced the DSP `.lib` with source, added `libahrs.a` for the closed-source AHRS library and converted files to UTF-8.
- `UI.c/.h` (operator interface) and `KF.c/.h` (Kalman filter) were marked redundant in July 2023, with no decision yet on keeping them.
- For movement, keyboard input overrides the remote control until no keyboard signal arrives for a while. For aiming, mouse and remote control have equal priority.
- The README gives no PID gains, tuning steps or test results. No license is stated. The last change was on 2023-12-01. Older development history is in the original branch.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
