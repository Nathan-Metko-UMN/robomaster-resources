# wheelbot-unit2: two-wheel balancing robot with locked leg joints on Zephyr

<!-- source: https://github.com/729DHS/wheelbot-unit2 -->
<!-- section: embedded/balance-control -->
<!-- about: Zephyr firmware for the DJI Type-C board that locks four DM-J4310 leg joints and balances a robot on two M3508 wheels with cascaded PID. -->

Zephyr firmware for a DJI Type-C board that locks the four joint motors of a five-bar-leg robot in place and balances on two M3508 wheels with cascaded PID. Attitude comes from a BMI088 IMU with a 1 kHz Mahony filter. Published by GitHub user 729DHS, team not stated. The README covers balancing only, with no gimbal or shooter code listed.

[Repository](https://github.com/729DHS/wheelbot-unit2) · C · license: not stated · last change 2026-05-04

## What you need

- DJI RoboMaster Type-C board (STM32F407IG)
- 4x DM-J4310-2EC joint motors: IDs 1 and 2 (left leg) on CAN1, 3 and 4 (right leg) on CAN2
- 2x M3508 wheel motors on CAN1
- BMI088 IMU over SPI
- SBUS remote receiver (optional)
- CMSIS-DAP debug probe
- Zephyr source tree, version not stated
- CMake and OpenOCD

## Build and run

1. Set `ZEPHYR_BASE` to your own Zephyr folder. The README value, `/home/huiming/zephyrproject/zephyr`, is the author's local path.
2. From the repository root, configure with `cmake -B build -DBOARD=robomaster_c -DBOARD_ROOT=.`
3. Build with `cmake --build build`
4. Flash with `openocd -f interface/cmsis-dap.cfg -f target/stm32f4x.cfg -c "adapter speed 1000" -c "program build/zephyr/zephyr.elf verify reset exit"`
5. Support the robot with the legs in the pose you want before power-on. The firmware starts the joint motors, locks them where they are, then enables balancing by itself.
6. Tune in this order: raise `PITCH_KD` until it stands without oscillating, raise `PITCH_KP` until it recovers quickly, then set `SPEED_KP` and `SPEED_KI` to stop slow drift.
7. Change gains live by editing `g_balance_ctrl` through OpenOCD.
8. Read CSV telemetry on USART6 at 115200 baud, one line every 10 ms: pitch, PID terms, wheel speeds and joint positions.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/729DHS/wheelbot-unit2/blob/feature/auto-balance/README.md) | Wiring table, default gains, tuning order, build commands and motor start-up notes (Chinese) |
| `src/main.c` | Entry point; enables balancing at power-on |
| `src/balance_ctrl.c` | Cascaded PID balance controller |
| `src/dm4310_motor.c` | DM4310 driver in MIT mode, used to lock the joints |
| `src/rm_m3508.c` | M3508 wheel motor driver |
| `src/rm_imu.c` | BMI088 driver with Mahony attitude estimation |
| `src/chassis_sm.c` | State machine for system, joints and chassis |
| `src/chassis_threads.c` | IMU and control threads |
| `src/chassis_telemetry.c` | UART telemetry output |
| `src/x_axis_motor_map.c` | Five-bar linkage x-axis calibration |
| `boards/dji/robomaster_c/` | Zephyr board definition for the Type-C board (device tree, Kconfig) |
| [`prj.conf`](https://github.com/729DHS/wheelbot-unit2/blob/feature/auto-balance/prj.conf) | Zephyr project configuration |

## Good to know

- Safety: balancing starts at power-on with no remote needed. The README describes no emergency stop or fall cutoff, so check the code before the first test.
- Joints are held at the position captured at start-up with KP=90 and KD=1.8. The legs do not change height or absorb bumps in this version.
- Default gains: PITCH_KP 90.0, PITCH_KD 4.5, SPEED_KP 20.0, SPEED_KI 0.05. Limits: 3000 RPM wheel speed and 16384 current command. The README says to retune for your robot.
- DM4310 start-up order is MIT register write, DISABLE (0xFD), ZERO (0xFE), ENABLE (0xFC). Skipping ZERO gives a wrong zero position.
- Author's tips: accept all CAN frames instead of using a narrow filter, and set `CONFIG_CBPRINTF_FP_SUPPORT` to print floats. The CMSIS-DAP probe sometimes needs its USB replugged.
- A sibling project, Unit1, uses spring-damper joint control with SBUS start-up; its wheel control is listed as not yet developed. The README gives no link to it.
- The README gives no balance test results, robot mass, dimensions, CAD or wiring diagram.
- No license is stated. The repository was created and last changed on 2026-05-04 and has 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
