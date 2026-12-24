# wheelbot-unit4: DM4310 left/right leg joint mirroring demo on the RoboMaster C board

<!-- source: https://github.com/729DHS/wheelbot-unit4 -->
<!-- section: embedded/drivers -->
<!-- about: Zephyr demo for the RoboMaster C board in which two DM4310 left leg joints mirror a right leg moved by hand, updated every 10 ms. -->

Zephyr firmware demo in which a stiff left leg copies a right leg moved by hand, using four DM-J4310-2EC joint motors. It is one step in a numbered series (it follows Unit3, which only read joint angles), not a full robot controller. Team and season are not stated.

[Repository](https://github.com/729DHS/wheelbot-unit4) · C · license: not stated · last change 2026-05-04

## What you need

- DJI RoboMaster Type-C board (STM32F407IG)
- 4 x DM-J4310-2EC joint motors: IDs 1 and 2 on CAN1 (left leg), 3 and 4 on CAN2 (right leg)
- CMSIS-DAP debug probe
- OpenOCD
- Zephyr RTOS source tree (version not stated)
- CMake
- Serial adapter on USART6 at 115200 baud for angle output

## Build and run

1. Point `ZEPHYR_BASE` at your own Zephyr tree with `export ZEPHYR_BASE=<path>/zephyr`. The README uses the author's home directory.
2. Configure from the repository root: `cmake -B build -DBOARD=robomaster_c -DBOARD_ROOT=.`
3. Build: `cmake --build build`
4. Flash: `openocd -f interface/cmsis-dap.cfg -f target/stm32f4x.cfg -c "adapter speed 1000" -c "program build/zephyr/zephyr.elf verify reset exit"`
5. Place both legs in matching poses before power-up, because the firmware takes the current joint positions as zero.
6. Move the right leg by hand. The left leg follows with the opposite rotation direction.
7. Read USART6 at 115200 baud: absolute and relative angles for L1, L2, R1 and R2 every 100 ms. Send `z` to capture the zero positions again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/729DHS/wheelbot-unit4/blob/master/README.md) | Motor map, mirroring formula, build and flash commands, gain table (Chinese) |
| `src/main.c` | Entry point and the left/right mirroring demo |
| `src/dm4310_motor.c` | DM4310 driver using MIT mode; header is dm4310_motor.h |
| `boards/dji/robomaster_c/` | Zephyr board definition for the C board (device tree, Kconfig) |
| [`prj.conf`](https://github.com/729DHS/wheelbot-unit4/blob/master/prj.conf) | Zephyr project configuration |
| [`CMakeLists.txt`](https://github.com/729DHS/wheelbot-unit4/blob/master/CMakeLists.txt) | Build definition |
| [`docs/`](https://github.com/729DHS/wheelbot-unit4/tree/master/docs) | Project documents; the README says dated change logs go in docs/changelog/ |

## Good to know

- Every 10 ms each left joint target is set to its zero plus `MIRROR_SIGN` times the matching right joint's offset from zero. `MIRROR_SIGN` is -1.0; use 1.0 if your joints should turn the same way.
- Left leg gains are KP 90 and KD 1.8. Right leg gains are both 0, so it gives no motor torque and can be moved freely.
- Gains can be changed live through OpenOCD by writing `g_dm4310.hold_kp[]` and `g_dm4310.hold_kd[]`.
- The following is one-way: the right leg gets no position control or force feedback from the left.
- The README describes no torque limit, joint limit or lost-motor handling. Check the source and support the left leg safely before the first power-up.
- Wheel motors, IMU use and balancing are not mentioned, so do not expect a working wheel-legged robot from this repository.
- No measured tracking error, delay or test results are given.
- No license is stated. Ask the author before reusing the code.
- The repository was created and last changed on 2026-05-04. The README does not link to Unit3 or to any later unit.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
