# Code tour: TR-mbed: Mbed OS robot firmware for STM32 Nucleo, Triton Robotics (UC San Diego), 2026

<!-- source: https://github.com/Triton-Robotics/TR-mbed -->
<!-- section: embedded/robot-code -->
<!-- about: Mbed OS C++ firmware for STM32 Nucleo that runs Triton Robotics' infantry, hero and sentry, with motor drivers, referee UI and a Jetson link; the engineer is a stub. -->

C++ firmware on Mbed OS for a NUCLEO_F446RE main controller. It runs the chassis, gimbal, shooter, referee UI and Jetson link of a robot. Infantry, hero and sentry have full control loops; the engineer `main()` is empty. This tour is based on part of the source: the gimbal, remote, Jetson and IMU code was not shown.

[Repository](https://github.com/Triton-Robotics/TR-mbed) · Triton Robotics (University of California San Diego) · 2026 · license: not stated · commit `5059649` of 2026-07-09 · [README notes](../repos/triton-robotics-tr-mbed.md)

## How it runs

1. Start: `main()` in `robots/Infantry/Infantry.cpp` (also `Hero.cpp`, `Sentry.cpp`) builds the robot object with a default `BaseRobot::Config` and calls `main_loop()`, which never returns.
2. Setup: `BaseRobot::main_loop()` in `core/base_robot/BaseRobot.h` registers CAN callbacks for IDs 0x201 to 0x20D on both buses, calls `DJIMotor::setCanHandlers()`, then the robot's `init()`, which starts the IMU.
3. Operator input: about every 15 ms the loop calls `remote_.update()` and `remoteRead()` in `BaseRobot.h`. This fills `jx`, `jy`, `jyaw`, `jpitch`, `omega_speed`, and the mode letters `drive` and `shot`.
4. Control tick: every 2 ms (500 Hz) `periodic()` in the robot file updates the IMU filter, reads the Jetson, and picks the chassis, gimbal and shooter targets from `drive`, `shot` and the remote mode switch.
5. Chassis: `core/subsystems/ChassisSubsystem.cpp` rotates the command by the MA4 yaw encoder angle. `setWheelSpeeds()` runs wheel PIDs, limits speed change to 100 RPM per call, and scales output to `power_limit`.
6. Shooter: `core/subsystems/ShooterSubsystem.cpp` (infantry, sentry) turns the feeder wheel for a 3-projectile burst. `HeroShooterSubsystem.cpp` runs a feeder and an indexer on fixed timings. Both check barrel heat.
7. Motor output: after each control tick, `DJIMotor::sendValues()` in `core/util/motor/DJIMotor.cpp` runs each motor's PID and sends frames 0x200, 0x1FF and 0x2FF on both CAN buses, skipping frames with no motors.
8. Motor feedback: each pass of the main loop calls `readAllCan()` in `core/util/communications/CANHandler.h`, which passes angle, speed, torque and temperature to `getCan1Feedback()` and `getCan2Feedback()`.
9. Referee system: `core/util/communications/referee/ref_serial.cpp` has a read thread that parses frames with CRC16 checks, and a write thread that updates four on-screen texts: spin, flywheel, CV and alignment.
10. Jetson link: `set_jetson_state()` in each robot file packs team color, HP, game stage, chassis speed and gimbal angles. `jetson.write()` sends them over a 115200 baud serial port on every tick.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/README.md) | Build, flash and IDE steps. Targets are `TR-Infantry`, `TR-Hero`, `TR-Sentry`, `TR-Engineer` and `TR-TestBench`. |
| [`.md/`](https://github.com/Triton-Robotics/TR-mbed/tree/5059649a45454dd9de1209dbd814bd6d0ac864f7/.md) | Setup guides for each operating system and IDE, debugger guides, and troubleshooting. |
| [`.github/workflows/build.yml`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/.github/workflows/build.yml) | Exact build commands used in CI: `mbed-tools deploy`, `mbed-tools configure -m NUCLEO_F446RE -t GCC_ARM`, then CMake. Engineer is not built. |
| [`core/base_robot/BaseRobot.h`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/base_robot/BaseRobot.h) | Base class: pin defaults, main loop, and mapping of remote, keyboard and mouse input. |
| [`robots/Infantry/Infantry.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/robots/Infantry/Infantry.cpp) | Best robot file to read first: gains, CAN IDs, mode logic and Jetson messages in one place. |
| [`robots/Hero/Hero.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/robots/Hero/Hero.cpp) | Hero version, with `HeroShooterSubsystem` and its own gains. |
| [`robots/Sentry/Sentry.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/robots/Sentry/Sentry.cpp) | Sentry version, with Jetson control of chassis and gimbal. |
| [`robots/TestBench/TestBench.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/robots/TestBench/TestBench.cpp) | Source of the `TR-TestBench` target. Contents not shown. |
| [`core/subsystems/ChassisSubsystem.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/subsystems/ChassisSubsystem.cpp) | Omni wheel kinematics, drive modes, acceleration limit and power limit. The header holds sizes and maximum speed. |
| [`core/subsystems/TurretSubsystem.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/subsystems/TurretSubsystem.cpp) | Gimbal yaw and pitch control. Contents not shown. |
| [`core/subsystems/ShooterSubsystem.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/subsystems/ShooterSubsystem.cpp) | 17 mm shooter for infantry and sentry: burst, auto and jam states. Constants are in the header. |
| [`core/subsystems/HeroShooterSubsystem.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/subsystems/HeroShooterSubsystem.cpp) | Hero shooter: two friction wheels, an indexer and a feeder, with timed steps. |
| [`core/util/motor/DJIMotor.cpp`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/util/motor/DJIMotor.cpp) | CAN driver for M3508, M2006 and GM6020 motors: ID mapping, PID modes, multi-turn angle and output limits. |
| [`core/util/algorithms/PID.h`](https://github.com/Triton-Robotics/TR-mbed/blob/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/util/algorithms/PID.h) | PID class and `PID::config`. The field order is p, i, d, output cap, integral cap. |
| [`core/util/communications/`](https://github.com/Triton-Robotics/TR-mbed/tree/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/util/communications) | CAN handler, DJI remotes, PWM input and Jetson serial. `referee/` holds the parser and `ui/` the operator screen texts. |
| [`core/util/peripherals/`](https://github.com/Triton-Robotics/TR-mbed/tree/5059649a45454dd9de1209dbd814bd6d0ac864f7/core/util/peripherals) | Drivers for the ISM330, BNO055 and MPU6050 IMUs, the MA4 encoder and OLED displays. |

## To run it on your robot

- Pins, `BaseRobot::Config` in `BaseRobot.h`: remote RX PA_10; referee PC_10 and PC_11; CAN1 PA_11 and PA_12; CAN2 PB_12 and PB_13. Robot files set the IMU I2C (PB_7, PB_8), encoder (PB_4) and Jetson serial (PC_12, PD_2).
- Chassis CAN IDs, in the constructor of each robot file: 1 to 4 on CAN1. The sentry swaps the back wheels (left back 4, right back 3). The bus and M3508 type are macros in `ChassisSubsystem.h`.
- Gimbal and shooter IDs, `turret_config` and `shooter_config` in each robot file: gimbal 7 and 8 (infantry 3 and 8). Friction wheels 2 and 4 (hero 4 and 5) on CAN2. Feeder wheel 1 on infantry, 6 on sentry, CAN2. Hero uses ID 6 on both buses.
- Chassis setup in each robot file: radius 0.22617 m and yaw encoder offset (35 infantry, 40 hero, 85.27 sentry; named ticks, used as degrees). Wheel diameter 0.146 m and `MAX_VEL` 2.92 m/s are in `ChassisSubsystem.h`. Default: omni wheels.
- Wheel gains: change `setPID(3.38, 0, 0)` in the `ChassisSubsystem.cpp` constructor. `FL_VEL_CONFIG` and the similar constants in the robot files are used only in commented-out code.
- Gimbal: set the yaw and pitch PID gains, gravity feedforward (-1200 on infantry and sentry, -500 on hero), friction terms and pitch limits (-22 to 25 degrees on infantry, -22 to 20 on the others) at the top of each robot file.
- Shooter: `FLYWHEEL_VELO` 550 rad/s, `HERO_FLYWHEEL_VELO` 450 rad/s and `NUM_BALLS_SHOT` 3 are in `ShooterSubsystem.h`. The burst angle in `ShooterSubsystem.cpp` assumes a 36:1 M2006 and 9 steps per turn.
- Gear ratios: `M3508_GEAR_RATIO` (3591/187) and `M2006_GEAR_RATIO` (36) are in `DJIMotor.h`. Only type `M3508` reports output-shaft speed; `M2006` and `M3508_FLYWHEEL` report rotor speed, in rad/s.

## Worth reusing

- `core/util/motor/DJIMotor.*`: driver for M3508, M2006 and GM6020 motors on two CAN buses. Needs `PID`, `CANHandler`, `general_functions.h` and Mbed OS.
- `core/util/communications/CANHandler.h` with `CANMsg.h`: CAN wrapper with callbacks for one ID or a range of IDs. Needs only Mbed OS.
- `core/util/communications/referee/`: referee system parser and CRC code. Needs Mbed serial and threads, `StmIO.h` and the `ui/` folder. Check its message lengths against the current protocol.
- `core/util/communications/ui/`: operator screen texts. `ui_reinit_g()` adds them again after a lost link. It takes a send function, so another serial driver can be used. Needs an Mbed `Mutex`.
- `core/base_robot/BaseRobot.h`: a small pattern for sharing one main loop and input mapping across robots. Needs `DJIRemote2`, `Referee` and `DJIMotor`.
- `estimatePowerWatts()` and the scaling in `setWheelSpeeds()` in `ChassisSubsystem.cpp`: simple power limit from motor torque feedback, with a 10 W margin.

## Watch out

- Friction wheels spin at power-on: `ShooterSubsystem::periodic()` runs them in reverse for 4 s, then forward for 1 s, even in `OFF` (infantry, sentry). In a burst, the feeder wheel's jam reversal is overwritten at once by the forward target.
- Sentry auto fire looks broken: `Sentry.cpp` sets `SHOOT` from `jetson_state.shoot_status`, but a second shooter block always runs later and overwrites it from the remote, keyboard and mouse.
- The sentry has no off mode for chassis and gimbal. Key R (`drive = 'm'`) leads to the Jetson control branch. If Jetson data is older than 500 ms, the chassis target is zero but the gimbal stays in `AIM` and returns to the manual target.
- Hero auto-aim has a unit error: `Hero.cpp` copies `desired_yaw_rads` and `desired_pitch_rads` into degree variables without conversion. `Infantry.cpp` converts them.
- Hero limits are not wired up: the shooter gets the 17 mm barrel heat, not 42 mm, and the chassis `power_limit` update is commented out, so it stays at 60 W. `HeroShooterSubsystem` also ignores the `JAM` state.
- Infantry and sentry copy the chassis power limit from the referee system. A value of 0 scales wheel output to 0, so the chassis may not drive on the bench. A heat limit below 10 turns off the barrel heat check.
- Check infantry CAN IDs: a gimbal motor and the left back wheel both use ID 3. The gimbal bus order was not visible. On a conflict, `DJIMotor` prints an error and keeps a pointer to a destroyed object.
- No license is stated. Referee code is credited to a 2021 South China University of Technology repository, and OLED files carry Adafruit BSD notices. The library index says the team now uses Zephyr RTOS.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
