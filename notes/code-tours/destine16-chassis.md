# Code tour: Chassis: STM32F405 firmware for a four-wheel omni wheel chassis (team unknown)

<!-- source: https://github.com/Destine16/Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F405 firmware that drives a four omni wheel M3508 chassis by remote, streams wheel and IMU data over USB, and includes Python tuning tools. -->

FreeRTOS firmware for an STM32F405 that drives a 45-degree four omni wheel chassis (M3508 motors, C620 ESCs) from a DR16 remote and streams wheel speed and IMU data over USB. Manual driving looks complete, with tuned gains and logged brake tests. Navigation cannot command motion.

[Repository](https://github.com/Destine16/Chassis) · license: MIT · commit `4a190a1` of 2026-05-09

## How it runs

1. `Core/Src/main.c` sets up clocks, GPIO, DMA, CAN1, SPI1 and USART3. `Core/Src/freertos.c` creates `chassisTask` (realtime), `rcTask` (high) and `telemetryTask` (below normal), then calls `robot_init()`.
2. `application/robot.c`: `robot_init()` clears the service modules and controller, then starts DBUS, the USB send queue and CAN. A failed start calls `Error_Handler()`, which halts the MCU.
3. `modules/remote/drv_dbus.c` collects USART3 bytes in an interrupt and wakes `rcTask`. The task decodes 18-byte frames, and `application/cmd/srv_rc.c` turns them into stick values and a requested mode.
4. `application/robot_task.c`: `StartChassisTask` runs every 1 ms. It fetches motor feedback, services the BMI088, then runs `srv_watchdog_update()` and `srv_arbiter_step()`.
5. `application/cmd/srv_arbiter.c` picks `APP_MODE_SAFE` or `APP_MODE_MANUAL`. Switch S1 up, remote silent for over 100 ms, or any wheel motor silent for over 100 ms gives SAFE, which sends zero current.
6. `application/chassis/ctrl_chassis.c` ramps and limits vx, vy and wz. `omni_chassis_kinematics.c` converts them to four wheel speeds in rad/s and scales all four down if one exceeds 28 rad/s.
7. `ctrl_chassis_execute()` adds feedforward (`k_s`, `k_v`) to one speed PID per wheel. With sticks centered and a wheel above 0.5 rad/s, it instead brakes with current = -`k_brake` * wheel speed, capped at 4000 raw.
8. `modules/motor/drv_can_motor.c` packs four currents into CAN frame 0x200. Its receive interrupt stores feedback from IDs 0x201 to 0x204, and `srv_motor.c` publishes it to the other modules.
9. `StartTelemetryTask` in `application/robot_task.c` sends wheel speeds, gyro, acceleration and status flags about every 5 ms. `protocol_nav.c` builds the 52-byte frame and `drv_nav_proto.c` queues it for USB CDC.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/README.md) | English overview: wheel IDs, axis directions, build commands, list of scripts |
| [`application/robot_def.h`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/robot_def.h) | Nearly all settings: sizes, gear ratio, speed limits, ramps, brake values, ESC IDs, timeouts |
| [`application/robot_task.c`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/robot_task.c) | The three task loops; the best place to see the whole program |
| [`application/chassis/ctrl_chassis.c`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/chassis/ctrl_chassis.c) | Wheel speed control, feedforward, active braking, motor direction signs and default gains |
| [`application/chassis/omni_chassis_kinematics.c`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/chassis/omni_chassis_kinematics.c) | Inverse and forward kinematics, plus wheel speed scaling |
| [`application/cmd/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/cmd) | `srv_rc.c` maps sticks and switch, `srv_arbiter.c` picks the mode, `srv_nav.c` is an unused-looking leftover |
| [`modules/algorithm/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/algorithm) | `pid.c`, shared types in `common_def.h`, math helpers, assert, state machine |
| [`modules/motor/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/motor) | C620 CAN frames, M3508 feedback parsing, motor state storage |
| [`modules/remote/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/remote) | `drv_dbus.c` is the receiver in use; `drv_uart_idle_dma.c` is a separate general DMA receiver |
| [`modules/imu/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/imu) | BMI088 driver: register setup in `drv_bmi088_hw.c`, DMA reads and axis mapping in `drv_bmi088_async.c` |
| [`modules/master_machine/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/master_machine) | USB observation frame: layout, CRC16 and send queue |
| [`modules/daemon/srv_watchdog.c`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/modules/daemon/srv_watchdog.c) | Collects remote and motor offline flags |
| [`application/chassis/sysid.c`](https://github.com/Destine16/Chassis/blob/4a190a1dad550b53b7c15bbe7083fabb6c616e43/application/chassis/sysid.c) | Entry to the test modes; see also `sysid_prbs.c` (random current test) and `sysid_ffid.c` (steady speed test) |
| [`tools/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/tools) | Python scripts: USB monitor, brake capture and fitting, feedforward fitting, PID tuning, IMU calibration |
| [`docs/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/docs) | Notes on architecture, control, brake tuning, IMU, telemetry and identification (contents not shown to this tour) |
| [`data/`](https://github.com/Destine16/Chassis/tree/4a190a1dad550b53b7c15bbe7083fabb6c616e43/data) | Recorded brake tests for `k_brake` 0 to 1200 and IMU calibration logs |

## To run it on your robot

- Geometry, `application/robot_def.h`: wheel radius 0.0815 m, wheel diagonal 0.425 m, gear ratio 268/17. Repeat the radius and diagonal in `tools/brake_capture.py`, which has its own copies.
- ESC IDs, `application/robot_def.h`: front left 2, front right 1, rear left 3, rear right 4. IDs must be unique and within 1 to 4, or the build stops with `#error`.
- Motor direction, `ctrl_chassis_motor_sign()` in `application/chassis/ctrl_chassis.c`: left wheels -1, right wheels +1. This assumes all output shafts point outward.
- Gains, `application/chassis/ctrl_chassis.c`: kp 116.85, ki 320.57, kd 0.178, `k_s` 425.378, `k_v` 1.14785. They come from single-wheel tests on this robot. Refit them for yours.
- Limits, `application/robot_def.h`: 1.3 m/s, 2.0 rad/s, ramps of 4 m/s^2 and 8 rad/s^2. If you raise the speeds, also raise `APP_CFG_MAX_WHEEL_SPEED_RADPS` (28); full vx, vy and wz together already need about 27.8 rad/s.
- Braking, `APP_CFG_BRAKE_K_DEFAULT` in `application/robot_def.h`: 1030 raw current per rad/s, fitted from forward-driving tests only. Retune with `tools/brake_capture.py` and `tools/brake_optimize.py`.
- Board pins, `Chassis.ioc` and `Core/`: CAN1 on PB8/PB9, SPI1 on PA5 to PA7, BMI088 chip selects PC4 and PB1, interrupts PC5 and PB0, remote on PB11. The PLL settings give 168 MHz with an 8 MHz crystal.
- IMU mounting, `modules/imu/drv_bmi088_async.c`: body x = sensor y, body y = -sensor x, z unchanged. Edit both `bmi088_parse_gyro_frame()` and `bmi088_parse_accel_frame()`.

## Worth reusing

- `modules/algorithm/pid.c`: PID with integral separation, anti-windup and a zero-speed reset. Needs only `common_math.h`.
- `application/chassis/omni_chassis_kinematics.c`: 45-degree omni wheel math in both directions. Needs `common_def.h`, `common_math.h` and the geometry macros in `robot_def.h`.
- `modules/imu/`: BMI088 driver with DMA reads, timeouts and automatic restart. Needs STM32 HAL, `hspi1`, `bsp_time.c` and the pin names in `main.h`.
- `protocol_nav.c`, `crc16.c` and `tools/nav_cdc_monitor.py`: matching encoder and receiver for the USB frame. The C side needs the `APP_CFG_NAV_*` macros in `robot_def.h`; the script needs pyserial.
- `tools/brake_analyze.py` and `tools/brake_optimize.py`: score stopping tests and fit a brake gain with a confidence interval. Need numpy, pandas and matplotlib; scipy is optional.
- `sysid_ffid.c`, `tools/ffid_dump_to_csv.py` and `tools/ffid_identify.py`: measure and fit feedforward for one wheel. Firmware part needs `sysid_internal.h` helpers, `ctrl_chassis.c` and `srv_motor.c`.

## Watch out

- Test modes skip the SAFE check. With `CHASSIS_ENABLE_EXPERIMENTS=ON`, `sysid_task_step()` runs before the mode is applied, so S1 up or a lost remote does not stop a running PRBS or FFID test. Lift the wheels.
- The code shown has no power limit, referee system or supercapacitor support. Wheel current is capped only at 10000 raw per motor. Add power limiting before using it in a match.
- BMI088 setup runs inside the 1 kHz chassis task and waits over 200 ms in `HAL_Delay()`. If the IMU drops out while driving, a restart blocks motor commands and `rcTask` for that time.
- S1 middle and down both mean MANUAL, and nothing checks that the sticks are centered. The chassis can move as soon as the remote connects. SAFE sends zero current, so the robot coasts and does not brake.
- Leftovers: `srv_nav.c` uses `APP_CFG_NAV_TIMEOUT_MS` and `drv_nav_cmd_t`, which the headers shown do not define. A comment in `ctrl_chassis.c` says braking is off by default, but `k_brake` is 1030.
- `APP_CFG_SPEED_PID_INT_LIMIT` (3000) limits summed error before `ki` is applied, so it has almost no effect. The 10000 output limit and the anti-windup logic do the real work.
- `srv_rc.c` and `srv_motor.c` share state between tasks without locks. The chassis task can interrupt `rcTask` mid-write or the telemetry task mid-read, so a command or USB frame may mix old and new values.
- Python tools: port detection covers only Linux names, so pass `-p` elsewhere. `brake_analyze.py` uses `np.trapezoid`, which needs NumPy 2.0 or newer. The file tree has no requirements file.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
