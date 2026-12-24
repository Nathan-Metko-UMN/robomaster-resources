# OmniInfantry: dual-board infantry firmware for DJI C boards (team and season not stated)

<!-- source: https://github.com/X0create/OmniInfantry -->
<!-- section: embedded/robot-code -->
<!-- about: Dual STM32F407 infantry firmware with FreeRTOS, a CAN link between boards, RLS power limiting, Damiao gimbal control and referee system UI. -->

C firmware for a RoboMaster infantry robot using two STM32F407 boards, one for the chassis and one for the gimbal, that exchange commands and state over CAN. The author's team and the robot's test status are not stated.

[Repository](https://github.com/X0create/OmniInfantry) · C · license: not stated · last change 2026-09-06

## What you need

- 2x DJI RoboMaster C board (STM32F407IGHx)
- 4x M3508 chassis motors
- Damiao (DM) gimbal motors driven in MIT mode; models not stated
- BMI088 IMU (driver included)
- Keil MDK-ARM V5 (V5.38a)
- ARM Compiler V5.06u7
- `arm_cortexM4lf_math.lib` (DSP library with FPU support)
- FreeRTOS and STM32 HAL
- J-Link is optional; its DLL is not included

## Build and run

1. Open `Chassis/MDK-ARM/HAL_Template.uvprojx` in Keil for the chassis board.
2. Open `Gimbal/MDK-ARM/HAL_Template.uvprojx` separately for the gimbal board.
3. Check that each project uses ARM Compiler V5.06u7 and links `arm_cortexM4lf_math.lib`.
4. Build each project in the Keil GUI or with the Keil Assistant extension for VSCode. The output is `MDK-ARM/HAL_Template/HAL_Template.hex` inside each board's folder.
5. If you use a J-Link and Keil's bundled driver is too old, download `JLinkARM.dll` from SEGGER and copy it to `Keil\ARM\Segger\`.
6. To clear Keil intermediate build files, run `keilkill.bat` from the repository root.

## Where things are

| Path | What is there |
|---|---|
| `Chassis/CLAUDE.md` | Architecture notes for the chassis board |
| `Chassis/Application/Tasks/` | FreeRTOS control and communication tasks, plus `config.h` |
| `Chassis/Application/API/` | Pure algorithms: quaternion EKF and trajectory solver |
| `Chassis/Components/Algorithm/` | CRC, Kalman, low-pass filter, ramp, quaternion, RLS and fast math |
| `Chassis/Components/Controller/` | PID and SMC controllers |
| `Chassis/Components/Device/` | BMI088, motor, remote control, referee system and UI code |
| `Chassis/Bsp/` | Board support layer, the only layer meant to call HAL directly |
| `Chassis/HAL_Template.ioc` | CubeMX project file for the chassis board |
| [`Gimbal/`](https://github.com/X0create/OmniInfantry/tree/master/Gimbal) | Gimbal firmware with the same layer structure: motor control, attitude, vision solving and trajectory compensation |
| [`Docs/`](https://github.com/X0create/OmniInfantry/tree/master/Docs) | Quaternion derivation, template project README and an annotated version of Mode_Com |

## Good to know

- Wheel type is unclear: the project is described as an omni wheel infantry, but the chassis board is listed as using mecanum inverse kinematics. Check the kinematics code against your wheel layout before driving.
- The chassis board also runs the feeder wheel, friction wheels and referee system UI. The gimbal board handles Damiao motor control, IMU attitude, vision solving and trajectory compensation.
- Chassis power limiting uses RLS. The README gives no tuning values or measured results.
- Calls may only go down through the layers, and HAL calls are allowed only in `Bsp/`. This should help when moving the code to another board.
- There is no command-line build. The README gives no flashing steps, wiring, CAN IDs, motor directions or tuning guide, so look for these in the source.
- The referee system UI was generated with RM UI Designer (Dynamic Edition) and is compiled only for the chassis board. After regenerating it, overwrite the `ui*` files in `Chassis/Components/Device/Inc/` and `Src/`; do not create a second copy.
- The README names no onboard computer, camera or auto-aim program, and does not describe the vision data protocol.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- The repository was created on 2026-09-05 and last changed on 2026-09-06. It had 0 stars when indexed, and the README does not mention testing or competition use.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
