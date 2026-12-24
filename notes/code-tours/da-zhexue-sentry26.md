# Code tour: sentry26: two-board STM32F407 sentry firmware, HAL and FreeRTOS (team unknown, 2026)

<!-- source: https://github.com/da-zhexue/sentry26 -->
<!-- section: embedded/robot-code -->
<!-- about: 2026 sentry firmware in C for two STM32F407 boards: omni wheel chassis with large yaw axis, and small gimbal with shooter. Power limiting is disabled. -->

C firmware for a sentry with two STM32F407 boards, built from one source tree: one drives the omni wheel chassis and large yaw axis, the other the small gimbal and shooter. Manual and onboard computer modes are coded. Power limiting and barrel heat checks are off, and the README lists open hardware faults.

[Repository](https://github.com/da-zhexue/sentry26) · 2026 · license: not stated · commit `6bd4990` of 2026-09-22 · [README notes](../repos/da-zhexue-sentry26.md)

## How it runs

1. Start-up, `Core/Src/main.c`: sets clocks, GPIO, DMA, CAN1, CAN2, USART1, USART3, USART6, timers and SPI1, then calls `Modules_Init()` (from `APP/module_init.c`, source not shown) before the scheduler starts.
2. Tasks, `Core/Src/freertos.c` and `APP/task_init.c`: `task_init()` creates `Chassis_Task` if `CHASSIS` is defined, otherwise `Gimbal_Task`. `Daemon_Task` always runs at low priority. The default task starts USB.
3. Input, `BSP/can/bsp_can.c` and `BSP/usart/bsp_uart.c`: interrupts look up a registered callback by CAN ID or UART. Each module stores its data in a static instance, which tasks reach through `Get_..._Ptr()` or `Get_..._Instance()`.
4. Board link, `Module/COMM/`: the gimbal board sends remote control data on CAN ID 0x600 and HI12 IMU yaw on 0x603. The chassis board sends match state, barrel heat and projectile allowance on 0x601 at about 10 Hz.
5. Wheels, `APP/chassis.c`, about 333 Hz: remote switch `s1` picks remote (1) or onboard computer (2) speeds. They are low-pass filtered, `Omni_Kinematics_Resolve()` gives four targets, and speed PIDs drive M3508 motors through `m3508_ctrl()`.
6. Large yaw, `APP/chassis.c`, about 333 Hz in the next time slot: an angle PID on the yaw from the gimbal board plus BMI088 gyro feedforward gives a speed command, sent with `mf9025_ctrl_speed()`.
7. Supercapacitor, `APP/chassis.c`, third slot: `chassis_set_max_power()` enables it when the onboard computer sets `use_cap` and `remain_v` is at least `REMAINPOWER_MIN` (14). The power budget it also sets is not applied to the wheels.
8. Small gimbal, `APP/gimbal.c`, about 333 Hz: targets come from remote sticks or `nx_ctrl`. An angle PID feeds a speed PID, and `gm6020_ctrl_voltage()` drives pitch (motor index 0) and yaw (index 1) from encoder angles.
9. Shooter, `APP/gimbal.c`: `s2 == 2` spins two M3508 friction wheels. `gimbal_fire_confirm()` waits until both pass `FRICTION_READY_SPEED`, then a fire request runs the M2006 feeder wheel at `TRIGGER_SPEED_MAX`.
10. Referee data, `Module/Referee/referee.c`: `Referee_RxCallback()` parses 0xA5 frames at 115200 baud into `referee_t` and forwards each frame to the onboard computer with `NUC_Referee_Tran()`.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/readme.md) | Layer design, CMake and CLion build steps, and the author's ordered list of open problems (Chinese) |
| [`Guide_for_Beginner/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Guide_for_Beginner) | Two Chinese guides: how to read the code, and how a new member gets started (contents not shown) |
| [`APP/robot_config.h`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/robot_config.h) | Board and drive macros `CHASSIS`, `GIMBAL`, `OMNI`, `USE_CBOARD_IMU` for Keil builds only |
| [`CMakeLists.txt`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/CMakeLists.txt) | Defines the same macros for CMake builds (contents not shown) |
| [`APP/module_init.c`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/module_init.c) | `Modules_Init()`, called from `main.c` before the scheduler to set up modules (contents not shown) |
| [`APP/task_init.c`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/task_init.c) | Creates the FreeRTOS tasks for the selected board |
| [`APP/chassis.c`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/chassis.c) | Chassis board loop: mode switch, omni kinematics, wheel PID, large yaw axis, supercapacitor policy |
| [`APP/chassis.h`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/chassis.h) | Wheel radius, reduction ratio, speed limits, `Chassis_Controller` modes and the `chassis_t` struct |
| [`APP/gimbal.c`](https://github.com/da-zhexue/sentry26/blob/6bd4990fd50e59fa7afa1200d33293bcb562579d/APP/gimbal.c) | Gimbal board loop: small yaw and pitch, friction wheels, feeder wheel, and their PID gains |
| [`Module/COMM/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Module/COMM) | CAN messages between the two boards. `Module/` also holds a Chinese .docx on sentry chassis communication (contents not shown) |
| [`Module/motor/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Module/motor) | Drivers for GM6020, M2006, M3508, MF9025, DM8009P and RS02 motors |
| [`Module/Referee/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Module/Referee) | Referee system frame parser and packed structs for the command IDs |
| Module/NUC/ and Module/NX/ | Links to the onboard computers: `nuc_ctrl` feeds the chassis, `nx_ctrl` feeds the gimbal (contents not shown) |
| [`Module/Power_Ctrl/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Module/Power_Ctrl) | Four-motor power allocation and recursive least squares (RLS) estimation of the loss model |
| [`Module/IMU/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/Module/IMU) | BMI088 driver, quaternion EKF, HI12 external IMU driver and `INS` |
| [`BSP/`](https://github.com/da-zhexue/sentry26/tree/6bd4990fd50e59fa7afa1200d33293bcb562579d/BSP) | CAN, UART, PWM and DWT timer wrappers, plus PID, CRC, RLS and filter code in `BSP/algorithm/` |

## To run it on your robot

- Board role: pick `CHASSIS` or `GIMBAL` in `APP/robot_config.h` for Keil, or the same macros in `CMakeLists.txt` for CMake. Each board needs its own build. Only `OMNI` kinematics appears in `APP/chassis.c`.
- Chassis size in `APP/chassis.h`: `WHEEL_RADIUS` 0.08 m, `REDUCTION_RATIO` 19.2032, `CHASSIS_MAX_V` 2.0 m/s, `SPIN_VW_SPEED` 0.1. Wheel order and signs are fixed in `Omni_Kinematics_Resolve()` in `APP/chassis.c`.
- Motor IDs: wheels and friction wheels use `M3508_TX_1` (0x200), feeder wheel `M2006_TX_2` (0x1FF), small gimbal `GM6020_TX_2` (0x2FF), large yaw 0x141. Change them in `Chassis_Init()` and `Gimbal_Init()`, and check `APP/module_init.c`.
- Pins in `Core/Src/can.c`: CAN1 on PD0/PD1, CAN2 on PB5/PB6. Edit `standard_robot_c.ioc` and regenerate for another board. Which device sits on which CAN bus or UART is not visible in the shown files.
- Zero positions: set `MF9025_ECD_IN_ZERO` (0xFBE7) in `Module/motor/LK/MF9025/mf9025.h`, and `ECD_YAW_OFFSET`, `ECD_PITCH_OFFSET`, `YAW_LIMIT` and `PITCH_LIMIT`, used in `APP/gimbal.c`, for your own assembly.
- Gains: retune the `pid_config` constants in `APP/chassis.c` and `APP/gimbal.c`. `gimbal_pid_init()` loads `yaw_pid_config` into index 0, which drives pitch, and the pitch set into yaw. The gimbal loops are P only, so they leave a steady error.
- Power: `sentinelMaxPower` is 100 W in `Module/Power_Ctrl/power_ctrl.c`. Fit `K1_CONST` 0.22, `K2_CONST` 1.2 and `K3_CONST` 7.0 in `power_ctrl.h` to your motors. `updatePowerControlConfig()` is declared but has no body in `power_ctrl.c`.
- Onboard computer: `Module/NUC/` must supply `vx`, `vy`, `vw`, `chassis_spin`, `gimbal_scan`, `gimbal_yaw` and `use_cap`. `Module/NX/` must supply `target_yaw`, `target_pitch` and `fire`. Their packet formats are not in the shown files.

## Worth reusing

- `BSP/can/bsp_can.c`: callback registry by CAN ID, standard and extended, 14 per bus. Needs STM32 HAL and `cmsis_os.h`.
- `Module/IMU/EKF/`: quaternion EKF with gyro bias estimate and chi-square test, credited to Wang Hongxi. Needs CMSIS-DSP matrix functions and heap memory.
- `Module/Power_Ctrl/power_ctrl.c`: splits a power budget over four motors by speed error and demand. Needs only `typedef.h` and math, but it is not enabled in this robot.
- `Module/Referee/referee.h`: packed structs and command IDs for referee messages. Check them against the current protocol manual before use.
- `BSP/algorithm/pid_enhanced.c`: PID with fuzzy gains and filters, feedforward, disturbance observer and tracking differentiator. Needs `bsp_dwt` and `user_lib`.
- `Module/motor/LK/MF9025/mf9025.c`: speed control, PID writing and feedback for the MF9025 motor. Needs `bsp_can` and `user_lib`.

## Watch out

- Power limiting is off: `chassis_limit_power()` is commented out in `Chassis_Task`, so PID output goes straight to the wheels. `limitMaxPower()` also lowers the budget when buffer energy is above 60, the opposite of its comment.
- Shooting safety: the barrel heat and allowance check in `gimbal_fire_confirm()` is commented out, and so are the match-start checks in both tasks.
- Referee data on 0x601 is misaligned: `CBoard_chassis.c` packs barrel heat in bytes 2-3 and allowance in 4-5, but `CBoard_gimbal.c` reads bytes 1-2 and 3-4. Fix this before enabling the heat check.
- `s1` outside modes 1 and 2 stops wheels and firing, but not the gimbal axes. `gimbal_shutdown_flag` is set in `APP/chassis.c` and never read there, so the large yaw motor keeps holding its last target.
- `Referee_SendSentryCmd()` cannot send: `Referee_Init()` sets the transmit buffer size to 0, and `BSP_UART_Transmit_To_Mail()` rejects that. It also uses 0x0120 as the main command ID, though the header calls it a sub-content ID.
- Driver bugs: `gm6020_ctrl_current()` sends the high byte twice, `rs02_init()` never sets `init`, so a second RS02 motor overwrites the first, and `gimbal_debug()` reads past the end of the `gm6020` array.
- Odd math in `APP/chassis.c` and `.h`: `LINEAR_TO_RPM` gives about 1508 where m/s to motor rpm needs about 2292, and gimbal yaw in radians is added to the wheel rotation term. In `APP/gimbal.c`, `NX_SendAngle()` always gets a zero quaternion.
- No license is stated. The README says the MS9025 now on the large yaw axis reaches only 20 rpm and is unusable, the feeder wheel jams, and the pitch axis sometimes binds. Device offline detection is not written.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
