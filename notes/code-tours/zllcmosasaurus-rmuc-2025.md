# Code tour: ZLLC RMUC-2025: chassis and gimbal firmware for an STM32F4 infantry robot (2025)

<!-- source: https://github.com/ZLLCmosasaurus/RMUC-2025 -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32F4 C++ firmware for a ZLLC 17 mm infantry robot: four-wheel chassis, gimbal, shooter, board link and operator screen drawing. -->

C++ firmware without an RTOS for two STM32F4 C boards, one on the chassis and one on the gimbal, built from one source tree by a compile switch. It drives four wheels, yaw, pitch and a 17 mm shooter. This tour covers one branch snapshot; the main control loop looks complete, but heat limiting is partly commented out.

[Repository](https://github.com/ZLLCmosasaurus/RMUC-2025) · Mosasaurus (Northeastern University at Qinhuangdao) · 2025 · license: not stated · commit `eaeaaf9` of 2025-04-26

## How it runs

1. Build choice: `User/Congfig/config.h` defines either `CHASSIS` or `GIMBAL`. The snapshot has `GIMBAL` and `USE_VT13` active. Flash one build to each board.
2. Start-up: `Core/Src/main.c` sets the clock and peripherals, calls `Task_Init()` once, then runs `Task_Loop()` forever.
3. `Task_Init()` in `User/Task/tsk_config_and_callback.cpp` registers the CAN, UART, SPI, I2C and USB callbacks, calls `chariot.Init()`, then starts timers TIM4 and TIM5.
4. Operator input: in the gimbal build, `VT13_UART_Callback` (UART6) or `DR16_UART3_Callback` parses a packet and calls `chariot.TIM_Control_Callback()`, whose code is in `User/Interaction/ita_chariot.cpp`.
5. TIM4 (named 100 us) updates the IMU on the gimbal board. TIM5 (1 ms) runs the online checks, then, after 2000 ticks, the control calculation and CAN/UART sending. USB to the onboard computer goes every 5 ticks. All in `tsk_config_and_callback.cpp`.
6. Gimbal: `Class_Gimbal` in `User/Chariot/crt_gimbal.cpp` takes targets from the operator or the onboard computer (`Gimbal_Control_Type_MINIPC`), limits pitch, and runs angle and speed PID on IMU feedback.
7. Shooter: `Class_Booster` in `User/Chariot/crt_booster.cpp` runs a shot-detection state machine and a jam state machine, then speed PID for two friction wheels and speed or angle PID for the feeder wheel.
8. Board link on CAN2, in `ita_chariot.cpp`: ID `0x77` carries X/Y speed, spin rate, pitch and a flag byte to the chassis. ID `0x88` returns robot ID, game stage, heat limit and cooling rate.
9. Chassis: `CAN_Chassis_Rx_Gimbal_Callback()` in `ita_chariot.cpp` rotates the speed command by the yaw encoder angle. `Class_Tricycle_Chassis` in `crt_chassis.cpp` computes four wheel speeds, runs PID, then applies the power limit.
10. Operator screen: on the chassis board, `Task_Loop()` copies state into `JudgeReceiveData`, and `GraphicSendtask()` in `User/Device/dvc_GraphicsSendTask.cpp` draws it through the referee system on UART6.

## Read in this order

| File | What is there |
|---|---|
| [`User/Congfig/config.h`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Congfig/config.h) | Compile switches: board role, power limit method, speed ramp, VT13 or DR16 receiver. The folder name is misspelled in the repository. |
| [`User/Task/tsk_config_and_callback.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Task/tsk_config_and_callback.cpp) | Real entry point: `Task_Init()`, `Task_Loop()`, the timer tasks, and every CAN ID to motor mapping. |
| [`User/Interaction/ita_chariot.h`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Interaction/ita_chariot.h) | `Class_Chariot`, which owns all subsystems, plus sensitivities, `Reference_Angle` and the state flags. |
| [`User/Interaction/ita_chariot.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Interaction/ita_chariot.cpp) | Operator control logic, the link between the two boards, and the receiver-offline state machines. |
| [`User/Chariot/crt_chassis.h`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_chassis.h) | Chassis class, wheel size and body dimensions, speed limits. |
| [`User/Chariot/crt_chassis.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_chassis.cpp) | Wheel motor IDs and gains, wheel speed equations, supercapacitor and power limit calls. |
| [`User/Chariot/crt_gimbal.h`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_gimbal.h) | Yaw and pitch motor classes, pitch angle limits, gravity compensation constants. |
| [`User/Chariot/crt_gimbal.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_gimbal.cpp) | Gimbal motor IDs, PID gains, IMU axis signs, target selection. |
| [`User/Chariot/crt_booster.h`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_booster.h) | Shooter modes, torque thresholds, friction wheel and feeder wheel speeds. |
| [`User/Chariot/crt_booster.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Chariot/crt_booster.cpp) | Shot detection, jam clearing, single, five-shot and continuous fire. |
| [`User/Device/dvc_djimotor.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Device/dvc_djimotor.cpp) | Drivers for GM6020 motors and the C610 and C620 ESCs: CAN decoding, multi-turn count, PID loops. |
| [`User/Device/dvc_dmmotor.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Device/dvc_dmmotor.cpp) | Driver for the DM J4310 motor: MIT, position-speed and speed modes. The visible robot code does not use it. |
| [`User/Device/dvc_GraphicsSendTask.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Device/dvc_GraphicsSendTask.cpp) | Operator screen drawing: lines, rectangles, circles, text, numbers and referee frame packing. |
| [`User/Device/dvc_serialplot.cpp`](https://github.com/ZLLCmosasaurus/RMUC-2025/blob/eaeaaf9573b2b947c92a7971228b88b2c89745fd/User/Device/dvc_serialplot.cpp) | Serial plotting and `name=value#` parsing for live tuning. |
| [`Core/Src/`](https://github.com/ZLLCmosasaurus/RMUC-2025/tree/eaeaaf9573b2b947c92a7971228b88b2c89745fd/Core/Src) | STM32CubeMX peripheral set-up: CAN, DMA, GPIO, I2C, SPI, clock. |
| [`MDK-ARM/`](https://github.com/ZLLCmosasaurus/RMUC-2025/tree/eaeaaf9573b2b947c92a7971228b88b2c89745fd/MDK-ARM) | Keil and EIDE project files. Its `.pack` folder is a vendor copy of the STM32F4 pack and can be skipped. |

## To run it on your robot

- Board role and receiver: in `config.h`, enable only one of `CHASSIS` or `GIMBAL`, and one of `USE_VT13` or `USE_DR16`. Build and flash twice.
- Chassis geometry in `crt_chassis.h`: `WHELL_DIAMETER` 0.13 m, `HALF_WIDTH` and `HALF_LENGTH` 0.15 m. `Speed_Resolution()` uses mecanum equations and sets motor signs. A comment names omni wheels; at 45 degrees those need a 1/sqrt(2) factor.
- Wheel gear ratio: `Class_DJI_Motor_C620::Init` in `dvc_djimotor.h` defaults to 13.933, and `crt_chassis.cpp` passes no other value. Set your own ratio there. `M3508_REDUCTION_RATIO` (13.733) is a separate constant.
- Motor IDs: wheels are CAN1 `0x201` to `0x204` on the chassis board. On the gimbal board, CAN1 has friction wheels `0x201`/`0x202`, feeder wheel `0x203` and LK6010 pitch `0x141`. Yaw is CAN2 `0x208`. Change both the `Init` calls and the callbacks.
- Yaw zero: `Reference_Angle` (0.520019531 rad) in `ita_chariot.h` is the yaw encoder angle when the chassis faces forward. Measure it again on your robot. `Offset_Angle` trims drift while spinning.
- Gimbal: set `Min_Pitch_Angle` (-21 deg) and `Max_Pitch_Angle` (35 deg) in `crt_gimbal.h`, the PID gains in `Class_Gimbal::Init()`, and the IMU axis signs in each `Transform_Angle()` to match how the board is mounted.
- Shooter: `crt_booster.h` holds `Friction_Omega` (800 rad/s), `Driver_Torque_Threshold` (5500 raw) and `Friction_Torque_Threshold` (3300 raw). `crt_booster.cpp` assumes 8 projectiles per feeder wheel turn.
- Speed limits: 4 m/s and 8 rad/s are defaults in `Class_Tricycle_Chassis::Init`. The gimbal build sets 4 m/s again in `ita_chariot.cpp`. Keep both equal, because the CAN link scales by them. The sender also hard-codes 8 rad/s for spin.

## Worth reusing

- `dvc_djimotor.cpp/.h`: classes for GM6020, C610 and C620 with online detection. Needs `alg_pid.h`, `drv_can.h` and `alg_power_limit.h`, whose code was not visible.
- `dvc_dmmotor.cpp`: DM J4310 command packing for MIT, position-speed and speed modes, plus enable and disable frames. Needs the CAN driver and math helpers.
- `Class_FSM_Antijamming` in `crt_booster.cpp`: high feeder torque for 100 ms triggers a 15 degree reverse, held 300 ms. Needs `alg_fsm.h` and the feeder motor class.
- `dvc_GraphicsSendTask.cpp`: drawing helpers for the operator screen. Needs UART6, the CRC functions and a valid robot ID from the referee system.
- `Class_FSM_Alive_Control_VT13` in `ita_chariot.cpp`: disables shooter, gimbal and chassis after about 1 s offline and restarts UART reception on errors. Tied to `Class_Chariot`.
- `dvc_serialplot.cpp`: sends variables to a plotting tool and parses tuning commands over UART. Needs the UART driver objects.

## Watch out

- Barrel heat: in `crt_booster.cpp` the cooling and heat-based feed lines are commented out. `Heat` only grows, and continuous fire uses an uninitialized `tmp_omega` if `Driver_Omega` exceeds the default. Fix before live fire.
- Spin rate on the board link: `ita_chariot.cpp` packs it as 0 to 0xFF but unpacks it as -0xFF to 0xFF, and the receiver copies 1 byte into an uninitialized 16-bit variable. Check spin speed and direction on a stand.
- Pitch on the board link: `tmp_gimbal_pitch` is a `uint8_t` but is scaled to 0x7FFF and copied as 2 bytes. The pitch shown to the operator is likely wrong.
- IMU loss on yaw: `crt_gimbal.cpp` falls back to motor feedback in deg/s with the gains used for rad/s, so the speed loop is about 57 times stiffer. The target angle also stays in the IMU frame. Expect oscillation or a yaw jump; test restrained.
- Two pitch drivers run together. The GM6020 one looks stale: it is set to `0x206` but its callback listens on `0x205`, and it compares a target in degrees with an angle in radians. The LK6010 one uses degrees throughout.
- When the chassis is disabled, `Speed_Resolution()` sets output to 0 but does not call the motor `Output()`. Whether zero reaches CAN depends on the power limit code, which was not visible. Test this with wheels off the ground.
- Misleading leftovers: `Class_Tricycle_Chassis` drives four wheels, and its three-wheel swerve constants look unused. `CharSendTask` and `GraphicsSendTask` are fully commented out. Some comments are garbled by a wrong text encoding.
- No license is stated, and file headers claim copyright for USTC-RoboWalker and ZLLC. The README is empty here. The `alg_*` and `drv_*` files and parts of `ita_chariot.cpp` were not visible, and other robots are on other branches.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
