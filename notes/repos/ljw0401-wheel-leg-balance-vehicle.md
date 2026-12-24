# Mini wheel-legged balancing robot, STM32 firmware and MATLAB model (PolarBear, 2023)

<!-- source: https://github.com/LJW0401/Wheel_Leg_Balance_Vehicle -->
<!-- section: embedded/balance-control -->
<!-- about: STM32 firmware and MATLAB model for PolarBear's mini wheel-legged balancing robot with Xiaomi joint motors and M2006 wheel motors; it balances, with known open problems. -->

Embedded C code and MATLAB algorithm and simulation files for a small wheel-legged balancing robot with five-bar legs, by team PolarBear. It was built as a lead-in to balancing infantry. The real robot stands and basic functions work, but the author lists open problems.

[Repository](https://github.com/LJW0401/Wheel_Leg_Balance_Vehicle) · C · Polar bear (Shenzhen MSU-BIT University) · 2024 · license: MIT · last change 2024-11-03

## What you need

- STM32 main controller (exact board not stated in the README)
- Xiaomi joint motors for the legs, on CAN1
- M2006 drive wheel motors, on CAN2
- Remote control with left and right switches and two sticks (model not stated)
- MATLAB for the algorithm and simulation files (version not stated)

## Build and run

1. Set the motor IDs to match the numbering picture in `README.md`. The front of the robot is the side with the battery switch.
2. Prepare: put the left switch in the `OFF` position. The legs retract to their initial pose.
3. While in `OFF`, put the right switch in the `ATII` position (README spelling) to recalibrate the joint motor zero points.
4. Extend the legs: put the left switch in the `CL` position. The legs move to a set length.
5. Hold the robot upright, then put the left switch in the `HL` position to start balancing.
6. Drive: the right stick sets speed and rotation; the left stick sets leg length and roll angle.

## Where things are

| Path | What is there |
|---|---|
| `stm32_code/application/Balance_Controler.c` | Balance controller |
| `stm32_code/application/chassis_task.c` | Control task for the balancing chassis |
| `stm32_code/application/Drives/MI_motor_drive.c` | Xiaomi motor driver |
| `stm32_code/application/leg_model/` | Five-bar leg models, with their own README |
| [`stm32_code/`](https://github.com/LJW0401/Wheel_Leg_Balance_Vehicle/tree/main/stm32_code) | Full embedded project |
| [`matlab/`](https://github.com/LJW0401/Wheel_Leg_Balance_Vehicle/tree/main/matlab) | Core algorithm and simulation files |
| [`doc/`](https://github.com/LJW0401/Wheel_Leg_Balance_Vehicle/tree/main/doc) | Notes on five-bar leg geometry, a problem list and future development directions |
| `doc/reference.md` | Full list of references |

## Good to know

- The README gives no build or flash steps, toolchain, main controller model, or mechanical files. Expect to work these out from `stm32_code/`.
- Because of control feedback problems with the Xiaomi motors, the legs use geometric calculation and motor position mode. The README calls this the plan for now.
- The README says many problems remain unsolved and some improvements were not finished. The details are in a problem list in `doc/`, which was not read for this note.
- No measured results are given: no robot mass, leg length range, top speed or balance performance.
- Development started on 2023-09-19 and the author declared the project finished on 2023-11-25. The repository is archived; its last change was on 2024-11-03.
- For another robot, check at least the motor IDs, CAN bus assignment, joint zero points and leg geometry.
- The README cites three sources: a Zhihu article on balancing infantry control design, `Skythinker616/foc-wheel-legged-robot` on GitHub, and `hnuyuelurm/balance_chassis` on Gitee.
- MIT license: reuse and changes are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
