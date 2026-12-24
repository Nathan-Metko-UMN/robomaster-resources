# Code tour: RM25_firmware: STM32H7 firmware for four robot types, UBC PacificSpirit, 2026

<!-- source: https://github.com/wele0612/RM25_firmware -->
<!-- section: embedded/robot-code -->
<!-- about: C firmware from UBC PacificSpirit for STM32H7 gimbal and chassis boards, covering hero, sentry, omni wheel infantry and a balancing infantry whose legs are disabled. -->

C firmware for two STM32H7 boards per robot, one on the gimbal and one on the chassis, for hero, balancing infantry, omni wheel infantry and sentry. The hero path looks complete. The balancing infantry has its legs switched off in code and no longer matches `btb.h`. `sentry_omni.c` was not visible for this tour.

[Repository](https://github.com/wele0612/RM25_firmware) · Pacific Spirit (University of British Columbia) · 2026 · license: not stated · commit `0211fe9` of 2026-08-10

## How it runs

1. `Core/Src/main.c`: `main()` sets up clocks, GPIO, DMA, three CAN buses, UARTs, OCTOSPI, SPI and timers, calls `robot_init()`, then repeats `robot_loop()`. No RTOS is used in the shown code.
2. `Application/Src/application.c`: `robot_init()` starts TIM6 for the IMU, CAN and UART DMA, runs `icm_init()`, reads `robot_config` from flash, calibrates the gyro if the user key is held, calls `controller_init()` and starts TIM7.
3. `Application/Src/bsp/icm42688.c`: `imu_update()` reads the ICM42688 by SPI DMA, subtracts gyro offsets and runs a Mahony filter with a 1/20000 s step. `imu_obtain_data()` returns a copy with gyro and acceleration low-pass filtered at 600 Hz.
4. `Application/Src/application.c`: `robot_step()` copies the IMU data, runs `controller_cycle()`, sends `vofa` debug floats on UART7 and restarts stalled UARTs. Its interrupt is not shown; tick checks in `gimbal.c` imply 1 kHz.
5. `Application/Src/platform/gimbal.c`: `remote_on_change()` turns the DR16 remote, or the video link (VTM) if DR16 is offline, into `chasis_ctrl` and `gimbal_ctrl`. `chasis_ctrl` goes to the base board as `g2b_B`, CAN ID 0x11.
6. `Application/Src/platform/gimbal.c`: at 500 Hz it sends attitude quaternion, muzzle speed, HP and enemy color to the onboard computer. Replies are parsed in `Application/Src/vision/sp_vision_2025.c`.
7. `Application/Src/robots/hero.c`, gimbal half: PID loops drive three friction wheels by current and the pitch motor by speed command. The yaw torque is computed here but sent to the base board in `g2b_A`, CAN ID 0x10, 0.001 Nm per count.
8. `Application/Src/robots/hero.c`, base half: `role_controller_step()` turns speed targets into wheel torques, runs the feeder wheel states `HERO_AGI_INIT`, `HERO_AGI_IDLE`, `HERO_AGI_PUSHING`, and drives the yaw motor.
9. `Application/Src/chasis_power.c`: `m3508_quadwheel_get_scaling()` predicts the power of four M3508 motors and returns one factor from 0 to 1. `hero.c` multiplies all wheel currents by it before sending.
10. `Application/Src/application.c`: `robot_loop()` calls `referee_ui_update()` to draw the operator screen through the referee system, then `check_and_recover_all_can()`. Each UI frame blocks this loop for 40 ms.

## Read in this order

| File | What is there |
|---|---|
| [`Application/Inc/config.h`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Inc/config.h) | Start here. Selects board (`CONFIG_PLATFORM_GIMBAL` or `CONFIG_PLATFORM_BASE`), robot and vision protocol at compile time. |
| [`Application/Src/application.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/application.c) | Start-up, control step, main loop, operator UI, UART callbacks and UART recovery. |
| [`Application/Inc/robot_arch.h`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Inc/robot_arch.h) | `robot_motors_t`, `robot_ctrl_t` and motor CAN IDs for each board and robot combination. |
| [`Application/Inc/btb.h`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Inc/btb.h) | Messages between the two boards: `g2b_A_t`, `g2b_B_t`, `b2g_B_t`, their IDs, and the 20 ms `BTB_ONLINE` timeout. |
| [`Application/Src/platform/gimbal.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/platform/gimbal.c) | Gimbal board cycle: operator input, key bindings, autonomous sentry mode, vision link, emergency stop. |
| [`Application/Src/platform/base.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/platform/base.c) | Base board cycle: runs the robot controller, handles remote reboot and emergency stop. |
| [`Application/Src/robots/hero.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/robots/hero.c) | Hero control for both boards. Best worked example of the structure. |
| [`Application/Src/robots/sentry_omni.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/robots/sentry_omni.c) | Omni wheel sentry; source not shown. `robot_arch.h` gives sentry and omni infantry the same structs, and there is no separate omni infantry file. |
| [`Application/Src/robots/infantry_balance.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/robots/infantry_balance.c) | Wheel-legged balancing infantry: leg kinematics, leg and wheel controllers, LQR states. Legs are disabled. |
| [`Application/Src/robots/aiming_bench.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/robots/aiming_bench.c) | Small test rig with a CAN power meter (ID 0x391). Good template: a robot file defines `firing_table`, `role_controller_init()`, `role_controller_step()` and `robot_CAN_msgcallback()`. |
| [`Application/Src/chasis_power.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/chasis_power.c) | M3508 power model and chassis power limit. |
| [`Application/Src/referee.c`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/referee.c) | Referee system frame parser, UI drawing functions and frame builder. Structs are in `Application/Inc/referee.h`, protocol V1.1.0. |
| [`Application/Src/vision/`](https://github.com/wele0612/RM25_firmware/tree/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/vision) | `sp_vision_2025.c` and `rm_vision.c`: two alternative auto-aim serial protocols. |
| [`Application/Src/bsp/`](https://github.com/wele0612/RM25_firmware/tree/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Application/Src/bsp) | Drivers: motors, CAN, IMU, remote receivers, buzzer, servo, supercapacitor, W25Q flash. |
| [`Tools/`](https://github.com/wele0612/RM25_firmware/tree/0211fe969a64dce1f4df7c69677176f2fc14bdd6/Tools) | Python power model fitting, MATLAB and Excel files for the wheel-legged LQR, the Python script `VMC/SERL_wbr.py` and a MIDI converter. Contents not shown. |
| [`RM25_firmware.ioc`](https://github.com/wele0612/RM25_firmware/blob/0211fe969a64dce1f4df7c69677176f2fc14bdd6/RM25_firmware.ioc) | STM32CubeMX project for pins and clocks. Build files are `Makefile`, `flash.mk` and `STM32H733XG_FLASH.ld`. |

## To run it on your robot

- `Application/Inc/config.h`: build twice per robot, once with `CONFIG_PLATFORM_GIMBAL` and once with `CONFIG_PLATFORM_BASE`, with the same robot selected. The repository is committed as hero base with `CONFIG_AIM_SP_VISION_25`.
- `Application/Inc/robot_arch.h`: set the CAN IDs. The hero base uses M3508 IDs 1 to 4, yaw 0x04 (feedback 0x0C) and feeder wheel 0x05 (feedback 0x0D). The hero pitch MyActuator motor ID 5 is also written directly in `hero.c`.
- `Application/Src/robots/hero.c`: match the bus wiring. `hfdcan1` carries board-to-board and supercapacitor messages, `hfdcan2` the M3508 motors, `hfdcan3` the yaw, feeder wheel and pitch motors.
- `Application/Src/robots/hero.c`: change `WHEEL_RADIUS` (0.0765 m), `BODY_RADIUS` (0.3 m), `GIMBAL_YAW_INERTIA` (0.1 kg*m^2), the 3575 rpm friction wheel target and PID gains. `GIMBAL_WEIGHT` feeds only `T_pitch`, which the shown code never sends.
- `Application/Inc/bsp/motors.h`: `M3508_CUSTOM_GB_RATIO` is 17/268, a custom gearbox. With the stock gearbox use `M3508_GEAR_RATIO` (187/3591) and `M3508_TORQUE_CONSTANT` (0.3 Nm/A) in the robot file.
- `Application/Src/bsp/motors.c`: Damiao motors must be configured to the same ranges as the code: position +/-12.56637 rad, speed +/-45 rad/s, torque 18 Nm (DM4310), 28 Nm (DM4340), 54 Nm (DM8009P).
- `Core/Src` and `Core/Inc/main.h`: on another board check the pins. CAN1 is PD0/PD1, CAN2 PB5/PB6, CAN3 PD12/PD13, IMU chip select PC0, user key PA15, LED PC13, servo PE14.
- `Application/Src/platform/gimbal.c`: the muzzle speed sent to auto-aim falls back to 14.7 m/s when the referee value is 10 m/s or less. Change it for your shooter. `REVERSE_PITCH` in `config.h` sets the sign of the pitch sent.

## Worth reusing

- `chasis_power.c`: power limit for four M3508 motors. Needs only `math.h`, motor currents in A and rotor speeds in rad/s. Refit `M3508_POLYMODEL` with `Tools/power_estimator`.
- `referee.c` and `referee.h`: parser, UI drawing functions and frame builder. Needs the CRC functions in `utils.c` and the global `referee` structs. Your code must feed received bytes and send the returned buffer.
- `bsp/motors.c`: command packing and feedback parsing for M3508, M2006, Damiao, M0603A, P1010B, M1505B and MyActuator X4-36. Depends on `utils.h`; it does not send CAN frames itself.
- `bsp/icm42688.c`: ICM42688 driver with 40 kHz external clock setup, a low-bandwidth option against friction wheel vibration, and a Mahony filter. Needs SPI2 DMA, TIM1, TIM6 and `robot_config`.
- `bsp/receiver.c`: DR16 and video link (VTM) parsing with key edge events and 100 ms online checks. Needs the CRC16 function in `utils.c` and `HAL_GetTick()`.
- `vision/rm_vision.c`: `vision_get_armorplate()` predicts target motion and picks the armor plate to aim at. Built only with `CONFIG_AIM_RM_VISION`. Needs `vision_FromRos` and `wrap_to_pi()`.

## Watch out

- `infantry_balance.c` forces `wbr_state = WBR_STANDBY`, so the legs never run. It also uses fields such as `g2b_A.gimbal_yaw_pos_imu` and a `g2b_C` message that `btb.h` does not define, so expect compile errors.
- In `gimbal.c`, DR16 switch `s1` up or video link mode `VTM_SW_SPORT` starts `autodrive_mode()` on any robot: onboard computer drives the chassis, spinning, fire held, friction wheels on. Firing still waits for vision packet `mode == 2`.
- In auto-aim mode `gimbal.c` sets `vision_allow_fire` from the last vision packet without checking `vision_online()`. If the link drops while `mode` is 2, the shown code keeps fire permission.
- Emergency stop is incomplete for the hero pitch motor. `set_speed_MyAct()` in `motors.c` computes the speed command before zeroing `speed`, so the old speed is still sent, with `max_torque` cut to 1.
- The hero feeder wheel works only when the referee system reports shooter power. The first click only arms it. During a match it refuses to fire at 1 projectile or fewer. Holding B bypasses the heat and ammo checks.
- `fdcanx_receive()` in `h7can.c` passes only the CAN ID to `robot_CAN_msgcallback()`, not the bus. Feedback IDs must be unique across all three buses of one board.
- `robot_init()` loops forever on `while(icm_init() != 0)`. If the IMU or its clock fails, the board hangs at start-up before the start-up tune, with no error signal.
- The README is empty and the file tree has no license file. The index entry gives CC BY-SA from the forum post only. Ask the authors before publishing derived code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
