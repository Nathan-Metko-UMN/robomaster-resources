# Code tour: RM-Tihu-Sentinel: sentry swerve chassis firmware, Tihu (Pelican), 2027 season

<!-- source: https://github.com/Kanyuuuu/RM-Tihu-Sentinel -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 FreeRTOS firmware in C++20 for a 2027 sentry swerve chassis, with odometry, slip detection, drive power limiting, and separate gimbal and shooter test apps. -->

C++20 FreeRTOS firmware for an STM32F407 board (comments refer to the DJI C board). It drives a four-module swerve chassis with 4 GM6020 steering and 4 M3508 drive motors. The chassis app covers the path from DR16 remote input to CAN motor output; gimbal and shooter exist only as separate test apps.

[Repository](https://github.com/Kanyuuuu/RM-Tihu-Sentinel) · 2027 · license: not stated · commit `b0520d7` of 2026-12-20

## How it runs

1. `Core/Src/main.c` sets up clocks, CAN1, CAN2, USART1/3/6, SPI1, I2C3, timers and the watchdog, calls `appSetup()`, then `MX_FREERTOS_Init()` and starts the scheduler.
2. `User/App/chassis_app.cpp`: `appSetup()` calls `board::initBasePeripherals()` (TIM2, both CAN buses, VOFA+ link), registers the VOFA+ commands `power.en`, `power.lim`, `odom.rst`, `beep.en`, and starts the buzzer and IMU heater.
3. `Core/Src/freertos.c` creates nine tasks. Most have `__weak` empty bodies, which files in `User/RTOS` or a test app override. Gimbal and shooter tasks stay idle in the chassis build because their `.cpp` files are empty.
4. `User/App/board.cpp`: `pollRemote()` reads DR16 frames from USART3. A frame with switch s2 out of the middle position wins over the rest of its batch, and a receive interruption clears the receiver state.
5. `User/Module/chassis_remote.cpp`: `makeCommand()` enables only with s2 in the middle. s1 up is `Spin`, middle is `Independent`, down is `XLock`. `command_arbiter.cpp` (not shown) selects the command source.
6. `User/RTOS/chassis_control_task.cpp`: every 2 ms `Chassis_Control_Task` takes the arbitrated command, reads motor feedback, IMU heading and gimbal yaw, and marks commands older than 100 ms as stale.
7. `User/Algorithm/chassis_odometry.cpp`: `ChassisOdometry::update()` integrates x, y, yaw from wheel speeds and IMU yaw, and flags wheel slip. It also runs while the chassis is in `NoForce`.
8. `User/Module/chassis.cpp`: `runControlCycle()` applies the mode and acceleration ramps, calls `solveSwerveWheel()` for each wheel, and scales all four wheels together to stay under 3.0 m/s.
9. `User/Module/chassis.cpp` runs each wheel's PID loops, then `limitDrivePower()` in `User/Control/power_limiter.cpp` can scale the four drive currents by one factor. Steering currents are not limited.
10. `Chassis::sendOutput()` packs one drive frame (CAN2) and one steering frame (CAN1) and sends them through `MotorOutputGuard` and `User/BSP/bsp_can.cpp`. Status, odometry and a heartbeat go to mailboxes for other tasks.

## Read in this order

| File | What is there |
|---|---|
| [`User/Config/chassis_config.hpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Config/chassis_config.hpp) | All chassis settings: size, motor IDs, steering zeros, PID gains, speed limits, spin, follow, power, odometry and timeouts |
| [`User/RTOS/chassis_control_task.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/RTOS/chassis_control_task.cpp) | The 2 ms chassis loop; the best place to see the whole data path |
| [`User/Module/chassis.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Module/chassis.cpp) | `Chassis` class: mode changes, velocity ramps, wheel targets, power limiting, CAN output (about 4,900 characters were cut from the text read for this tour) |
| [`User/Module/chassis_command.hpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Module/chassis_command.hpp) | `ChassisMode` and `ChassisCommand`: modes, units and reference frames |
| [`User/Module/chassis_remote.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Module/chassis_remote.cpp) | DR16 remote sticks and switches turned into a `ChassisCommand` |
| [`User/Module/SwerveModule.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Module/SwerveModule.cpp) | One steering and drive module; not shown for this tour |
| [`User/Algorithm/swerve_kinematics.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Algorithm/swerve_kinematics.cpp) | Inverse and forward swerve math, 180 degree flip choice with hysteresis, speed scaling |
| [`User/Algorithm/chassis_odometry.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Algorithm/chassis_odometry.cpp) | 2D odometry and slip detection |
| [`User/Algorithm/mahony.cpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Algorithm/mahony.cpp) | Attitude filter that trusts the accelerometer less when its reading differs from 1 g |
| [`User/Control/`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/tree/b0520d79dc76ed206758e702f524587959b8dfb1/User/Control) | `PID` with anti-windup, `ramp` helpers and the drive power limiter |
| [`User/BSP/`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/tree/b0520d79dc76ed206758e702f524587959b8dfb1/User/BSP) | CAN, SPI and UART wrappers; `can_bus.hpp` has `ICanBus` and the lock-free `CanMailbox`; the I2C files are empty |
| [`User/Device/`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/tree/b0520d79dc76ed206758e702f524587959b8dfb1/User/Device) | Drivers for GM6020, M3508, M2006, DM4310, DrEmpower joints, DR16 receiver and BMI088 IMU |
| [`User/App/`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/tree/b0520d79dc76ed206758e702f524587959b8dfb1/User/App) | `board.cpp` (hardware objects) and one `appSetup()` per firmware: chassis, step test, swerve tuning, gimbal test, shooter test |
| [`User/Config/gimbal_config.hpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Config/gimbal_config.hpp) | Settings for the three-axis gimbal test: pitch DrEmpower, yaw GM6020, folding roll DM4310 |
| [`User/Config/shooter_config.hpp`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/User/Config/shooter_config.hpp) | Settings for the shooter test: two M3508 friction wheels, one M2006 feeder wheel, jam handling |
| [`Core/Src/freertos.c`](https://github.com/Kanyuuuu/RM-Tihu-Sentinel/blob/b0520d79dc76ed206758e702f524587959b8dfb1/Core/Src/freertos.c) | Task list, stack sizes, priorities and the weak default task bodies |

## To run it on your robot

- Chassis size, `chassis_config.hpp`: `WHEELBASE_M` and `TRACK_WIDTH_M` (0.318 m each), `WHEEL_RADIUS_M` (0.048 m) and `DRIVE_GEAR_RATIO` (`M3508::GEAR_RATIO_P19`).
- Motor map, `MODULES` in `chassis_config.hpp`: IDs run 4, 3, 2, 1 for left front, right front, right rear, left rear. Set `steering_zero_raw`, `steering_direction` and `drive_direction` for every wheel.
- Bus wiring, `chassis_config.hpp`: `STEERING_BUS` is CAN1 and `DRIVE_BUS` is CAN2. Pins are in `Core/Src/can.c`: CAN1 on PD0/PD1, CAN2 on PB5/PB6.
- Gains, `chassis_config::control`: `DRIVE_SPEED` 21/1/0, `STEERING_SPEED` 25/10/0, `STEERING_ANGLE` 50.5/0/0.20 (kp/ki/kd). Any wheel can override them in its `SwerveModuleConfig`.
- Limits, `chassis_config.hpp`: 3.0 m/s wheel and stick speed, 3.0 m/s^2 linear and 6.0 rad/s^2 yaw acceleration, 10.5 rad/s stick yaw rate. Spin base speed is only 1.0 rad/s, with 1.0 rad/s of stick trim.
- Power model, `chassis_config::power::CONFIG`: 20 A full scale, 0.30 ohm, 3 W static, 100 W default limit. Comments call these starting values from the DJI manual. It assumes steering motors do not count toward chassis power. Fit it on the robot.
- Gimbal test, `gimbal_config.hpp`: pitch ID 7, yaw ID 1, roll IDs 0x01/0x11, all on CAN1. Measure `ZERO_DEG`, `ZERO_RAW`, pitch limits (-15 to +20 degrees) and roll crank angles. Set `ENABLE_ANGLE_LIMIT` to true if yaw has no slip ring.
- Shooter test, `shooter_config.hpp`: friction wheels are IDs 1 and 2, the feeder wheel is ID 3, on CAN1. Check the directions, `LOW_RPM` 2500, `HIGH_RPM` 5500 and `MAX_ROTOR_RPM` 9000 for the feeder motor.

## Worth reusing

- `User/Control/power_limiter.cpp`: solves a quadratic for one current scale over four drive motors. Uses only the C++ standard library.
- `User/Algorithm/swerve_kinematics.cpp`: swerve math for four wheels plus a least-squares body speed with residual. Uses only the C++ standard library.
- `User/Algorithm/chassis_odometry.cpp`: odometry and slip detection. Needs `swerve_kinematics.hpp` and `heading_sample.hpp`.
- `User/BSP/can_bus.hpp`: `CanMailbox` passes the latest frame from interrupt to task without locks, and `ICanBus` hides the hardware. Uses only the C++ standard library.
- `User/Device/DM4310.cpp` and `DrEmpower.cpp`: build and parse CAN frames for Damiao and DrEmpower joints. They need only `can_bus.hpp`.
- `User/Control/pid.cpp` and `ramp.hpp`: PID with output-aware anti-windup, and 1D and 2D rate limiters. Use only the C++ standard library.

## Watch out

- Drive power limiting is off at start-up (`ENABLED_BY_DEFAULT = false`). It is switched on with the VOFA+ command `power.en=1`.
- The chassis task shown sets no referee system power data. `buffer_valid` stays false, so an enabled limiter uses 90% of the set limit and the 35 J buffer loop does nothing.
- Gimbal yaw and the left rear steering motor are both GM6020 ID 1 on CAN1, and steering uses IDs 1 to 4. Compile-time checks cover each group separately. Give yaw an ID from 5 to 7 before combining gimbal and chassis.
- Comments can be out of date. `WHEEL_RADIUS_M` is described as not yet set but is 0.048 m, and `chassis_step_app.cpp` mentions 2 and 10 degree limits while the code uses 5 and 15.
- The wheelbase and track width are marked as placeholders to confirm on the assembled robot.
- In builds that do not override `Safety_Monitor_Task`, the weak version in `freertos.c` feeds the watchdog every 50 ms without checking other tasks, so a control task that stays blocked would not cause a reset.
- `FollowGimbal` falls back to `NoForce` without a gimbal yaw sample under 50 ms old, and the remote code never selects it. `VelocityClosedLoop` and `AutoCalibrate` are reserved names only.
- The README text supplied was empty and no license is stated, so ask the authors before reusing code. `CMakeLists.txt`, `AGENTS.md`, `SwerveModule.cpp`, the arbiter, and the IMU, comm and safety tasks were not shown here.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
