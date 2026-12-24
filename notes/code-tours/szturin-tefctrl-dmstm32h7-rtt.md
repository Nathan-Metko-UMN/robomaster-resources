# Code tour: TEFCtrl: STM32H723 robot controller template on RT-Thread (team not stated, 2026)

<!-- source: https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 firmware template on RT-Thread with a mecanum chassis task, power limiting and DJI, Damiao, Unitree and Snail motor drivers; gimbal and shooter tasks are empty. -->

C/C++ firmware for an STM32H723VGTx board on RT-Thread 5.0.2, built with Keil or CMake. As shipped it drives a four-wheel mecanum chassis with a power limit and polls one Unitree motor. Gimbal and shooter tasks are empty; IMU and referee system code is present, but no shown file starts it.

[Repository](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt) · 2026 · license: not stated · commit `c8789a1` of 2026-03-25 · [README notes](../repos/szturin-tefctrl-dmstm32h7-rtt.md)

## How it runs

1. Boot: the startup file branches to RT-Thread `entry()`, which sets up clocks and starts the main thread. `main()` in `Core/Src/main.c` runs the CubeMX `MX_*_Init()` calls, then `app_main_init()` and `rtt_app_threads_init()`.
2. `application/app_main.cpp`: `app_main_init()` starts the UART7 log, FDCAN1 (`bsp_can_init()`) and UART5 DMA reception for the remote.
3. `rtt_app_threads_init()` in the same file calls `DaemonStart()`, registers the VOFA+ command handler, then creates threads `motor` (priority 10, 1 ms), `unitree` (11, 2 ms), `uart` (12, 5 ms) and optional `microros` (15).
4. Remote input, `application/task/usart/usart_task.cpp`: the UART5 idle callback copies 25-byte WBUS frames into a ring buffer. `usart_task_proc()` reads one frame per pass and `parse_wbus_data()` fills `wbus_rc`.
5. `application/task/motor_task.cpp`: `motor_task_proc()` calls `chassis_task_proc()`, then `DJIMotor::sendAll()`. The gimbal and shooter calls are commented out.
6. `application/task/chassis/chassis_task.cpp`: `chassis_rc_input()` maps `ch3` to vx, `ch4` to vy, `ch1` to wz. Switch `SA` picks zero force, free or spinning; knob `LD` sets spin speed. `chassis_mecanum_calc()` gives four wheel speeds.
7. `chassis_motor_ctrl()` runs `Position_PID()` per wheel. `chassis_power_limit()` in `chassis_power.cpp` then estimates power from a motor model and scales the currents if the total is above the limit (80 W default).
8. `application/modules/motor/dji_motor/dji_motor.cpp`: `sendAll()` packs currents into CAN frames 0x200, 0x1FF and 0x2FF. Feedback arrives through `HAL_FDCAN_RxFifo0Callback()` in `bsp_fdcan.c`, which matches bus and ID and calls `decodeCallback()`.
9. Unitree thread, `motor_task.cpp`: `unitree_task_proc()` sends an all-zero command to one GO-M8010-6 (ID 0) on USART3 and logs its feedback every 100 cycles.
10. Debug output: every 10 ms `chassis_task_proc()` sends estimated power, measured power, limit, k1, k2 and a sawtooth to VOFA+ with `vofa_justfloat_send()`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/README.md) | Chinese overview: folders, boot sequence, thread table, build commands, driver list and checks after CubeMX regeneration |
| [`application/app_main.cpp`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/app_main.cpp) | Real application entry: board setup, thread creation and VOFA+ command hookup |
| [`application/task/motor_task.cpp`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/motor_task.cpp) | 1 ms motor loop, two unused Damiao motor objects and the Unitree test loop |
| [`application/task/chassis/chassis_task.cpp`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/chassis/chassis_task.cpp) | Mecanum chassis: motor IDs, PID gains, remote mapping, wheel equations and debug commands |
| [`application/task/chassis/chassis_power.cpp`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/chassis/chassis_power.cpp) | Model-based chassis power limit, its constants and optional online fitting (RLS) |
| [`application/bsp/can/bsp_fdcan.c`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/bsp/can/bsp_fdcan.c) | FDCAN filter, start, send, receive dispatch and `FDCANRegister()` |
| [`application/modules/motor/`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/tree/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/modules/motor) | Drivers: `dji_motor`, `dm_motor` (Damiao), `unitree_motor`, `snail_motor` (PWM), and the `motor_base.h` interface |
| [`application/task/usart/usart_task.cpp`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/usart/usart_task.cpp) | UART5 DMA reception and remote frame handling |
| [`application/modules/remote/`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/tree/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/modules/remote) | WBUS/SBUS remote parser with its own `Readme.md` (source not shown here) |
| [`application/task/imu_temp_ctrl.c`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/imu_temp_ctrl.c) | BMI088 heater control, gyro zeroing, and EKF plus Mahony attitude; not started by `app_main.cpp` |
| [`application/modules/algorithm/`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/tree/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/modules/algorithm) | PID, VOFA+ PID tuning, quaternion EKF, Kalman filter, Mahony and math helpers |
| [`application/modules/referee/`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/tree/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/modules/referee) | Referee system parser, CRC and operator UI drawing; no shown task starts it |
| application/modules/topic/ and daemon/ | Publish/subscribe messaging and software watchdog, described in the README (source not shown here) |
| application/task/gimbal/ and shoot/ | Empty init and loop functions, to be filled in |
| [`application/task/micro_ros/micro_ros_task.c`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/c8789a197ca4f5945ace544801e0c41d8a8e41f9/application/task/micro_ros/micro_ros_task.c) | Optional ROS 2 link: publisher and subscriber example with TODOs |
| [`docs/`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/tree/c8789a197ca4f5945ace544801e0c41d8a8e41f9/docs) | Notes on the RT-Thread port, the micro-ROS port and fixing files after CubeMX regeneration |

