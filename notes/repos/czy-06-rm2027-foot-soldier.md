# RM2027_Foot_Soldier: 2027 infantry firmware for two STM32F407 C boards (team not stated)

<!-- source: https://github.com/CZY-06/RM2027_Foot_Soldier -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32F407 firmware for a 2027 infantry robot: four-wheel M3508 chassis, folding DM-J4310 gimbal, friction wheels and M2006 feeder, with PlatformIO build and DAP flashing tools. -->

Embedded control firmware for a RoboMaster 2027 infantry robot with a four-wheel chassis, folding gimbal and friction-wheel shooter, split across two C boards. The author reports the full robot ran on the build made before the latest code cleanup; retest and tuning are under way. A separate DM-MC02 project is only a chassis framework.

[Repository](https://github.com/CZY-06/RM2027_Foot_Soldier) · C · 2027 · license: Apache-2.0 · last change 2026-12-22

## What you need

- 2 RoboMaster C boards (STM32F407IGH6), linked over CAN1; each uses its own CAN2 bus for motors
- Chassis: 4 M3508 motors with C620 ESCs, 152 mm wheels
- Gimbal: 3 DM-J4310-2EC motors (yaw, fold axis, pitch)
- Shooter: 2 M3508 without gearbox with C620 ESCs, plus 1 M2006 with C610 for the feeder wheel
- ET08 or DT7 remote control; keyboard and mouse input arrives over UART1
- 1 or 2 DAP debug probes for flashing
- PlatformIO (`pio`); STM32CubeIDE for the base project and peripheral setup
- FreeRTOS, STM32 HAL and CMSIS, all included in the project tree
- Optional: DM-MC02 board (STM32H723VGT6) for the separate `RM2027_MC02` project

## Build and run

1. Set motor IDs. Lower board CAN2: wheels 1 to 4 (front right, front left, rear left, rear right), feeder 5, yaw 6. Upper board CAN2: fold 1, pitch 2, right friction wheel 3, left friction wheel 4.
2. Install the matching partition bootloader on both boards first. Both flashing methods need it; the first-install guide is a Chinese document in `RM2027_CBorad/Flashing_Methods/`.
3. In `RM2027_CBorad`, build both boards: `pio run -e cboard_world_lower -e cboard_world_upper`.
4. Build and package without flashing: `./flash check --profile gimbal-world`.
5. One probe: connect SWD and UART1 to the lower board and run `./flash --profile gimbal-world`. It updates the upper board over CAN1, then the lower board over SWD.
6. Two probes: run `./flash dual --profile gimbal-world` and specify both probe serial numbers.
7. To test one subsystem, flash a profile such as `yaw-axis`, `neck-tune` or `shoot` with `./flash --profile <name>`, then flash `gimbal-world` again to restore the full robot.
8. Read status text on the lower board's UART1 at 115200 baud, 8-N-1. A browser serial console is in `RM2027_CBorad/trash_can/Test/Serial_Console/`.

## Where things are

| Path | What is there |
|---|---|
| `RM2027_CBorad/README.md` | Module index and interface navigation for the C board project (Chinese) |
| `RM2027_CBorad/Applacation/Board/` | Startup, scheduling and CAN2 feedback dispatch for both boards; folder name is misspelled in the repository |
| `RM2027_CBorad/Applacation/Remote_Control/OperatingMode.c` | Remote, keyboard and mouse mapping, including the A/B/C/D switch functions |
| `RM2027_CBorad/Extern/` | Mechanism control and protection: chassis, gimbal, shooter, FreeRTOS tasks |
| `RM2027_CBorad/TWO_Borad_Connect/` | CAN1 protocol between the two boards, with timeouts |
| `RM2027_CBorad/Motor_Drivers/` | Motor drivers and protocol wrappers, split by motor model |
| `RM2027_CBorad/Wheel_kinematics/` | Forward and inverse kinematics for omni and mecanum wheels |
| `RM2027_CBorad/IMU/` | BMI088 sampling, zero-bias calibration and relative heading estimate |
| `RM2027_CBorad/Flashing_Methods/` | Partitioned flashing with one or two DAP probes |
| `RM2027_CBorad/platformio.ini` | Build environments for the full robot, base boards and subsystem tests |
| `RM2027_CBorad/trash_can/Test/` | Subsystem tests, host regression tests and serial page; still in use despite the folder name |
| `RM2027_MC02/Core/Src/main.c` | Chassis parameters to fill in for the STM32H723 project |

## Good to know

- The reorganized `gimbal-world` images differ by CRC32 from those proven on the robot. They pass host tests, 42 flashing-tool tests and packaging checks, but behavior on the boards still has to be retested.
- The feeder code assumes a 36:1 reduction ratio and 180 degrees of output rotation per projectile. The author has not yet confirmed the real ratio, so check it before firing.
- For another robot, check wheel diameter (152 mm), wheel-to-center distance (250 mm), chassis ratio (268/17), motor IDs and friction wheel gearing. The code uses rotor speed directly for the friction wheels.
- The control task runs every 1 ms and diagnostics every 10 ms. The remote uses circular DMA on USART3, and UART1 uses ring buffers.
- Controls include world-heading yaw hold, spinning with muzzle-frame translation, gimbal fold and raise, and one projectile per feed request. Remote signal loss or serial `!` cancels motion requests; serial `x` clears the emergency stop.
- Plain `pio run` builds only the base lower-board firmware, and normal PlatformIO upload is blocked by a script. Use the `./flash` tool.
- `RM2027_MC02` has only a four-M3508 omni wheel chassis loop on FDCAN1 in classic CAN mode. Wheel radius and other parameters are zero, so startup skips the chassis until they are set. The two-board protocol is not ported.
- The README does not mention auto-aim, referee system, power limit or supercapacitor support. It says small on-robot issues remain, with steps to reproduce and logs still to be added.
- Licensed under Apache-2.0; STM32 HAL, CMSIS and other third-party parts keep their own licenses. Documentation is in Chinese. Tag `v1` (commit `4f3a2d3`) marks the earlier baseline.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
