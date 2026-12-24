# Code tour: RMPP: C++ robot firmware for sentries, a wheel-legged robot and a target car (NJUPT)

<!-- source: https://github.com/njupt-robomasters/rmpp -->
<!-- section: embedded/robot-code -->
<!-- about: C++ firmware from NJUPT for STM32F407 and STM32H7 boards, with apps for two sentries, a wheel-legged robot and a target car over shared control libraries. -->

Bare-metal C++ firmware with one CMake project and one app per robot, for two boards: `c_board` (STM32F407) and `mc02` (STM32H7). Apps cover an omni wheel sentry, a swerve sentry, a two-board wheel-legged robot and a target car. The apps look complete, but several values are marked as not yet tuned.

[Repository](https://github.com/njupt-robomasters/rmpp) · PoTenTial (Nanjing University of Posts and Telecommunications) · license: not stated · commit `fd0314d` of 2026-12-22 · [README notes](../repos/njupt-robomasters-rmpp.md)

## How it runs

1. Build: `app/<app>/board.cmake` sets `RMPP_BOARD`, which picks `boards/c_board` or `boards/mc02`. Each app is a CMake preset and builds to `build/<app>/rmpp.elf`.
2. Start-up: `boards/<board>/Core/Src/main.c` sets up clocks and peripherals, then calls `bsp_init()` and `app_main()`. `app_main()` never returns, and the code read for this tour uses no RTOS.
3. Main loop: `app_main()` in each `app.cpp` runs `setup()`, then polls a `Timer` and calls `loop()` at 1 kHz. A `Monitor` object measures the load.
4. Input: the receive interrupt in `boards/<board>/bsp/can.cpp` runs callbacks set by `Can::add_rx_callback()`. `loop()` updates the `VT13` or `FSi6X` remote. The sentries and `leg_up` then call `referee_loop()` and `minipc_loop()`.
5. Attitude: `gimbal_loop()`, or `loop()` in `app/leg/leg_down/app.cpp`, calls `attitude.update()`. `lib/attitude/quaternion_ekf.cpp` turns gyro and accelerometer data into a quaternion.
6. Sentry choice: `is_sentry_active()` in `app.hpp` is true in test mode, or in a match when the robot ID is 7 or 107. `app/jelly_sentry/sentry.cpp` then sets navigation goals, scanning, target lock and firing.
7. Chassis: `chassis_loop()` in `chassis.cpp` passes speed, gimbal yaw and the `SuperCap` power target to a class in `lib/robot/`. That class computes wheel currents and scales them to the power target.
8. Wheel-legged: `app/leg/leg_up` sends speed, yaw error, leg length and power in CAN frame 0x02 (`app/leg/leg_protocol.hpp`). `app/leg/leg_down` runs `ChassisLeg::update()` at 500 Hz and replies in frame 0x03.
9. Output: `send()` in `app.cpp` runs last in each loop. It spreads motor, supercapacitor, referee and USB CDC messages over a counter so each CAN bus stays within its transmit slots.
10. Operator display: `ui.init(referee_sender)` queues the layout in `lib/referee/robot_ui.cpp`. `RobotUi::update()` refreshes gauges and device colors, and `referee_sender.send()` sends them out a frame at a time.

## Read in this order

| File | What is there |
|---|---|
| [`app/test/app.cpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/app/test/app.cpp) | Empty app: the smallest example of the 1 kHz loop that every app repeats. |
| [`app/examples/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/app/examples) | One small app per feature: motor, remote, referee, attitude, USB CDC, stored values, RGB LED, buzzer. |
| [`app/dummy/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/app/dummy) | Target car: four omni wheels on N630 motors and one RMD-L-7025 yaw motor, with an FSi6X remote. The shortest full robot. |
| [`app/steer_sentry/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/app/steer_sentry) | Swerve sentry: M3508 drive, GM6020 steering, two yaw axes and one pitch axis. Tuning constants are in `chassis.hpp` and `gimbal.hpp`. |
| [`app/jelly_sentry/app.hpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/app/jelly_sentry/app.hpp) | Omni wheel sentry: remote settings, test mode and the gimbal fold logic for tunnels. |
| [`app/jelly_sentry/sentry.cpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/app/jelly_sentry/sentry.cpp) | Autonomous rules for chassis, gimbal and feeder wheel. Thresholds are in `sentry.hpp`. |
| [`app/leg/leg_protocol.hpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/app/leg/leg_protocol.hpp) | Bit layout, units and timeout of the CAN link between the two boards of the wheel-legged robot. |
| [`app/leg/leg_down/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/app/leg/leg_down) | Lower board: IMU, four DM8009 joints, two M3508 wheels, balance control and the referee relay. |
| [`app/leg/leg_up/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/app/leg/leg_up) | Upper board: VT13 remote, gimbal, feeder wheel, vision link, supercapacitor and leg length selection. |
| [`lib/robot/chassis_leg.hpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/lib/robot/chassis_leg.hpp) | Wheel-legged controller: linkage drawing, sign rules, sizes, rescue and jump states. Read it before `chassis_leg.cpp`. |
| [`lib/robot/chassis_leg_lqr.hpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/lib/robot/chassis_leg_lqr.hpp) | Generated LQR gain fits, with the robot parameters and Q and R weights they came from. |
| [`lib/robot/chassis_matrix.cpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/lib/robot/chassis_matrix.cpp) | Omni and mecanum wheel chassis: wheel speed control and force control, both with power limiting. |
| [`lib/robot/chassis_steer.cpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/lib/robot/chassis_steer.cpp) | Swerve chassis: steering control, shortest-turn wheel reversal and speed estimation. |
| [`lib/bsp/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/lib/bsp) | Board-independent interfaces such as `can.hpp`. The implementations are in `boards/<board>/bsp/`. |
| [`boards/c_board/bsp/can.cpp`](https://github.com/njupt-robomasters/rmpp/blob/fd0314d14509086b780d5dd86db61353366b5585/boards/c_board/bsp/can.cpp) | CAN driver, with the CubeMX settings, pins and interrupt priorities in the header comment. |
| [`agents/`](https://github.com/njupt-robomasters/rmpp/tree/fd0314d14509086b780d5dd86db61353366b5585/agents) | Working folder for AI tools: gain scripts, simulations, notes and buzzer tests. This is not the robot firmware. |

## To run it on your robot

- Board: set `RMPP_BOARD` in `app/<app>/board.cmake`. Pins and baud rates are in `boards/<board>/rmpp.ioc`. After adding an app, run `python tools/update_presets.py`.
- Motors: set the bus, `tx_id`, `rx_id`, `is_invert`, `offset` and `reduction` in each app's `chassis.hpp` and `gimbal.hpp`. Then update the grouped CAN frames in `send()` in `app.cpp` to match.
- Chassis: set `chassis_radius`, `wheel_radius` and `wheel_resistance` (motor line-to-line ohms) in `chassis.hpp`. `jelly_sentry` uses 0.3125 m, 0.066 m and 0.194 ohm, with a wheel reduction ratio of 15.764706.
- IMU: set `orientation`, `gyro_offset` and `gravity` where `Imu imu` is declared (`gimbal.hpp`, or `chassis.hpp` in `leg_down`). `app/examples/attitude/app.cpp` has a commented-out `imu.start_calibration()` call.
- Large yaw zero: `yaw_offset` is read from flash and is 0 until calibrated. In `steer_sentry`, set the remote to C mode and hold fn and photo; the buzzer plays `G5G5G5` when it is saved.
- Wheel-legged body: change mass, link lengths, spring force and limits in `ChassisLeg::Config` (`lib/robot/chassis_leg.hpp`). Then rerun `agents/04-leg/lqr/gen_lqr_fit.py` and replace `lib/robot/chassis_leg_lqr.hpp`.
- Sentry behavior: set the goal points, health limits, spin speeds, scan speeds and lock distance. They are in `sentry.hpp` for `jelly_sentry`, and in `chassis.hpp` and `gimbal.hpp` for `steer_sentry`.
- Remote: the `VT13` settings in `app.hpp` hold the UART number, speed limits, `exit_speed` and `feed_rate`. `jelly_sentry` uses UART 1; `leg_up` and `steer_sentry` use UART 6. `dummy` and `leg_down` use an FSi6X on UART 3.

## Worth reusing

- `lib/attitude/quaternion_ekf.cpp`: attitude filter with gyro bias estimation and no heap use, reworked from Wang Hongxi's QuaternionEKF V1.2.0. Needs Eigen, the `Attitude` base class, `Imu` and `Timer`.
- `lib/robot/chassis_leg.cpp`: five-bar leg geometry, LQR balance, fall recovery, jump and wheel power limit. Needs Eigen, `Pid`, `Timer` and the DM8009 and M3508 classes.
- `lib/robot/chassis_steer.cpp` and `chassis_matrix.cpp`: chassis control that leaves offline wheels out of the speed estimate. Need Eigen, `Motor`, `Pid` and `MotorPower`.
- `lib/referee/robot_ui.cpp`: ready-made operator display with crosshair, hit direction, gauges and a device status drawing. Needs `RefereeSender`.
- `app/leg/leg_protocol.hpp`: compact two-board CAN protocol with a 0.1 s timeout. Needs only `Can` and `Timer`.
- `agents/03-control/gimbal_response.py`: standalone Python script that prints crossover frequency, phase margin and step response for GM6020 gimbal gains.

## Watch out

- The README builds a preset named `infantry`, but the file tree has no `app/infantry` folder. Run `cmake --list-presets` to get the real names. The README flash commands also cover only the STM32F407 board.
- `steer_sentry` has test-field goal points active, with the match point commented out in `chassis.hpp`. Its large yaw motor ID, mounting and gains still need setting, its wheel reduction of 14 is provisional, and no supercapacitor is fitted.
- If the VT13 link drops during a match, the remote class keeps the last mode (`set_in_game()`), so an enabled robot stays enabled. Check this before testing with referee data that reports a match.
- On `leg_down`, a connected FSi6X remote overrides the upper board and sets the power limit to `INFINITY`. Keep that remote off for normal use.
- The LQR fit covers leg lengths of 0.11 to 0.3 m, but the high setting and `leg_max` are 0.33 m. Part of `chassis_leg.cpp` was not read for this tour, so any clamping there is unknown.
- `Can::send()` drops a frame without an error when no transmit slot is free. `c_board` has only 3 slots per bus, so adding a message to `send()` can silently lose motor commands.
- `ChassisMatrix::MECANUM` is declared private, while `OMNI` is public. A mecanum wheel app cannot name it until you move it in `lib/robot/chassis_matrix.hpp`.
- No license is stated, so ask the team before reusing code. Zero defaults can look like faults: `power_ref` starts at 0 W, the motor example has zero gains, and the `mc02` switched power outputs start off.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