## To run it on your robot

- `chassis_task.cpp`: the chassis uses M3508 IDs 1 to 4 on `hfdcan1`, in the order left front, right front, left back, right back. Edit `chassis_motor[]` for other IDs, and the signs in `chassis_mecanum_calc()` for other mounting directions.
- `chassis_task.cpp`: set `M3508_RATIO` (19.0), `CHASSIS_HALF_TRACK` and `CHASSIS_HALF_BASE` (0.18 m each, marked as typical values). Omni wheel or swerve chassis need a new `chassis_mecanum_calc()`.
- `chassis_task.cpp`: retune `chassis_speed_pid[]` (Kp 1050, Ki 10, Kd 5, output limit 10000) and the stick scaling. The wheel speed unit is rad/s after the gearbox.
- `chassis_power.cpp`: refit `POWER_K1_INIT`, `POWER_K2_INIT`, `POWER_K3` and `K_TORQUE` for your motors; set `POWER_LIMIT_DEFAULT` (80 W) and `POWER_OFFSET_DEFAULT` (24 W). `RLS_ENABLED` fits k1 and k2 online, but only while limiting is active.
- `powermeter.c`: expects a CAN power meter with ID 0x212 sending little-endian voltage and current in 0.01 V and 0.01 A units. Change ID or decoding for another meter. The limiter works without it; the meter only feeds the VOFA+ plot and RLS.
- `bsp_fdcan.c` and `Core/Src/fdcan.c`: only FDCAN1 (PD0/PD1, 1 Mbps) gets a filter and is started. For FDCAN2 or FDCAN3, fix bit timing and FIFO sizes in CubeMX, then add filter, start and interrupt setup.
- `usart_task.cpp` and `chassis_rc_input()`: the remote is WBUS on UART5, with the comment naming an ET16S. Another remote needs a new parser, frame length `WBUS_BUFLEN` (25) and channel mapping.
- `motor_task.cpp`: set the Unitree type, UART and `motor_id`, or drop the `unitree` thread in `app_main.cpp`. The Damiao objects (IDs 0x01, 0x02) are unused examples. For the IMU, add a thread: `INS_Init()` once, then `IMU_Task()` every 1 ms.

## Worth reusing

- `chassis_power.cpp/.h`: four-wheel power limiter, credited to the HKUST ENTERPRIZE RM2024-PowerModule design. Needs current commands, target and actual speeds, plus `powermeter.c` for measured power.
- `dji_motor.cpp/.h`: M2006, M3508 and GM6020 driver with grouped sending, up to 12 motors on two buses. Depends on `motor_base.h` and `bsp_fdcan`.
- `dm_motor.cpp/.h`: Damiao driver with MIT, position, speed and hybrid modes plus register access. Depends on `motor_base.h` and `bsp_fdcan`.
- `bsp_fdcan.c/.h`: callback registration per bus and ID, up to 28 entries, with a baud-rate table for an 80 MHz FDCAN clock. Depends on STM32H7 HAL.
- `QuaternionEKF.c` and `kalman_filter.c` (author Wang Hongxi): attitude filter with gyro bias estimate. Depends on CMSIS-DSP.
- `task/simple_os/scheduler.cpp`: bare-metal periodic scheduler for up to 16 tasks, with a C interface. Needs only `HAL_GetTick()`.

## Watch out

- The debug commands `stop`, `free` and `rotate` do not hold: `chassis_rc_input()` resets `chassis_mode` from switch `SA` every 1 ms. Do not rely on `stop` as an emergency stop.
- `chassis_task.cpp` and `dji_motor.cpp` have no check for a lost remote or motor. `SA` = 0 means free mode with motors active. Any failsafe would be in `remoter_uart.c` or `daemon.c`, which were not shown; test it with wheels off the ground.
- The `RC_MAX_*` names mislead: extra factors of 5 and 15 make full stick about 40 rad/s for vx and vy and 90 rad/s for wz, not 8 and 6. The channel comment above the code is also wrong.
- GO-M8010-6 feedback looks broken: `GO_RxFrame` is 17 bytes, but the code accepts only 16-byte replies and reads the CRC from bytes 15 and 16, so the check should fail. `MError_force` appears one byte too long.
- Unitree A1 scaling looks wrong: position is sent with 16.2832 but decoded with 6.2832, and `K_W * 102400` overflows `int16_t` above about 0.32. Check against the Unitree manual before enabling torque.
- FDCAN2 has zero FIFO elements and is never started, so DJI motors on it will not work. All Damiao motors share one receive entry, so feedback is read only from the first motor's bus and `master_id`.
- The power limit is fixed at 80 W or set by the `plimit:` command; it is not read from the referee system. micro-ROS publishes zeros and only prints `cmd_vel`. `CHASSIS_FOLLOW_GIMBAL_YAW` is a placeholder.
- No license is stated for the project. `MX_GPIO_Init()` sets the two 24 V and the 5 V power control pins high at boot. After CubeMX regeneration, follow the README checks or RT-Thread may not start.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
