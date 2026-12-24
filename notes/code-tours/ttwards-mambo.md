# Code tour: Mambo: Zephyr RTOS motor, chassis and IMU module for RoboMaster boards

<!-- source: https://github.com/ttwards/mambo -->
<!-- section: embedded/frameworks -->
<!-- about: Zephyr RTOS module with motor, chassis, IMU and communication drivers, samples and simulator tests for RoboMaster boards A and C and the Damiao DM MC02. -->

Zephyr RTOS module with devicetree-based motor, wheel, chassis, IMU and communication drivers for RoboMaster boards A and C and the Damiao DM MC02. It includes samples, an app template and simulator tests. It is a driver base, not a full robot: the tree has no gimbal, shooter or referee system folder.

[Repository](https://github.com/ttwards/mambo) · license: MIT per README badge; no license file seen · commit `86affbd` of 2026-12-22 · [README notes](../repos/ttwards-mambo.md)

## How it runs

1. Build: an app picks a board from `boards/`, and devicetree nodes describe its motors, wheels and chassis. Each driver creates its devices at compile time, e.g. `DT_INST_FOREACH_STATUS_OKAY(CHASSIS_INIT)` in `drivers/chassis/chassis.c`.
2. Start-up: `samples/chassis/src/main.c` disables the chassis, calls `IMU_Sensor_trig_init`, enables the chassis, sets the IMU callback and requests heading 0. This sample is the best end-to-end example.
3. IMU start: `lib/ares/ekf/imu_task.c` turns on the heater (target 50 C), averages up to 600 samples, corrects them with bias stored in flash, computes the first attitude, starts the quaternion EKF and enables the data-ready triggers.
4. IMU run: `IMU_Sensor_trig_handler` in `lib/ares/ekf/imu_task.c` runs an EKF predict on gyro data and a measurement update on accelerometer data, then calls the app callback with `QEKF_INS`.
5. Operator input: thread `console_feedback` in `samples/chassis/src/main.c` reads SBUS channels 3, 1 and 0 every 20 ms and calls `chassis_set_speed` and `chassis_set_gyro`. Despite its name, it prints nothing.
6. Chassis loop: an 8 ms timer wakes `chassis_thread_entry` in `drivers/chassis/chassis.c`. It limits linear acceleration, runs the heading PID if angle control is on, and clamps the turn rate to `max_gyro`.
7. Wheel split: `cchassis_resolve` in `drivers/chassis/chassis.c` turns body speed and turn rate into a speed and angle per wheel for `wheel_set_speed`. In static mode at near-zero speed it calls `wheel_set_static` instead.
8. Wheel to motor: `drivers/wheel/mecanum.c` projects the requested speed using `angle_offset`, converts it to rpm with the wheel radius and `free_angle`, and calls `motor_set_speed`. The swerve wheel driver exists but its source was not shown.
9. CAN output: `drivers/motor/common/motor_can_sched.c` queues frames in 4 priority levels per bus on a 1000 Hz tick, tracks replies and counts drops. The brand drivers that build the frames, such as `drivers/motor/dji/`, were not shown.
10. Host link (separate sample): `samples/communication/ares_communication/src/main.c` uses `ares_bind_interface` to bind the `dual` protocol to USB bulk, and to UART if enabled, then sends a remote call and a sync packet every second.

## Read in this order

| File | What is there |
|---|---|
| [`Documents/README.md`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/Documents/README.md) | Documentation index; the README also links module, API and devicetree references in `Documents/` |
| [`samples/motor/dji_m3508_demo/src/main.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/samples/motor/dji_m3508_demo/src/main.c) | Smallest useful motor app: enable, zero, 100 rpm for 10 s, stop, turn to 180 degrees, repeat |
| [`samples/chassis/src/main.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/samples/chassis/src/main.c) | Full chain example: SBUS receiver, IMU and chassis driver |
| [`include/zephyr/drivers/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/include/zephyr/drivers) | Public driver headers used by apps: motor, chassis, wheel, pid, sbus |
| [`dts/bindings/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/dts/bindings) | Devicetree properties allowed for each motor, wheel, chassis, PID and sensor node |
| [`drivers/chassis/chassis.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/chassis/chassis.c) | Chassis thread, acceleration limit, heading control and per-wheel speed split |
| [`drivers/chassis/chassis.h`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/chassis/chassis.h) | Macros that turn devicetree chassis properties into the config struct |
| [`drivers/wheel/mecanum.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/wheel/mecanum.c) | Mecanum wheel speed and hold-position driver; the folder also holds the other wheel code |
| [`drivers/motor/common/motor_can_sched.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/motor/common/motor_can_sched.c) | Shared CAN transmit scheduler with priorities, reply tracking, retries and statistics |
| [`drivers/motor/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/motor) | One folder per motor family: `dji`, `dm`, `gq`, `la_yinshi`, `lk`, `mi`, `robstride`, `vesc` |
| [`lib/ares/ekf/imu_task.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/lib/ares/ekf/imu_task.c) | IMU start-up, heater control, bias loading and EKF updates |
| [`samples/IMU/IMU_Calibrate/src/main.c`](https://github.com/ttwards/mambo/blob/86affbd5a9b01f08f165849bfcb42788b6488572/samples/IMU/IMU_Calibrate/src/main.c) | Accelerometer and gyro calibration app that uses up to 16 still poses |
| [`lib/ares/protocol/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/lib/ares/protocol) | Host link protocols: `dual` (sync data and remote calls), `mqttlite` (topics), `plotter` (live variables) |
| [`drivers/vcan/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/drivers/vcan) | Driver that exposes two remote CAN buses over SPI; needs the firmware in `samples/vcan/vcan_slave_demo/` on the second board |
| [`tests/native_sim/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/tests/native_sim) | Tests that run on a PC with simulated CAN, UART, motors and wheels |
| [`template/`](https://github.com/ttwards/mambo/tree/86affbd5a9b01f08f165849bfcb42788b6488572/template) | New app template; `template/src/main.c` was empty in the source shown |

## To run it on your robot

- Board: pick the target with `west build -b`: `robomaster_board_a`, `robomaster_board_c` or `dm_mc02`. Any other controller needs a new folder under `boards/`.
- Motors: set the bus and CAN IDs (`tx_id` and `rx_id`, or `id` on some brands) in your app's devicetree files. Allowed properties are in `dts/bindings/motor/`. Gear ratio handling was not visible in the source shown, so check it there.
- Chassis geometry: set `offset_x` and `offset_y` for each entry of the chassis node's `wheels`. `drivers/chassis/chassis.h` divides them by 10000, so one unit is 0.1 mm if you work in meters.
- Chassis limits: set `max_gyro`, `max_linear_accel` (both default to 10), `track_angle` and `angle_pid` on the chassis node, read in `drivers/chassis/chassis.h`.
- Wheels: set the wheel radius, `angle_offset`, `free_angle`, `inverse_wheel` and `wheel_motor` on each wheel node, read in `drivers/wheel/mecanum.c`.
- Remote control: SBUS channels 3, 1 and 0 and the scales 7 (drive) and 2 (turn) are hard-coded in `samples/chassis/src/main.c`.
- IMU: provide the `ares_pwm` heater entry and an `imu_temp_pid` node, then run `samples/IMU/IMU_Calibrate` on each board. Its gravity constant `G` is 9.7887; change it for your location.
- SPI to CAN bridge: `samples/vcan/vcan_slave_demo/src/main.c` fixes `spi2`, `can1`, `can2` and interrupt pin PB8. On the host, set `int_gpios`, `can_core_clock` and `can_channel` in devicetree.

## Worth reusing

- `drivers/motor/common/motor_can_sched.c` and `.h`: CAN scheduler for up to 4 buses and 24 periodic frames. Needs the Zephyr CAN API and `motor_telemetry.h`.
- `drivers/chassis/chassis.c`: wheel split and acceleration limit that count centripetal acceleration. Needs CMSIS-DSP and the repo's wheel and PID drivers.
- `lib/ares/ekf/`: quaternion EKF attitude estimate with heater control and stored calibration. Needs Zephyr sensor, PWM and flash drivers and the repo's PID driver.
- `drivers/vcan/` plus `samples/vcan/vcan_slave_demo/`: adds two CAN buses through a second board, using 192-byte SPI frames that carry up to 4 CAN frames each way.
- `lib/ares/protocol/plotter/`: sends live variables over UART for tuning. `samples/communication/plotter_demo/src/main.c` shows the set-up; needs the `lib/ares/interface/` layer.
- `tests/native_sim/motor_driver_sim/src/main.c`: simulated CAN bus with frame timing for testing motor drivers without hardware. Needs Zephyr `ztest`.

## Watch out

- Most motor demos move the motor soon after power-up with no arming step. The header of `samples/motor/dm_demo/src/main.c` says 100 RPM, but the code sends `motor_set_mit(dm_motor, 10.0f, 720.0f, 0.0)`. Clear the area first.
- Heading hold does not last in `samples/chassis/src/main.c`: `main` calls `chassis_set_angle`, but the 20 ms thread calls `chassis_set_gyro`, which sets `angleControl` to false.
- `drivers/wheel/mecanum.c` passes `free_angle` straight to `cosf`, which expects radians, but adds it to degree values elsewhere. It also subtracts `angle_offset` twice in the projection. Check wheel speeds before driving.
- Disabling the chassis is not a clear stop: in `drivers/chassis/chassis.c` the timer only stops waking the thread, and no zero command is sent there. If disabled at start-up, the thread loops with no sleep.
- `chassis_status` speeds are always 0: the wheel feedback code in `drivers/chassis/chassis.c` is commented out. Do not use them for odometry. The timer and thread also support only one chassis.
- `IMU_Sensor_trig_init` in `lib/ares/ekf/imu_task.c` logs an error and returns if `CONFIG_IMU_PWM_TEMP_CTRL` is off, so the EKF never starts without heater control.
- PID time units differ: `drivers/chassis/chassis.c` passes microseconds to `pid_calc_in`, while `lib/ares/ekf/imu_task.c` passes seconds. Integral and derivative gains cannot be copied between them.
- License is unclear: the README badge says MIT, most file headers say Apache-2.0, some files have no license header, and no license file was seen. Ask the author before redistributing.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
