# Code tour: ZJUI-META hero firmware: swerve chassis, gimbal and shooter on STM32H723 (RMUL 2026)

<!-- source: https://github.com/hanbinzheng/hero -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 C firmware for the ZJUI-META RMUL 2026 hero: swerve chassis, gimbal with IMU yaw control, six-wheel shooter, referee UI and an unfinished auto-aim link. -->

Bare-metal C firmware (no RTOS) for a hero robot on one STM32H723 board, indexed as the Damiao MC02. It drives a four-module swerve chassis, a two-axis gimbal and a six-wheel shooter from a VT03 controller. Manual driving looks complete; auto-aim packets have a decoder, but the gimbal never uses the result.

[Repository](https://github.com/hanbinzheng/hero) · Meta (ZJU-UIUC Institute, Zhejiang University) · 2026 · license: not stated · commit `77b5ab1` of 2026-08-11

## How it runs

1. `Core/Src/main.c`: starts the peripherals, UART reception, CAN, timers and IMU, then enables the Xiaomi and DM4310 motors. The main loop only feeds the watchdog and sends VOFA test values every 10 ms.
2. `bsp/Src/bsp_tim.c`: `tim_init()` starts the timer interrupts that pace everything: TIM5 gimbal at 1000 Hz, TIM12 ammo and TIM15 chassis at 125 Hz, TIM2 chores at 200 Hz. The handlers should be in `Core/Src/stm32h7xx_it.c`, which was not shown.
3. `bsp/Src/bsp_usart.c`: double-buffer DMA with idle detection passes UART7 frames to `device/Src/vt03.c`, UART10 frames to `device/Src/referee.c` and UART5 frames to `device/Src/dbus.c`. The tasks read only `vt03_data`, not `dbus_data`.
4. `device/Src/can_device.c`: sorts CAN feedback by ID into motor structs. FDCAN1 carries the chassis, DM6006 yaw, DM4310 feeder and supercapacitor; FDCAN2 the six friction wheels; FDCAN3 the Xiaomi pitch motor.
5. `application/Src/gimbal.c`: `gimbal_task()` runs `imu_update()` (BMI088 and Mahony filter), adds stick and mouse input to the targets, then calls `dm6006_set_pos()` with IMU yaw feedback and `mi_set_pos()` for pitch. Pitch uses motor angle, not the IMU.
6. `application/Src/chassis.c`: `chassis_task()` ramps the WASD keys, adds the stick, rotates the command by the DM6006 yaw angle in `kinematics_swerve()`, and picks the shorter steering turn in `get_cmd()`.
7. `device/Src/dji_motor.c`: runs the PID loops and sends M3508 drive current on 0x200 and GM6020 steering voltage on 0x1FF over FDCAN1. Friction wheel current goes out on 0x200 and 0x1FF over FDCAN2.
8. `application/Src/ammo.c`: Shift turns the friction wheels on and Ctrl turns them off, or hold the VT03 trigger. Left mouse or a negative wheel value advances the DM4310 feeder at 5 projectiles/s unless barrel heat has reached the limit.
9. `application/Src/chore.c`: at 20 Hz, `referee_ui_update()` draws a supercapacitor bar and a box on the operator screen, and `update_super_cap_cmd()` sends the chassis power limit and buffer energy on CAN ID 0x498.
10. `device/Src/vision.c`: `cdc_receive_handler()` decodes a 34-byte USB packet into `vision_data`, and `vision_send_feedback()` sends yaw, pitch and enemy color. No caller of either function appears in the files shown.

## Read in this order

| File | What is there |
|---|---|
| [`Core/Src/main.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/Core/Src/main.c) | Clock setup, start-up order and a nearly empty main loop |
| [`bsp/Src/bsp_tim.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/bsp/Src/bsp_tim.c) | Comments say which timer runs which task; the periods are set in `Core/Src/tim.c` |
| [`device/Inc/vt03.h`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Inc/vt03.h) | VT03 controller frame, key bits and modes: `MODE_C` safe, `MODE_N` normal, `MODE_S` allows spinning |
| [`application/Src/chassis.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/application/Src/chassis.c) | Driving, spinning, speed limits and steering choice |
| [`algorithm/Src/kinematics.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/algorithm/Src/kinematics.c) | Swerve inverse kinematics with a wheel numbering diagram; there is no omni wheel version |
| [`application/Src/gimbal.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/application/Src/gimbal.c) | Yaw and pitch targets, sensitivity and pitch limits |
| [`application/Src/ammo.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/application/Src/ammo.c) | Friction wheel state machine, feeder steps and barrel heat check |
| [`application/Src/chore.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/application/Src/chore.c) | 20 Hz operator UI and supercapacitor messages |
| [`device/Src/can_device.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/can_device.c) | CAN ID to motor table; read it next to the filter lists in `bsp/Src/bsp_fdcan.c` |
| [`device/Src/dji_motor.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/dji_motor.c) | M3508 and GM6020 decoding, PID gains and current or voltage commands |
| [`device/Src/dm_motor.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/dm_motor.c) | Damiao DM4310 feeder and DM6006 yaw drivers |
| [`device/Src/mi_motor.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/mi_motor.c) | Xiaomi pitch motor driver using extended CAN IDs |
| [`device/Src/imu.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/imu.c) | BMI088 over SPI2, fixed gyro bias and Mahony update |
| [`device/Src/referee.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/referee.c) | Referee system parser and UI drawing; message structs are in `device/Inc/referee.h` |
| [`device/Src/vision.c`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/device/Src/vision.c) | USB packet format for the auto-aim link |
| [`Makefile`](https://github.com/hanbinzheng/hero/blob/77b5ab101f52cfaa09e47dee23cac024784af676/Makefile) | GCC build that produces `build/hero.elf`, `.hex` and `.bin` |

## To run it on your robot

- Steering zeros: measure `GM6020_ANGLE_OFFSET_1` to `_4` (4060, 1351, 696, 6772 encoder counts) in `device/Inc/dji_motor.h`. Set the yaw zero `DM6006_ZERO` (870) in `device/Src/dm_motor.c`.
- Chassis size and speed in `application/Src/chassis.c`: `WHEEL_RADIUS` 0.059 m, `CHASSIS_VEL_LEVEL` 2.0 m/s, `CHASSIS_V_ROTATE_LEVEL` 2.4 m/s at the wheel, and signs in `wheel_direction`. `R_CHASSIS` and `OMEGA` are unused.
- CAN: change IDs in the filter tables of `bsp/Src/bsp_fdcan.c`, the switches of `device/Src/can_device.c` and the motor drivers. The code expects DM4310 CAN ID 0x01, master ID 0x0B, position-velocity mode, and DM6006 in one-to-four (DJI-style) mode.
- Pitch: `PITCH_DEPRESSION` (-1.2981 rad) and `PITCH_ELEVATION` (-0.3179 rad) in `application/Src/gimbal.c` are raw Xiaomi motor angles. Measure your own hard stops before enabling the motor.
- Shooter in `application/Src/ammo.c`: `AMMO_BOOSTER_GEAR_RATIO` 37/117, `NUM_BULLET_A_ROUND` 9, `friction_direction`, and wheel targets of 400 rad/s at the motor rotor.
- Gains: DJI PID and steering ramps are in `device/Src/dji_motor.c`, yaw PID in `device/Src/dm_motor.c`, pitch `kp` 40 and `kd` 2 in `device/Src/mi_motor.c`. `pid_calculate()` has no time step, so gains depend on the loop rate.
- IMU: replace `gyro_bias` in `device/Src/imu.c` with values from your own board. Axes are used as mounted, with no rotation matrix.
- Another board: regenerate pins and clocks from `hero.ioc`, update `dwt_init(480)` in `Core/Src/main.c`, and keep the `.dma12_buffer` section in `STM32H723XG_FLASH.ld` for the UART DMA buffers.

## Worth reusing

- `algorithm/Src/kinematics.c`: compact swerve inverse kinematics; needs only CMSIS-DSP and `atan2f`.
- `algorithm/Src/mahony.c` and `quaternion.c`: attitude filter and quaternion math; need CMSIS-DSP. `quat_from_euler()` is an empty stub.
- `bsp/Src/bsp_usart.c`: double-buffer DMA reception with idle detection for STM32H7; needs the HAL and a linker section for DMA memory.
- `bsp/Src/bsp_fdcan.c`: table-driven FDCAN filters, start-up and transmit, with detailed English comments; needs the HAL.
- `device/Src/vt03.c` and `vt03.h`: VT03 frame decoder with CRC16 check; needs `algorithm/Src/crc.c`. Remove the watchdog and `control_ready` lines if you do not use them.
- `util/Inc/vofa.h`, `util/Src/vofa.c` and `util/Inc/log.h`: live plotting in VOFA+ and colored logs over the debug probe; need SEGGER RTT.

## Watch out

- Bug: `case 0x0B` in `device/Src/can_device.c` has no `break`, so each DM4310 feeder frame is also decoded as DM6006 yaw feedback. This corrupts the yaw angle used by the chassis until the next real frame.
- No controller-loss timeout is visible. If the VT03 link drops, `vt03_data` keeps its last values, and the main loop keeps feeding the watchdog, so the robot can continue its last command.
- Feeder in `application/Src/ammo.c`: no check that the friction wheels are on, which risks a jam. The target starts at 0 rad, so the feeder may move when you first leave `MODE_C`. It then grows without limit, while feedback covers only +/-200 rad.
- Heat check: with no referee data, heat and limit are both 0, so `0 >= 0` blocks the feeder in bench tests. With data, it stops only once heat reaches the limit, with no margin for the next projectile.
- Auto-aim is unfinished: no task shown reads `vision_data`, and the UI aim box is placed with `rand()`. `vision_send_feedback()` always reports enemy color 2, because the 8-bit `robot_id` is always below 0x100.
- `chassis.c` has no power limit; the limit is only sent to the supercapacitor. `update_super_cap_cmd()` passes a 3-byte array to an 8-byte send, and `mi_motor_interpret()` reads `rx_buff[8]`, past its 8-byte buffer.
- `MODE_C` is not a power cut: chassis and friction wheels are actively held at zero speed, and pitch gets zero gains and torque, so the barrel can drop. The friction state is kept, so wheels that were on restart at once when you leave `MODE_C`.
- No license is stated, so ask the authors before reusing code. `README.org`, `Core/Src/stm32h7xx_it.c`, the USB code and the linker script were not shown; check the interrupt file for how tasks are called and gated.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
