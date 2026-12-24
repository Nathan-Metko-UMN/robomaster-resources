# Code tour: WHURM2027_sentry_mc02: two-board sentry firmware, Wuhan University, season 2027

<!-- source: https://github.com/Bayekq/WHURM2027_sentry_mc02 -->
<!-- section: embedded/robot-code -->
<!-- about: Wuhan University 2027 sentry firmware for two DM-MC02 boards: omni chassis control, power limiting, safety checks, EKF attitude and a board link, with no gimbal or shooter control yet. -->

FreeRTOS firmware for a sentry with one DM-MC02 board (STM32H723VG) on the chassis and one on the gimbal, built from one source tree. The four-wheel omni chassis chain, IMU attitude, board link, referee and supercapacitor tasks exist. No gimbal or shooter control module appears in the file tree.

[Repository](https://github.com/Bayekq/WHURM2027_sentry_mc02) · Luojia Fox (Wuhan University) · 2027 · license: not stated · commit `d33cfa3` of 2026-12-21 · [README notes](../repos/bayekq-whurm2027-sentry-mc02.md)

## How it runs

1. `Core/Src/main.c` enables the caches, sets up clocks and peripherals, then calls `bspInit()`, `remoteControlInit()` and `bspFdcanInit()`. With `BOARD_ROLE == 1` it also calls `Chassis_Init()`. Then it starts the scheduler.
2. `Core/Src/freertos.c` (source not shown to us) holds the task entries and priorities, according to the README. Check it to see which tasks run on which board.
3. `4_Application/INS/app_ins.cpp`: `INS_Task` runs every 1 ms. It reads the BMI088, low-pass filters acceleration, runs the quaternion EKF, removes gravity and calls `system_state.updateImu()`. Every 5 ms it runs the IMU heater PID (target 35 °C).
4. `4_Application/USB/usb_task.cpp`: `usb_task` calls `usb.Update()` every 1 ms to talk to the onboard computer. The board config places that computer on the gimbal board.
5. `4_Application/Board_link/app_board_link.cpp`: `BoardLink_Task` polls every 2 ms and sends every 10 ms over USART10. The gimbal board sends `vx`, `vy`, `wz`; the chassis board sends remote control, velocity, IMU and referee data.
6. `4_Application/Referee/app_referee.cpp`: `USART1_IRQHandler` moves DMA data into a FIFO; `referee_task` unpacks it every 10 ms. `4_Application/Supercap/app_supercap.cpp` uses the power limit and buffer energy every 1 ms.
7. `4_Application/Chassis/app_chassis.cpp`: `Control_Task` calls `Chassis_Control()`, then `osDelay(1)`. `ChassisCommandSelector::update()` in `chassis_command.cpp` picks disabled, direct remote or auto mode from the switches.
8. `chassis_controller.cpp`: `readFeedback()` merges wheel speed and IMU data and flags slipping wheels. `app_chassis.cpp` then passes device, CAN, link and temperature states to `safety::g_safety.update()`, which allows, scales or blocks output.
9. `chassis_controller.cpp`: `calculate()` runs the velocity planner, three PID loops (`vx`, `vy`, `wz`), gravity feedforward and `ForceSolver`, giving a target current in A for each wheel.
10. `app_chassis.cpp` applies `command_scale` and `g_chassisPowerManager.apply()`. `sendCurrents()` in `chassis_controller.cpp` converts A to C620 units and sends one CAN frame, ID `0x200`, on FDCAN1.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/README.md) | Build commands, board role table, source index and debugging rules (Chinese). |
| [`RM2027-LFTemplate/Makefile`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/Makefile) | Targets `board-chassis` and `board-gimbal`. One role must be chosen per call. Outputs go to `build/board_chassis/` and `build/board_gimbal/`. |
| [`RM2027-LFTemplate/Core/Src/main.c`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/Core/Src/main.c) | Start-up order, clocks and MPU setup. |
| [`RM2027-LFTemplate/Core/Src/freertos.c`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/Core/Src/freertos.c) | Task entries and priorities. Not shown to us. |
| [`RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Board_cfg/`](https://github.com/Bayekq/WHURM2027_sentry_mc02/tree/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Board_cfg) | Role configs: board IDs 9 (chassis) and 10 (gimbal), attached devices, remote source, 200 ms link timeout. |
| [`RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/lf_core.hpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/lf_core.hpp) | Shared state `LuojiaFox::system_state`, used to pass snapshots between tasks. Not shown to us. |
| [`RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/app_chassis.cpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/app_chassis.cpp) | One full chassis control cycle. Best place to start reading application code. |
| [`RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/chassis_config.hpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/chassis_config.hpp) | All chassis constants: motor IDs, sizes, limits, PID gains, planner, slip and gravity settings. |
| [`RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/chassis_controller.cpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/chassis_controller.cpp) | Feedback estimate, velocity loops, force distribution and motor output. |
| [`RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Safety/`](https://github.com/Bayekq/WHURM2027_sentry_mc02/tree/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Safety) | Chassis safety state machine with its own README. Source not shown to us. |
| [`RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Detect/detect.cpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Detect/detect.cpp) | Timeout checks every 10 ms for remote control, four wheels, gyro and accelerometer. |
| [`RM2027-LFTemplate/RM2027-LFCore/4_Application/Board_link/`](https://github.com/Bayekq/WHURM2027_sentry_mc02/tree/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/4_Application/Board_link) | Packed payloads and the task that exchanges state between the two boards. |
| [`RM2027-LFTemplate/RM2027-LFCore/4_Application/INS/app_ins.cpp`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/4_Application/INS/app_ins.cpp) | Attitude task, heater control and optional gyro bias calibration. |
| [`RM2027-LFTemplate/RM2027-LFCore/2_Device/`](https://github.com/Bayekq/WHURM2027_sentry_mc02/tree/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/RM2027-LFCore/2_Device) | Drivers for BMI088, DJI, DM and LK motors, remote control, referee system, supercapacitor, USB and buzzer. |
| [`RM2027-LFTemplate/tests/`](https://github.com/Bayekq/WHURM2027_sentry_mc02/tree/d33cfa325b640fefeaef0a684bf3038e50f915ee/RM2027-LFTemplate/tests) | PC tests for the safety state machine and the velocity planner. |
| [`skills/LuojiaFox/references/dm-mc02-wiring.md`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/d33cfa325b640fefeaef0a684bf3038e50f915ee/skills/LuojiaFox/references/dm-mc02-wiring.md) | DM-MC02 connector table. The README warns that some serial pin tables in the board manual differ from the schematic. |

## To run it on your robot

- Wheel motors, `chassis_config.hpp`: `kWheelMotorId` = {2, 3, 4, 1}, `kWheelDirection` = {1, 1, -1, -1}, `kChassisTxId` = `0x200`. The bus is fixed to `hfdcan1` in `chassis_controller.cpp`, also in the CAN health check in `app_chassis.cpp`.
- Geometry, `chassis_config.hpp`: `kWheelRadius` 0.050 m, `kWheelCenterDistance` 0.250 m. For mecanum or swerve, replace `ForceSolver::buildOmniDistribution()` and `OmniMotionCompensator` as used in `chassis_controller.cpp`.
- Limits and gains, `chassis_config.hpp`: `kMaxVx` and `kMaxVy` 1.0 m/s, `kMaxWz` 2.0 rad/s, `kPidVxKp` and `kPidVyKp` 25, `kPidWzKp` 4, planner acceleration 1.5 m/s² and jerk 12 m/s³.
- Motor and power model: `kWheelTorquePerAmp` 0.150 and `kWheelTorqueMax` 2.5 in `chassis_config.hpp`; `kDefaultC620Coefficients` in `alg_power_control.cpp`. The M3508 driver defaults to the stock gearbox ratio, 3591/187.
- Supercapacitor, `supercap_config.h`: set the real `SUPERCAP_FEEDBACK_CAN_ID` and check `SUPERCAP_CAN_INDEX` (1). Power limit, `chassis_config.hpp`: check `kFallbackChassisPowerLimitW` (60 W) and `kPowerSafetyMargin` (0.90).
- IMU: check the axis indices in `ins_config.hpp` against your board mounting. The yaw gyro offset is a measured value stored in `dvc_bmi088.cpp`, so measure it again for each board.
- Boards, `board_cfg_chassis.hpp` and `board_cfg_gimbal.hpp`: IDs, attached devices and the 200 ms timeout. If you change a payload in `app_board_link.hpp`, raise `kProtocolVersion` and flash both boards.
- Remote control: `rc_protocol.cpp` supports DT7, AT9S Pro, HT8A and ET08A, chosen by `RC_TYPE` at compile time. Channel and switch numbers are fixed there; stick signs are `kRcXSign`, `kRcYSign`, `kRcWzSign` in `chassis_config.hpp`.

## Worth reusing

- `2_Device/Communication/communication_protocol.*`: byte-by-byte frame encoder and parser with CRC8 and CRC16, payload up to 128 bytes. Needs only `CRC8_CRC16`.
- `1_Middleware/Algorithm/Power/alg_power_control.*`: scales up to 8 motor currents to fit a power budget and reports if the budget cannot be met. Needs `alg_basic`.
- `2_Device/Motor`: one base class with DJI (GM6020, M3508, M2006), DM and LK motor drivers. Needs `bsp_can` and the STM32 HAL FDCAN driver.
- `1_Middleware/Algorithm/Kalman_Filter/alg_kalman_filter.cpp` and `.hpp`: Kalman filter with sizes set at run time and one allocation at init. Needs `mat_matrix` and `prf_cycle_counter`.
- `2_Device/Referee/referee.*` with `4_Application/Referee/protocol.h`: referee system parser for protocol V2.0.0. Needs `fifo`, `CRC8_CRC16` and the STM32 HAL.
- `4_Application/Chassis/velocity_planner.*`: speed, acceleration and jerk limiter with a PC test in `tests/velocity_planner_test.cpp`. Source not shown to us, so check its includes.

## Watch out

- The gimbal board config sets `has_yaw`, `has_pitch` and `has_shooter` to true, but `4_Application` has no gimbal, shooter or feeder wheel folder. You must write that control.
- The chassis starts in `CHASSIS_MODE_AUTO_VISION`, and losing the remote keeps the last mode, so it can drive on onboard computer commands with no remote. To disable it, the remote must be online with the right or left switch down.
- The supercapacitor is not set up: `SUPERCAP_FEEDBACK_CAN_ID` is `0x800`, an invalid ID used as a marker, so `supercapInit()` returns false. The safety input still counts `SUPERCAP_NOT_CONFIGURED` as available.
- Gravity compensation is enabled but outputs zero force, because `kGravityCompensationMassKg` is 0.0. Set the robot mass after weighing it.
- `referee_task` sends a sentry command frame every loop (10 ms delay), but the line that fills `sentry_cmd` from USB is commented out, so the command is always 0.
- `BMI088_Warm_Calib_Enable` is 0. If you enable it, `Window_Num` is a `uint8_t` set to 500, which wraps to 244. Calibration then needs 244 windows of 5000 samples, about 20 minutes within 0.02 °C of target.
- The chassis-to-gimbal frame is 84 bytes. At 115200 baud it takes about 7.3 ms of the 10 ms send period, so there is little room for more fields. The README also warns against printing logs on USART10.
- No license is stated for the repository. Only the matrix module has an MIT license (from SJTU). USB and referee files carry Polarbear copyright headers, and `app_referee` carries a DJI one. Ask before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
