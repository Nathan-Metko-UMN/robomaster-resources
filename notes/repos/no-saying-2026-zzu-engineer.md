# 2026_zzu_engineer: STM32H723 engineer robot firmware, Zhongzhou Zhulong, 2026

<!-- source: https://github.com/no-saying/2026_zzu_engineer -->
<!-- section: embedded/robot-code -->
<!-- about: FreeRTOS firmware for Zhongzhou Zhulong's 2026 engineer robot: three STM32H723 projects with claw control, chassis power limiting and a vision timing buffer. -->

Embedded control firmware for the RoboMaster 2026 engineer robot of team Zhongzhou Zhulong (Zhengzhou University). It holds three separate STM32H723 projects: chassis, remote receiver and gimbal communication. The README does not say how well it was tested.

[Repository](https://github.com/no-saying/2026_zzu_engineer) · C · WGSPARK (Zhengzhou University) · 2026 · license: not stated · last change 2026-05-24 · **[Code tour](../code-tours/no-saying-2026-zzu-engineer.md)**

## What you need

- Main controller with STM32H723VGTx (ARM Cortex-M7); three projects, one per board
- FreeRTOS and STM32H7xx HAL / CMSIS
- BMI088 IMU
- DT7 remote control receiver
- Supported motors: DJI M3508/M2006, DM, GO, HT04, LK9025, servos, steppers
- Mecanum wheel chassis, supercapacitor and RoboMaster referee system
- Build tools: mingw32 make and `arm-none-eabi-gcc` (no versions given)
- STM32CubeMX for peripheral setup, VSCode for editing, Ozone for debugging

## Build and run

1. Install mingw32 and the `arm-none-eabi-gcc` toolchain. For detailed setup the README points to Hunan University's docs at gitee.com/hnuyuelurm/basic_framework.
2. In `robot_def.h` of each project, define exactly one board type: `ONE_BOARD`, `CHASSIS_BOARD` (lower board) or `GIMBAL_BOARD` (upper board). Conflicting definitions stop the build with an error.
3. Check CAN bus ID assignments and UART port mapping against your wiring for each board.
4. Build each project separately, for example `cd gongcheng_new_chassis` then `make`. Repeat in `gongcheng_new_receive_remote` and `gongcheng_new_send_3`.
5. Take the output from each project's `build/` folder: `Basic_Framework_MC02.elf` for debugging, `.hex` or `.bin` for flashing, `.map` for memory layout.
6. Flash each image to its matching board. All three projects use the same output file name, so keep them apart. The README gives no flash command.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/no-saying/2026_zzu_engineer/blob/master/README.md) | Overview in Chinese: structure, module list, build steps and changes from the base framework |
| [`gongcheng_new_chassis/`](https://github.com/no-saying/2026_zzu_engineer/tree/master/gongcheng_new_chassis) | `ONE_BOARD` project (one board controls the whole robot), focused on the chassis: mecanum wheel kinematics, power limit, supercapacitor management |
| [`gongcheng_new_receive_remote/`](https://github.com/no-saying/2026_zzu_engineer/tree/master/gongcheng_new_receive_remote) | `ONE_BOARD` project (one board controls the whole robot), focused on remote control input and command distribution, adapted to the engineer's operator panel |
| [`gongcheng_new_send_3/`](https://github.com/no-saying/2026_zzu_engineer/tree/master/gongcheng_new_send_3) | `GIMBAL_BOARD` project (upper board in two-board mode): gimbal control, IMU attitude, CAN link between boards, vision link to the onboard computer |
| `gongcheng_new_chassis/LICENSE` | License file the README refers to; its terms were not checked for this note |

## Good to know

- Based on Hunan University's `basic_framework` and Nanchang Hangkong University's STM32H723 port, `basic_framework_mc02` (gitee.com/LitzJ/basic_framework_mc02). Compare with those before choosing this one as a base.
- Three layers: BSP, Module and Application. The applications (`robot_cmd`, `chassis`, `gimbal`, `shoot`) exchange data through a publish-subscribe `message_center`, carried over CAN between boards in two-board mode.
- The added `buffer` module keeps 0 to 20 cycles of past values, to correct the phase offset between control and vision data that carry no timestamps.
- Chassis power limiting adjusts motor output from referee system data. The README gives no measured results.
- Engineer-specific additions are claw and custom mechanism control (`motor_claw_state`, `motor_custom_state`) and operator panel switches (`motor_remote_ctl_1/2`, `SA`, `SE`).
- The README does not describe an arm, arm kinematics, ore exchange automation or a custom controller. It also has no wiring diagram, CAN ID table or mechanical drawings.
- The README says each `ONE_BOARD` project controls the whole robot, yet two-board mode pairs `gongcheng_new_send_3` with a chassis board. No project is listed as `CHASSIS_BOARD`, and how the three boards work together is not explained.
- GitHub shows no license for the repository. The README refers to LICENSE files inside the projects, so read those before reusing code.
- Created and last changed on 2026-05-24, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
