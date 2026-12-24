# Code tour: librm: C++17 driver and control library for STM32 and Linux, IRobot (Xidian), 2026

<!-- source: https://github.com/XDU-IRobot/librm -->
<!-- section: embedded/frameworks -->
<!-- about: C++17 library from Xidian's IRobot team with CAN, serial, motor, IMU and referee drivers plus chassis math and power limiting for STM32 and Linux. -->

A C++17 library, not a robot program: one API for CAN, serial, motors, remotes, IMUs, referee data and control math on STM32 (CubeMX, CMake) and Linux. The CAN layer and DJI and Damiao motor drivers are filled in; the direct-drive motor driver is partly unfinished. This tour saw 41 of 199 text files.

[Repository](https://github.com/XDU-IRobot/librm) · IRobot (Xidian University) · 2026 · license: MIT · commit `6fd8919` of 2026-12-03 · [README notes](../repos/xdu-irobot-librm.md)

## How it runs

1. Build: `cmake/detect_platform.cmake` sets `LIBRM_PLATFORM` to `STM32` if the CubeMX target `STM32_Drivers` exists, else to `LINUX` on a Linux system. On STM32 it also looks for a `FreeRTOS` target. Your own project supplies `main` and the tasks.
2. Include: `src/librm.hpp` pulls in the core, HAL, device drivers and modules. The `bmi088`, `ist8310` and `ws2812` drivers are included only on STM32.
3. Platform choice: `src/librm/hal/can.hpp` makes `rm::hal::Can` mean `BxCan`, `FdCan` or `SocketCan`. `src/librm/hal/serial.hpp` does the same for `rm::hal::Serial`.
4. Bus start: create the bus object, call `SetFilter()`, then `Begin()`. `bxcan.cc` and `fdcan.cc` register HAL receive callbacks; `socketcan.cc` opens the socket and starts `RecvThread()`.
5. Receive: each backend turns a frame into a `CanFrame` (`src/librm/hal/can_interface.hpp`) and calls `notify_observers()`. This runs in the receive interrupt on STM32 and in a thread on Linux. Every device sees every frame.
6. Decode: drivers inherit `CanDevice` (`src/librm/device/portable/can_device.hpp`), which registers them on the bus. Each `RxCallback()` keeps only its own IDs, stores the feedback and calls `ReportStatus(kOk)`.
7. Control: your loop reads getters such as `rpm()`, can fix zero and direction with `motor_calibrator.hpp`, and uses `chassis_fkik.hpp` for wheel speeds, `ahrs/quaternion_ekf.cc` for attitude and `pid.hpp` (not shown), all in `src/librm/modules/`.
8. Power limit: `MotorPowerModel::DistributePower()` in `src/librm/modules/motor_power_model.hpp` estimates power per motor and, if the total exceeds your limit in W, scales it and solves for new current commands.
9. Output: in `dji_motor.hpp`, `SetCurrent()` only fills a buffer and the static `SendCommand()` sends it. In `dm_motor.hpp`, `SetMitCommand()`, `SetPosition()` and `SetSpeed()` send at once.
10. Optional queue: `ThrottledCan` in `src/librm/hal/throttled_can.hpp` queues each `Write()`. Call `Process()` often: it sends at most one frame per call, under a set rate, and drops frames older than 50 ms by default.

## Read in this order

| File | What is there |
|---|---|
| [`src/librm.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm.hpp) | Master include; the quickest list of every driver and module |
| [`cmake/detect_platform.cmake`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/cmake/detect_platform.cmake) | Platform and FreeRTOS detection |
| [`src/librm/hal/can_interface.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/hal/can_interface.hpp) | `CanFrame`, `CanInterface` and the observer limit `kMaxCanObservers` = 64 per bus |
| [`src/librm/hal/stm32/`](https://github.com/XDU-IRobot/librm/tree/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/hal/stm32) | STM32 backends; `bxcan.cc` for classic CAN, `fdcan.cc` for CAN FD with bus-off recovery and a Message RAM overlap check |
| [`src/librm/hal/linux/`](https://github.com/XDU-IRobot/librm/tree/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/hal/linux) | Linux backends: `socketcan.cc` and `serial.cc` (Boost.Asio) |
| [`src/librm/hal/serial_interface.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/hal/serial_interface.hpp) | Sync and async serial read and write interfaces |
| [`src/librm/hal/throttled_can.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/hal/throttled_can.hpp) | Rate-limited priority send queue with per-second traffic statistics |
| [`src/librm/device/portable/can_device.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/device/portable/can_device.hpp) | Base class for CAN devices; its comment gives the steps for writing a new driver |
| [`src/librm/device/portable/dji_motor.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/device/portable/dji_motor.hpp) | GM6020, M3508 and M2006, plus GM6020 current mode |
| [`src/librm/device/portable/dm_motor.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/device/portable/dm_motor.hpp) | Damiao motors in MIT, speed-position and speed modes |
| [`src/librm/device/portable/referee/`](https://github.com/XDU-IRobot/librm/tree/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/device/portable/referee) | Referee system protocol versions; `protocol.hpp` lists them. The parser `referee.hpp` was not shown |
| [`src/librm/modules/chassis_fkik.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/modules/chassis_fkik.hpp) | Mecanum, four-wheel swerve, three-wheel swerve and omni wheel math |
| [`src/librm/modules/motor_power_model.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/modules/motor_power_model.hpp) | M3508 power model and chassis power sharing |
| [`src/librm/modules/ahrs/`](https://github.com/XDU-IRobot/librm/tree/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/modules/ahrs) | Attitude estimation: `quaternion_ekf.cc` (shown) and `mahony.hpp` (not shown) |
| [`src/librm/modules/rpc/rpc_fdcan_transport.hpp`](https://github.com/XDU-IRobot/librm/blob/6fd8919c83b387e8ca91194179515ca0116d4b91/src/librm/modules/rpc/rpc_fdcan_transport.hpp) | Large messages between boards over CAN FD, for `rpc_core` |
| [`docs/docs/tutorials/`](https://github.com/XDU-IRobot/librm/tree/6fd8919c83b387e8ca91194179515ca0116d4b91/docs/docs/tutorials) | 28 tutorial files; contents not shown here |

## To run it on your robot

- Platform: if detection fails, set `LIBRM_PLATFORM` to `STM32` or `LINUX` (`cmake/detect_platform.cmake`). STM32 detection depends on the CubeMX CMake target name `STM32_Drivers`.
- CubeMX: enable HAL register callbacks for CAN or FDCAN, because `Begin()` uses them. With several FDCAN ports, give each its own Message RAM range or `ValidateMessageRamLayout()` in `fdcan.cc` raises an error.
- DJI IDs: set bus, ID and `reversed` in the `DjiMotor` constructor. Feedback is 0x200 + ID for M3508 and M2006, 0x204 + ID for GM6020. The header comment says 0x205 + ID for GM6020; trust the code. M3508 IDs 5 to 8 clash with GM6020 IDs 1 to 4.
- Damiao: copy IDs, `p_max`, `v_max`, `t_max` and gain ranges from the vendor PC tool into `DmMotorSettings`. Use a unique `master_id` per motor. No mode offset is added to `slave_id`. Send `kEnable` yourself with `SendInstruction()`.
- Gear ratio: `dji_motor.hpp` returns raw rpm and encoder counts (0 to 8191) with no ratio applied. `motor_power_model.hpp` has the M3508 ratio 3591/187 and the fitted loss terms `k1`, `k2`, `constant` hard-coded; refit for other gearboxes.
- Geometry: pass your dimensions to the classes in `chassis_fkik.hpp`. Test axes first, as comments and code disagree: the code fits `vx` forward and clockwise `w` in `SteeringChassis`, but `vx` right and counterclockwise `w` in `TriSteeringChassis`.
- Attitude: give `QuaternionEkfAhrs` your real `sample_freq` (default 1000 Hz) and call `Update()` at that fixed rate. Use rad/s and m/s^2; gravity is fixed at 9.8 in `quaternion_ekf.cc`.
- Referee: choose the `RefereeRevision` for your season in `referee/protocol.hpp`: `kV164`, `kV170`, `kNewV110`, `kNewV120` or `kRm2027V100`. Field sizes differ. `kNewV120` lists radar IDs 0xA01 to 0xA06 but has no structs for them.

## Worth reusing

- `motor_power_model.hpp`: M3508 power limiting for any motor count. Needs only `typedefs.hpp` and `exception.hpp`. It cites a published XJTLU RM2023 model.
- `quaternion_ekf.cc` and `.hpp`: attitude filter that trusts the accelerometer less during acceleration. Needs Eigen, `ahrs_interface.hpp` and `utils.hpp`.
- `referee/protocol_new_v110.hpp` and `protocol_new_v120.hpp`: packed structs and command IDs. Need `protocol.hpp` and `mapbox/eternal.hpp`.
- `cansniffer.hpp` with `cli/program_can.hpp`: per-ID CAN rate and jitter, plus a command to send a frame. Needs ETL, `CanInterface` and, for the commands, `embedded_cli`.
- `throttled_can.hpp`: send queue that wraps any `CanInterface` class. Needs ETL and `throttled_prio_queue.hpp`.
- `TriSteeringChassis` in `chassis_fkik.hpp`: three-wheel swerve math with shortest-turn steering. Needs `utils.hpp`.

## Watch out

- `SteeringChassis::Forward()` uses different signs for steering angle and wheel speed on every wheel except right-front, so speeds are wrong when driving and spinning together. Fix the math before using it on a four-wheel swerve robot.
- `Forward()` in `chassis_fkik.hpp` means body speed to wheel speed. `QuadOmniChassis::Inverse()` returns `vy` with the opposite sign to `Forward()` and scales results down to 1 at most. The other chassis classes have no inverse.
- In `dji_motor.hpp`, `SendCommand()` never clears `dirty_1fe` or `dirty_2fe`; it clears `dirty_2ff` instead. After one `SetCurrent()` on a `GM6020Current`, every later call resends the last current.
- `BxCan::SetFilter()` does not shift standard IDs into the position the 32-bit filter needs; `SetFilter(0, 0)` (accept all) is the safe choice. `BxCan` sending waits forever if no mailbox frees up.
- `FdCan` silently drops a frame on bus-off, a full queue or repeated failure. Illegal lengths, or FD frames on classic CAN, call `Throw()`; a comment in `bxcan.cc` says this halts the program.
- Linux: after `SocketCan::Stop()` the receive thread keeps running and prints errors, and a second `Begin()` would crash. `Serial::Write()` ignores its timeout and may send only part of the data.
- No motor cutoff appears in the drivers shown. Getters keep the last value when a motor goes offline, so check `online_status()` and stop the outputs yourself. `device.hpp`, which should hold that logic, was not shown.
- `directdrive_motor.hpp` was tested only on P1010B_111. `GetParameter()` is a stub; `error()` never updates. `Mode` is private; set it with `SetParameter(Parameters::Mode(n))`. With no mode set, the first `Set()` sleeps and enables current mode.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
