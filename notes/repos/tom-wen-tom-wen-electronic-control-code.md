# Tom-wen electronic control code: STM32H723 layered framework and robot firmware collection

<!-- source: https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code -->
<!-- section: embedded/robot-code -->
<!-- about: Layered STM32H723 control framework in C with FreeRTOS and per-robot compile switches, plus older infantry, sentry, radar station and motor test projects. -->

Embedded control firmware collected by Tom-wen over several years: a reusable five-layer C framework, shipped as code for an engineer robot with a swing-arm chassis, plus older infantry, sentry and radar station projects and motor tests. No team or season is named.

[Repository](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code) · C · license: not stated · last change 2026-09-21

## What you need

- Framework board: STM32H723VGT6 (Cortex-M7)
- Older projects: STM32H7, STM32F4 or STM32F103ZE, depending on folder
- Framework build: CMake 3.22 or newer, Ninja, `arm-none-eabi-gcc`
- Older projects: Keil MDK-ARM and STM32CubeMX
- J-Link or ST-Link debugger; the supplied flash script is for J-Link
- FreeRTOS with the CMSIS-RTOS v2 interface
- Motor drivers: DJI 3508, 6020, 2006, 4310; also Damiao (DM), FT, GQ and RS
- IMU: BMI088 over SPI, or Damiao DM_IMU
- Remote: DT7 (DBUS), FlySky (FS), i6X or VT03 video link remote

## Build and run

1. Open `RM_ITL_Basic_Framework`, the folder the author recommends for new projects.
2. In `config.h`, next to `CMakeLists.txt`, enable the macros for your board, chassis, gimbal, shooter, remote and PID type, e.g. `COMPILE_MECANUM_CHASSIS`, `COMPILE_GIMBAL`, `DJI_REMOTE`, `PRE_PID`.
3. If you change the chip or project name, run `chmod +x update_config.sh && ./update_config.sh` to sync the VS Code files and `flash.jlink`.
4. Configure with `cmake --preset Debug`. Release, RelWithDebInfo and MinSizeRel presets also exist.
5. Build with `cmake --build build/Debug`.
6. Flash with `JLink -CommanderScript flash.jlink`, or use VS Code with Cortex-Debug.
7. To change peripherals, edit `RM_ITL_Engineering_robot.ioc` in STM32CubeMX and regenerate the code.

## Where things are

| Path | What is there |
|---|---|
| `RM_ITL_Basic_Framework/README.md` | Framework guide with full code examples; read first |
| `RM_ITL_Basic_Framework/config.h` | Macros that select which robot code is compiled |
| `RM_ITL_Basic_Framework/app/Init/Init.c` | Registers every motor instance according to the macros; entry point to the structure |
| `RM_ITL_Basic_Framework/app/` | Tasks: chassis, gimbal, shoot, arm, ins, referee, ui, lerobot (arm joint recording and teleoperation) |
| `RM_ITL_Basic_Framework/modules/Motor/` | Motor drivers behind the shared `MotorInstance` type |
| `RM_ITL_Basic_Framework/device/` | PID, adaptive, MPC, sliding mode, LQR, EKF, power and barrel heat control; adaptive and MPC include derivation documents |
| `RM_ITL_Basic_Framework/bsp/` | Board drivers: FDCAN, SPI, USART, USB, PWM, timing, LED, buzzer |
| [`RM_ITL/`](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code/tree/main/RM_ITL) | Earlier stage of the framework: infantry code and design notes, CMake |
| [`RM_ITL_Old_Infantry/`](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code/tree/main/RM_ITL_Old_Infantry) | Older STM32H7 infantry code for DT7 and i6X remotes, including a lift mechanism, Keil |
| [`RM_ITL_Infantry_chaodianban/`](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code/tree/main/RM_ITL_Infantry_chaodianban) | STM32F4 code related to the infantry and hero supercapacitor board, Keil |
| [`ITL_Sentry_auto(1)/`](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code/tree/main/ITL_Sentry_auto%281%29) | Fully automatic sentry, STM32F4, Keil |
| [`new_radar/`](https://github.com/Tom-wen/TOM_WEN_Electronic_Control_Code/tree/main/new_radar) | Radar station tripod control and serial link to the onboard computer, STM32F4, Keil; see also `radar/` |

## Good to know

- Lower layers never include higher ones. Modules register callbacks with the board layer, for example `bsp_can1_set_callback(dm_motor_can_callback)`, and the CAN interrupt calls them.
- All motors are driven through one `motor_control` function pointer. Changing motor type or control mode means editing the `CreateMotor` registration, not each task.
- Switches cover swerve, mecanum, hero, swing-arm and target vehicle chassis, plus infantry, hero, swing-arm, sentry and drone gimbals. The README names only the swing-arm engineer (this framework) and infantry (`RM_ITL`) as real-robot code.
- The sentry yaw auto-aim controller uses LQR with an extended state observer and comes with a MATLAB tuning script, `yaw_auto_lqr_tune.m`.
- Power control includes recursive least squares (RLS) parameter identification. The README gives no measured results for it or for any other controller.
- All CMake build types are set to `-O0 -g3` for debugging, so the Release preset is not optimized unless you change this.
- The README gives no wiring diagram, CAN ID table or matching mechanical design. Expect to work out motor IDs and pin assignments from the code and the `.ioc` file.
- No license is stated, so reuse terms are unclear. Ask the author before reusing the code.
- Other folders: `nailong/` (STM32H7 robot, DT7 and i6X versions), `MotorM15_test/`, `GQ_Motor_test/` and `huawu+OK/` (STM32F103ZE line-following car). Before pushing Keil projects, run `keilkilll.bat` to remove build files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
