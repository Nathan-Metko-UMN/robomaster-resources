# Code tour: XDU-IRobot embedded-2026: shared STM32F407 firmware for many robots (season 2026)

<!-- source: https://github.com/XDU-IRobot/embedded-2026 -->
<!-- section: embedded/robot-code -->
<!-- about: Xidian IRobot 2026 C board firmware: shared gimbal, chassis and shooter controllers with separate drone, sentry, dart launcher, omni wheel car and test gimbal targets; several are unfinished. -->

C++ firmware for the STM32F407 RoboMaster C board: one CMake target per unit, shared controllers in `app/common`. The drone, test and recruiting-task gimbals and the omni wheel car drive motors. The swerve infantry targets are stubs, the old sentry has its motor send calls commented out, and the dart launcher sequence is unfinished.

[Repository](https://github.com/XDU-IRobot/embedded-2026) · IRobot (Xidian University) · 2026 · license: not stated · commit `1c787b3` of 2026-04-22 · [README notes](../repos/xdu-irobot-embedded-2026.md)

## How it runs

1. Start-up: `main()` in `Core/Src/main.c` sets up clocks, CAN1/2, SPI1, timers, UARTs and USB, then calls `AppMain()`. Each folder in `app/targets/` has its own `AppMain()`, and the CMake target you build decides which one is linked.
2. Set-up: `AppMain()` in the target's `main.cc` creates global objects such as `globals`, `gimbal` or `dart_rack`. Their init functions create the CAN, serial, motor, IMU and remote objects from `librm` and, in most targets, set the PID gains.
3. Timing: `TimerTask` (`app/common/timer_task.hpp`) runs `MainLoop()` in the TIM13 interrupt. `omni_target` and `steer_infantry_gb` set 1 kHz; `drone_gb`, `old_sentry`, `test_gb` and `algorithm_enroll_test` set 500 Hz; the other two keep the CubeMX setting.
4. Slower work: the 500 Hz targets call `SubLoop500Hz()` to `SubLoop10Hz()` on every tick. Each slower one checks a counter (`time % 2`, `5`, `10`, `50`) before acting. See `app/targets/test_gb/main.cc`.
5. Inputs: most loops read the BMI088 IMU into `MahonyAhrs` for attitude, and the DR16 remote switches choose the mode. See `RCStateUpdate()` in `app/targets/test_gb/main.cc` or the switch watchers in `app/targets/omni_target/main.cc`.
6. Auto-aim input: `test_gb` takes yaw and pitch over CAN (`app/common/aimbot_comm_can.cc`, receive ID 0x170) or USB. The USB code shown for `drone_gb` and `dart_rack` uses frames that start with 0x55 and end with 0xFF (`Usb.cc`, `usb.cc`).
7. Control: most targets call `SetTarget()` and `Update()` on a class in `app/common/controllers/`; `dart_rack` runs its own speed PIDs. Gimbals and swerve steering run a position PID into a speed PID; wheels and friction wheels run speed PIDs.
8. Test gimbal extra: `GimbalMovePIDUpdate()` in `app/targets/test_gb/Gimbal.cc` converts world-frame targets to motor angles with `Gimbal_Solver_WithRoll`, then adds yaw speed feedforward.
9. Output: values from `output()` go to DJI motors through `SetCurrent()` and `DjiMotor<>::SendCommand()`. Damiao motors (`DmMotor`, MIT mode) get torque only through `SetPosition(0, 0, torque, 0, 0)`. See `app/targets/drone_gb/main.hpp`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/embedded-2026/blob/1c787b31dd1afa09a48cc5275b12bfc2686730a5/README.md) | Folder rules, branch rules, CubeMX 6.15.0 and STM32Cube FW_F4_V1.28.3 versions, links to the guides (Chinese). |
| app/targets/new_target.md, app/common/new_common_module.md | Guides for adding a target or a shared module. Contents not shown to the author of this tour. |
| [`Core/Src/main.c`](https://github.com/XDU-IRobot/embedded-2026/blob/1c787b31dd1afa09a48cc5275b12bfc2686730a5/Core/Src/main.c) | CubeMX start-up code. The only user change is the declaration and call of `AppMain()`. |
| [`app/common/timer_task.hpp`](https://github.com/XDU-IRobot/embedded-2026/blob/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/common/timer_task.hpp) | `TimerTask`: runs a callback from a hardware timer interrupt. |
| [`app/targets/omni_target/main.cc`](https://github.com/XDU-IRobot/embedded-2026/blob/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/omni_target/main.cc) | Best first read: nearly a full target in one file. Omni wheel chassis with normal, hold-spin, headless and sine test modes. |
| [`app/common/controllers/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/common/controllers) | Header-only controllers: `Gimbal2Dof`, `GimbalDoubleYaw`, `QuadOmniChassis`, `QuadSteeringChassis`, `Shoot2Fric`, `Shoot3Fric`. |
| [`app/targets/drone_gb/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/drone_gb) | Drone gimbal and shooter. Nearly all logic is in `main.hpp`; `Usb.cc` handles the vision link. |
| [`app/targets/test_gb/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/test_gb) | Test gimbal with two Damiao motors: roll compensation, feedforward, yaw sine sweep, camera trigger, CAN and USB auto-aim. |
| [`app/targets/old_sentry/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/old_sentry) | 2025 sentry: double-yaw gimbal, swerve chassis, shooter, referee data, navigation input. Its `mode_handbook.md` was not shown to the author of this tour. |
| [`app/targets/dart_rack/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/dart_rack) | Dart launcher: hardware and constants in `dart_core.hpp`, sequence in `dart_statemachine.cc`, vision input in `usb.cc`. |
| [`app/targets/algorithm_enroll_test/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/targets/algorithm_enroll_test) | Two-GM6020 gimbal made for the final task of algorithm recruiting (file dated 2025/12/10). |
| app/targets/steer_infantry_gb/, app/targets/steer_infantry_cs/ | Swerve infantry gimbal and chassis. Stubs only at this commit. |
| [`app/common/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/app/common) | Other shared code: `aimbot_comm_can`, `gimbal_solver_withRoll`, `yaw_speed_feedforward`, `encoder_counter.hpp`, buzzer, LED. |
| [`libs/librm`](https://github.com/XDU-IRobot/embedded-2026/blob/1c787b31dd1afa09a48cc5275b12bfc2686730a5/libs/librm) | Git submodule with motor drivers, IMU, remote, referee parser, PID and kinematics. Its source is not shown here. |
| [`.github/`](https://github.com/XDU-IRobot/embedded-2026/tree/1c787b31dd1afa09a48cc5275b12bfc2686730a5/.github) | Build workflows for seven targets (all except `algorithm_enroll_test`), run on pull requests to `main`, plus lint and clang-tidy scripts. |
| cmake/, openocd/, boardc.ioc | GCC and starm-clang toolchain files, debugger configurations, CubeMX project. |

## To run it on your robot

- Motor IDs and buses are set in each target's init function. Drone (`app/targets/drone_gb/main.hpp`), all on CAN1: GM6020 yaw 6, Damiao pitch {0x01, 0x07}, M3508 friction wheels 1 and 3, M2006 feeder wheel 5.
- Omni wheel car (`app/targets/omni_target/main.cc`): M3508 IDs on CAN2 are LF 4, RF 1, LB 3, RB 2. The gear ratio is the literal `19.f` in `MainLoop()`. Stick scales are 20 for x/y and 23 for rotation.
- Sentry geometry: set chassis radius `0.4714f` in `app/targets/old_sentry/main.hpp`, then `steer_init_angle_*` (encoder counts, 0 to 8191) and `front_down_yaw_angle_` (2.418 rad) in `Chassis.hpp`.
- IMU mounting: axis swaps and signs are written into each `ahrs.Update()` call. The drone also uses a pitch offset of 1.279 rad, pitch limits of 1.6 to 2.9 rad and a roll reference of 6.25 rad in `app/targets/drone_gb/main.hpp`.
- Test gimbal zero points: `Gimbal_Solver_WithRoll(-2.6441, 3.0756)` in `app/targets/test_gb/main.cc` holds yaw and pitch motor zeros. Pitch limits (-0.675 to 0.615 rad) are in `app/targets/test_gb/Gimbal.hpp`.
- Gains: retune the `SetKp()`, `SetKi()`, `SetKd()` and `SetMaxOut()` calls in each target. Controllers default to `dt = 1`, so I and D behavior changes if you change the loop rate.
- Shooter: the constructor takes projectiles per feeder wheel turn and reduction ratio, for example `{8, 36.0f}`. Friction wheel targets are 5000 (drone) and 7800 (sentry), compared directly with motor rpm.
- Dart launcher: yaw range (35.5 to 52.6 on the encoder), four yaw positions, and trigger and load encoder targets are constants in `app/targets/dart_rack/dart_core.hpp`.

## Worth reusing

- `TimerTask` in `app/common/timer_task.hpp`: fixed-rate callback from a timer interrupt. Needs STM32 HAL with timer callback registration, plus ETL.
- Controllers in `app/common/controllers/`: header-only, no hardware access. They need `rm::modules::PID` from `librm`, and the chassis classes also need its kinematics.
- `Gimbal_Solver_WithRoll` in `app/common/`: turns world-frame yaw and pitch targets into motor angles when the base is tilted. Needs Eigen, included through `librm.hpp`.
- `SineSweep` and `MultiFreqSine` in `app/targets/omni_target/sine_sweep.cc`: test signals for system identification. Standard C++ only.
- Repository layout: CubeMX code kept apart from `app/`, `add_exe_target()` in `app/add_target.cmake`, and the build action in `.github/actions/build-target/action.yml`.
- `AimbotCanCommunicator`: packs attitude, mode and muzzle speed into one 8-byte CAN frame. Needs `librm`; remove its include of `test_gb/main.hpp` first.

## Watch out

- `steer_infantry_cs` only beeps, and `steer_infantry_gb` only reads the IMU. Neither commands a motor, though the README lists both. For swerve code, read `old_sentry`.
- `old_sentry`: `SendCommand()` and the Damiao `SetPosition()` calls are commented out in `main.cc`. Restoring them brings back a shooter whose barrel heat checks are also commented out.
- `omni_target`: if any device is offline, `MainLoop()` sets the LED red and calls `chassis_controller.Enable(true)`, which can undo the no-force state. Fix this before running the car.
- Remote loss: the offline check in `drone_gb` is replaced by `if (0)`. In `test_gb`, `RCStateUpdate()` skips its switch when the remote is offline, so the last mode stays active.
- `algorithm_enroll_test` enables the gimbal by itself after 5000 cycles (10 s at 500 Hz), whatever the remote switches say. It has no build workflow in the file list.
- `drone_gb`: auto-aim mode only enables the gimbal and never uses the vision target. Switching to it from manual keeps sending the last yaw current and pitch torque. The no-force branch does not set yaw current to 0 either.
- `dart_rack`: auto mode is empty, aiming marks itself done, and the visible load step never advances to firing. The yaw set-up test uses `>=` and `<`, so its stop branch cannot run. Part of this file was not seen.
- No license is stated and no LICENSE file is listed, so ask the team before reusing code. Clone with submodules, because every target needs `libs/librm`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
