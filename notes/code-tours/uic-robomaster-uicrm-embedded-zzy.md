# Code tour: UICRM-Embedded: shared C++ robot firmware, UIC RoboMaster (BNU-HKBU UIC), season 2026

<!-- source: https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy -->
<!-- section: embedded/robot-code -->
<!-- about: C++ FreeRTOS firmware from UIC RoboMaster with shared STM32 board support, device examples and separate programs for hero, sentry, dart launcher and other robots. -->

C++ firmware on FreeRTOS for STM32 F1, F4 and H7 boards, with shared drivers, small examples and one program per robot. Hero, sentry, dart and several named robots have programs. This tour rests on 39 of 251 text files; `Cakey` is the only robot whose task files were seen, and the shared driver sources were not.

[Repository](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy) · Navigator (Beijing Normal-Hong Kong Baptist University) · 2026 · license: GPL-3.0 · commit `9f5bada` of 2026-03-29

## How it runs

1. Boot: `boards/base/<board>/Core/Src/main.c` sets clocks, calls the `MX_*_Init` peripheral functions, then `MX_FREERTOS_Init` and `osKernelStart`. The code that calls the robot program's hooks was not shown.
2. Hooks: each robot `main.cpp` defines `RM_RTOS_Init` (create devices), usually `RM_RTOS_Threads_Init` (start tasks), and `RM_RTOS_Default_Task` (debug print or main loop). Example: `programs/Cakey/src/main.cpp`.
3. Init in `programs/Cakey/src/main.cpp`: CAN, IMU, buzzer, referee system, onboard computer, remote, shooter, gimbal, chassis, UI. Devices are global pointers shared by all tasks.
4. Inputs: `programs/Cakey/src/referee_task.cpp` opens the referee system on `huart3` and the video link on `huart2`. Remote and onboard computer data come from `remote_task` and `minipc_task` (not shown).
5. Gimbal: `gimbalTask` in `programs/Cakey/src/gimbal_task.cpp` holds zero for 5000 loops, calibrates the IMU, then turns stick, mouse or auto-aim angles into targets for two 6020 motors by `remote_mode`.
6. Chassis: `chassisTask` in `programs/Cakey/src/chassis_task.cpp` rotates the drive command by the gimbal-chassis yaw difference, adds follow or spinning motion, smooths it with `Ease`, then calls `SetSpeed`, `SetPower` and `Update`.
7. Shooter: `shootTask` in `programs/Cakey/src/shoot_task.cpp` ramps two PWM friction wheels to 900, then steps a 2006 feeder wheel motor by 1/8 turn. `jam_callback` moves its target back 1/32 turn on a jam.
8. Operator screen: `uiTask` in `programs/Cakey/src/ui_task.cpp` draws mode, friction wheel, gimbal and fault messages through the referee system link. Key V redraws everything; key C clears messages.
9. Two-board robots (Hero, Sentry, DGStandard): `chassis/src/main.cpp` registers `CanBridge` callbacks 0x70 (XY), 0x71 (turn), 0x72 (power limit) and 0x73 (current power), then runs `chassis->Update()` with a 10 ms delay.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/README.md) | English setup: ARM toolchain, OpenOCD, CMake, Ninja, CLion flashing and debugging, clang-format, Doxygen |
| [`examples/DJI_Board_TypeC_general/`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/tree/9f5bada640b0e67595becd99f7e45073096da56c/examples/DJI_Board_TypeC_general) | One small program per device: motor, chassis, gimbal, referee, supercap, imu, usb and more. Start here to test hardware |
| [`examples/DJI_Board_TypeC_general/chassis/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/examples/DJI_Board_TypeC_general/chassis/main.cpp) | Smallest full chassis: four 3508 motors, mecanum wheel model, DBUS remote, kill switch on the left switch |
| [`programs/Cakey/include/config.h`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/include/config.h) | Cakey CAN IDs, chassis gains and supercapacitor IDs |
| [`programs/Cakey/src/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/src/main.cpp) | Start-up order, task creation and the serial debug screen |
| [`programs/Cakey/src/chassis_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/src/chassis_task.cpp) | Chassis setup, gimbal-relative driving, follow and spinning modes |
| [`programs/Cakey/src/gimbal_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/src/gimbal_task.cpp) | Gimbal gains, IMU calibration, manual and auto-aim targets, `check_kill` |
| [`programs/Cakey/src/shoot_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/src/shoot_task.cpp) | Friction wheel ramp, feeder wheel modes, jam handling, heat check |
| [`programs/Cakey/src/ui_task.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Cakey/src/ui_task.cpp) | Operator screen layout and offline messages |
| [`programs/Hero/`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/tree/9f5bada640b0e67595becd99f7e45073096da56c/programs/Hero) | Hero, split into `chassis/` and `gimbal/` programs joined over CAN |
| [`programs/Sentry/`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/tree/9f5bada640b0e67595becd99f7e45073096da56c/programs/Sentry) | Sentry, same two-program split |
| [`programs/Dart/src/main.cpp`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/blob/9f5bada640b0e67595becd99f7e45073096da56c/programs/Dart/src/main.cpp) | Dart launcher in one file: four friction wheels, pitch, yaw and pusher motors, SBUS remote |
| [`programs/Atlas/`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/tree/9f5bada640b0e67595becd99f7e45073096da56c/programs/Atlas) | Robot with `chassis/`, `gimbal/` and an `RM-ctrl/` folder holding `PowerCtrl`, `ShootCtrl` and `Python` |
| [`programs/Atlas_gimbal/`](https://github.com/UIC-RoboMaster/UICRM-Embedded-zzy/tree/9f5bada640b0e67595becd99f7e45073096da56c/programs/Atlas_gimbal) | Gimbal program with files dated February 2026. The part shown starts only remote and gyro tasks |
| boards/drivers/, boards/algorithm/, boards/components/ | Shared device drivers, control code and other shared modules (sources not shown) |
| boards/base/ and boards/platform/ | Per-board start-up code for DJI Type A, Type C, DM MC01, DM MC02 and F103 Nano, and per-chip code for stm32f1, f4 and h7 |

## To run it on your robot

- Motor IDs: Cakey chassis and gimbal IDs are in `programs/Cakey/include/config.h` (FL 0x202, FR 0x201, BL 0x203, BR 0x204, pitch 0x208, yaw 0x20A). The feeder wheel ID 0x207 is hard-coded in `init_shoot` in `shoot_task.cpp`.
- Reduction ratio: set per wheel with `SetTransmissionRatio`. Cakey and DGStandard use 14; Hero, Sentry and FakeSentry use 19. Edit `init_chassis` or the chassis `main.cpp`.
- Speed limits: `chassis_max_xy_speed` (2*PI*10) and `chassis_max_t_speed` (2*PI*5) in Cakey `chassis_task.cpp`, plus `SetMaxMotorSpeed` (2*PI*7 on Cakey, 2*PI*8 on Hero and Sentry).
- Gimbal gains: edit the `PID_Init_t` blocks in `init_gimbal` in `gimbal_task.cpp`. Zero offsets and travel limits come from `gimbal_init_data`, which is defined outside the files shown.
- Shooter: in Cakey `shoot_task.cpp`, change the friction wheel target 900, the PWM channels (`htim1` 1 and 4), the feeder ratio 36 and the 2*PI/8 step if your feeder wheel does not have 8 slots.
- Serial ports: UART handles differ by robot and board. Check `print_use_uart` in `main.cpp`, and `huart3` and `huart2` in Cakey `referee_task.cpp`.
- Two-board CAN link: keep the bridge ID 0x52, `CanBridgeSetTxId(0x51)` and message IDs 0x70 to 0x73 in the chassis `main.cpp` matched with the gimbal program.
- Supercapacitor: IDs 0x02e, 0x02f and 0x030, 24 V maximum, 150 W charge and 250 W discharge are set in Cakey `init_chassis` and in the Hero and DGStandard chassis `main.cpp`.

## Worth reusing

- `examples/` programs as bench tests for one motor, sensor or link. They need the matching board folder and the shared `boards/` libraries.
- `control::Chassis` with `chassis_t`: mecanum wheel drive with optional supercapacitor. Needs four `MotorCANBase` motors; see the chassis examples for setup.
- `communication::CanBridge`: callback-based messages between two boards over CAN. See the `can_bridge` examples and the Hero chassis `main.cpp`.
- `RefereeCanProtocol`: passes referee system data between boards over CAN. Shown in `examples/DJI_Board_TypeA_general/referee_bridge/main.cpp`; needs `CanBridge`.
- Cakey `ui_task.cpp`: working layout for operator screen items such as `ChassisGUI`, `GimbalGUI` and `DiagGUI`. Needs `UserInterface` and `Referee`.
- `jam_callback` in Cakey `shoot_task.cpp`: short feeder wheel jam recovery. Needs a motor PID with `ErrorHandle` enabled and `RegisterErrorCallback`.

## Watch out

- Barrel heat limit is disabled on Cakey: `shoot_task.cpp` sets `heat_buffer = -100` and comments out the referee reading, so the overheat stop does not trigger at normal limits.
- Cakey `chassisTask` uses `break` on `REMOTE_MODE_KILL`, so the task function returns, which FreeRTOS does not allow. It may halt the whole board, not only the chassis. Fix this before driving; otherwise expect to reset the board after a kill.
- Cakey `shootTask` waits with `while (ahrs->IsCailbrated())`, though its comment says it waits for IMU start-up. The test looks inverted: it skips the wait before calibration and would block the shooter if calibration is already done.
- Loop names look swapped: speed gains are loaded under `ANGLE_LOOP_CONTROL` and angle gains under `SPEED_LOOP_CONTROL` across robots. Check `MotorCanBase` before tuning.
- `programs/Dart/src/main.cpp` has `yaw_max = 0`, which clips yaw to zero, so yaw cannot be steered. Its loop also has no remote-offline check or kill mode while the friction wheels run.
- Cakey passes `false` first to `SetPower`, while FakeSentry passes `true`. This appears to turn the power limit off; confirm in the `Chassis` source. `PITCH_PID_*` in `config.h` is not used by `gimbal_task.cpp`.
- DGStandard gimbal `main.cpp` has two endless loops. The second, which prints status and sets `gimbal_power` high, is never reached. The first also calls `dump` with a size larger than `state`.
- Cakey UI can mislead: wheel motors are always marked online and supercapacitor charge is fixed at 100%. The repository is GPL-3.0, and some board files carry separate ST license notices.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
