# Code tour: Meta-Embedded: multi-robot ChibiOS firmware, Meta Team (ZJU-UIUC), season 2024

<!-- source: https://github.com/Meta-Team/Meta-Embedded -->
<!-- section: embedded/robot-code -->
<!-- about: ChibiOS firmware for the RoboMaster Type A board with targets for infantry, hero, engineer, sentry, drone and dart launcher, plus PID tuning programs and unit tests. -->

C/C++ firmware on ChibiOS/RT for the RoboMaster Board Type A, one CMake target per robot. Infantry has the fullest start-up code of the robots shown; hero and sentry have parts disabled, and drone and engineer use older interfaces. Only 69 of 245 text files were visible for this tour.

[Repository](https://github.com/Meta-Team/Meta-Embedded) · Meta (ZJU-UIUC Institute, Zhejiang University) · 2024 · license: not stated · commit `1bf0588` of 2024-07-29 · [README notes](../repos/meta-team-meta-embedded.md)

## How it runs

1. Infantry start-up: `main()` in `dev/application/vehicles/infantry/main_infantry.cpp` calls `halInit()` and `chibios_rt::System::init()`, then drives `GPIOH_POWER1_CTRL` (feeder wheel motor power) and `GPIOH_POWER2_CTRL` (UV lights) high.
2. Same file, Period 1: starts `Shell`, `BuzzerSKD`, `SDCard`, `can1` and `can2`, `CapacitorIF` (on CAN2), `Referee` and `RefereeUISKD`. Board LEDs 1 to 6 light as stages pass; LED 8 means an SD card was found.
3. AHRS (`dev/interface/ahrs/`): `main_infantry.cpp` loads the gyro bias from the SD card, or `MPU6500_STORED_GYRO_BIAS` if none is saved, starts `AHRSOnBoard` and waits for `ahrs.ready()`.
4. Motors: `main_infantry.cpp` starts `Remote`, then `CANMotorController::start()` with both CAN buses. It waits 2000 ms for the C610 ESC and friction wheels, then `InspectorI` checks gimbal and chassis feedback.
5. Period 2, schedulers (names ending `SKD`, in `dev/scheduler/`): `main_infantry.cpp` starts `GimbalSKD`, `ShootSKD` and `MecanumChassisSKD`. The README describes this layer as the threads that run control algorithms such as PID.
6. Logic layer (names ending `LG`, in `dev/logic/`): `GimbalLG`, `ShootLG` and `ChassisLG` start next, then `VisionIF` and `VisionSKD`, then the `InspectorI` and `UserI` threads. `main()` then drops to `IDLEPRIO`.
7. Chassis loop in `dev/logic/chassis_logic.cpp`: `MotionControllerThread` reads `chassis_mode` and sends vx, vy and omega to `MecanumChassisSKD::set_target()`. `GIMBAL_REF_MODE` runs a PID that turns the chassis to line up with the yaw motor.
8. Spinning (`DODGE` in `chassis_logic.cpp`): with the supercapacitor enabled, a PID on capacitor voltage sets omega, limited to 0 to 720. Without it, omega is fixed at 100.
9. Power: `CapacitorSetThread` in `chassis_logic.cpp` calls `CapacitorIF::set_power(95.0)` when power buffer minus 0.1 x chassis power is above 5.0; otherwise it sets 80% of the referee system's `chassis_power_limit`.
10. Motor output: each motor has an angle-to-velocity PID (`a2vParams`) and a velocity-to-current PID (`v2iParams`), set per robot in `can_motor_config.cpp` and run by `CANMotorController`, whose source was not visible.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Meta-Team/Meta-Embedded/blob/1bf0588cffe7463acc78d59e568265057d118da9/README.md) | Bilingual overview and annotated folder tree. Some file names in it are out of date. |
| [`dev/application/vehicles/infantry/main_infantry.cpp`](https://github.com/Meta-Team/Meta-Embedded/blob/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/infantry/main_infantry.cpp) | Best starting point: full start-up order for infantry, with the active auto-aim and inspector calls. |
| [`dev/application/vehicles/infantry/can_motor_config.cpp`](https://github.com/Meta-Team/Meta-Embedded/blob/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/infantry/can_motor_config.cpp) | Infantry motor table (CAN channel, ID, type, encoder zero) and both PID tables. The motor order is the enum in `can_motor_config.h`. |
| [`dev/logic/chassis_logic.cpp`](https://github.com/Meta-Team/Meta-Embedded/blob/1bf0588cffe7463acc78d59e568265057d118da9/dev/logic/chassis_logic.cpp) | Chassis modes: relax, chassis reference, gimbal reference, spinning; also supercapacitor power setting. |
| [`dev/logic/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/logic) | Other high-level logic (14 files), including gimbal, shooter and haptic device logic. |
| [`dev/scheduler/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/scheduler) | Control threads (15 files): CAN motors, gimbal, shooter, mecanum chassis, vision, buzzer. |
| [`dev/interface/can_motor/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/interface/can_motor) | DJI CAN motor interface and feedback classes (7 files, source not visible). |
| [`dev/interface/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/interface) | Drivers: `ahrs`, `can`, `capacitor`, `damiao_motor`, `referee`, `remote`, `vision`, `usb_com`, `sd_card`, `shell`, `rudder`, `lidar`, `oled` and others. |
| [`dev/application/param_adjusts/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/param_adjusts) | Tuning programs `pa_infantry` and `pa_hero`: set PID gains and motor targets from a serial shell. |
| [`dev/application/vehicles/hero/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/hero) | Hero: 10 motors including `SUB_PITCH`, plus `LidarIF`. Vision calls are commented out. |
| [`dev/application/vehicles/sentry/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/sentry) | Sentry with a two-motor chassis (`MOTOR_LEFT`, `MOTOR_RIGHT`). `auto_sentry/` holds a separate four-wheel motor table. |
| [`dev/application/vehicles/dart/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/dart) | Dart launcher: GM6020 yaw, two M3508 energy motors, M2006 trigger adjuster, one Damiao 4310 loader. |
| [`dev/application/vehicles/haptic_device/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/vehicles/haptic_device) | Three-motor haptic (gravity simulating) device with USB serial link and on-board AHRS. |
| [`dev/application/unit_tests/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/application/unit_tests) | Small test programs, one per module: AHRS, chassis, Damiao motor, referee system, remote, servo, USB and more. |
| [`dev/module/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/dev/module) | `kalman_filter.hpp` and `position_kalman_filter.hpp`, plus 3 other files. |
| [`config/`](https://github.com/Meta-Team/Meta-Embedded/tree/1bf0588cffe7463acc78d59e568265057d118da9/config) | CMake toolchain and compiler flags, an older Makefile, and a MIDI-to-buzzer script. |

## To run it on your robot

- Motor IDs, bus and type: `CANMotorProfile` in the robot's `can_motor_config.cpp`. Infantry wheels are M3508 on CAN2, 0x201 to 0x204; yaw is GM6020 0x205 on CAN2; pitch is GM6020 0x205 on CAN1; the feeder wheel is M2006 0x207 on CAN1.
- Gimbal zero: the fourth value of each `CANMotorProfile` row is a raw encoder value (infantry yaw 1976, pitch 3250). Read yours with the `echo_raw_angle` shell command in the `param_adjusts` programs.
- PID gains: `a2vParams` and `v2iParams` in `can_motor_config.cpp`. Each row is kp, ki, kd, i_limit, out_limit. Infantry yaw is {22, 0, 500, 0, 550} for angle and {15, 0, 5, 5000, 30000} for velocity.
- Board mounting: `ON_BOARD_AHRS_MATRIX`, `GIMBAL_ANGLE_INSTALLATION_MATRIX` and `GIMBAL_GYRO_INSTALLATION_MATRIX`. They are defined in `AHRS_PARAMS.h` for the haptic device and inside `pa_infantry.cpp` and `pa_hero.cpp` for tuning.
- Gyro bias: `MPU6500_STORED_GYRO_BIAS` is a stored default used when the SD card has no saved bias. Replace it with a value measured on your own board.
- Chassis size: `CHASSIS_WHEEL_BASE`, `CHASSIS_WHEEL_TREAD` and `CHASSIS_WHEEL_CIRCUMFERENCE` are passed to `MecanumChassisSKD::init()`. `main_infantry.cpp` includes `vehicle_infantry.h` for vehicle settings; its content was not visible.
- Optional hardware: `ENABLE_VISION`, `ENABLE_REFEREE`, `ENABLE_AHRS`, `ENABLE_CAPACITOR` and others in `hardware_conf.h`. Infantry needs referee system and supercapacitor on: `main_infantry.cpp` uses `ChassisLG::cmd_feedback`, compiled only then.
- Another board: add a folder under `dev/board_pin/` and a branch in `config/compile_options.cmake`, which accepts only `rm_board_2017` and `rm_board_2018_a`. The infantry, hero, drone and haptic mains also refuse to build without `BOARD_RM_2018_A`.

## Worth reusing

- `dev/module/kalman_filter.hpp`: template Kalman filter for N states and M sensors with fixed-size arrays. Needs only CMSIS DSP (`arm_math.h`). It has no control input term.
- `dev/module/position_kalman_filter.hpp`: estimates position and velocity from position readings with a variable time step. Needs `kalman_filter.hpp`.
- `dev/application/param_adjusts/pa_hero/pa_hero.cpp`: shell commands such as `set_pid`, `echo_pid`, `set_target_angle` and `fb_enable` for live tuning. Needs this repo's `Shell` and `CANMotorController`.
- `dev/interface/damiao_motor/`: Damiao 4310 control with MIT, position-velocity and velocity modes. Example: `dev/application/unit_tests/ut_damiao_motor/main.cpp`. Needs ChibiOS and `CANInterface`.
- `dev/interface/rudder/`: PWM servo class with an MG995 preset. Two-servo example: `dev/application/unit_tests/ut_rudder/main.cpp`. Needs the ChibiOS PWM driver.
- `config/buzzer_sound_array_generator/buzzer_sound_array_generator.py`: turns Tone.js JSON made from MIDI into frequency and duration arrays. Plain Python; input name `one.json` is fixed.

## Watch out

- No license is stated for the team's code. Bundled ChibiOS files carry Apache 2.0, but `os/common/abstractions/nasa_cfe/psp/include/cfe_psp_config.h` has a NASA notice limiting use to US government sponsored projects.
- Infantry and `pa_infantry` motor tables differ: front left is 0x201 in one and 0x202 in the other, and the friction wheel IDs are swapped. Compare both files before copying gains or testing motors.
- `motor_name` in `pa_infantry.cpp` does not match the motor enum: ID 0 prints as "yaw" but is the front left wheel. Go by the enum in `can_motor_config.h`. In `pa_hero.cpp` the names do match.
- Tuning shell checks are incomplete: `set_pid` reads seven arguments without counting them, and `set_disable_v` does not check the motor ID range. A mistyped command can read or write outside the arrays.
- `auto_sentry/can_motor_config.h` declares six motors including `YAW` and `PITCH`, but the `.cpp` tables fill only four rows, so the gimbal entries are zero. No main file for this robot was visible.
- Safety checks are switched off in places: `InspectorH::start_inspection` and the gimbal feedback check are commented out in `main_hero.cpp`, and `InspectorA::start_inspection` is commented out in `main_aerial.cpp`.
- `chassis_logic.cpp`: the spinning comment says the capacitor is held at 20 V, but `21 - capacitor_voltage` with target 2 gives 19 V. `GIMBAL_REF_MODE` and `DODGE` drive only `MecanumChassisSKD`, so swerve lacks both modes.
- Likely stale: `config/Makefile` includes `dev/board/board.mk`, but the folder is now `dev/board_pin/`. `main_engineer.cpp` uses `RoboticArmSKD` with its include commented out. `main_sentry.cpp` needs `ahrsExt` if AHRS is on, but never declares it.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
