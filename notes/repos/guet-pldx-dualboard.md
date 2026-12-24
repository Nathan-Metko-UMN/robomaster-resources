# DualBoard: gimbal-to-chassis CAN link module, PLDX (GUET), season 2027

<!-- source: https://github.com/GUET-PLDX/DualBoard -->
<!-- section: electrical/communication -->
<!-- about: C++ LibXR module by PLDX that links gimbal and chassis boards over CAN, carrying motion commands, chassis velocity, sentry decisions and 2027 referee data. -->

C++ module for the LibXR firmware library that links a gimbal board and a chassis board over CAN with fixed 8-byte frames. It carries motion commands, chassis velocity, sentry decisions and 2027 referee data. By team PLDX, Guilin University of Electronic Technology. It is one module, not a full robot firmware.

[Repository](https://github.com/GUET-PLDX/DualBoard) · C++ · PLDX (Guilin University of Electronic Technology) · 2027 · license: not stated · last change 2026-12-02

## What you need

- Two main controllers; the README names them MC02
- Classic CAN bus between the boards (CAN2 in the README), 8-byte frames
- LibXR 2.0
- xrobot 1.0.1 for static assembly (`module` with ordered `args`)
- Omni wheel chassis module (`Omni` is the documented chassis type)
- BMI088 gyro data on the chassis board
- Other modules that supply the `CMD`, `Referee` and launcher types
- Eigen matrix type for the gyro topic

## Build and run

1. Include `DualBoard.hpp` in the firmware project; the implementation, control frames, referee frame coding and sentry decision protocol are all in this header.
2. On the gimbal board, set `ROLE: DualBoardRole::GIMBAL`, `ChassisType: Omni`, `can_bus_name: can2`, `tx_id: 0x312`, `rx_id: 0x311`, `chassis: '@nullptr'` and `cmd: '@&cmd'`.
3. On the chassis board, set `ROLE: DualBoardRole::CHASSIS`, swap the IDs to `tx_id: 0x311` and `rx_id: 0x312`, and pass `chassis: '@&chassis'`.
4. The README example uses `rx_buffer_size: 256` and `offline_timeout_ms: 100`. Set the CAN transmit queue depth with `CAN.CAN2.queue_size` in the firmware project's `User/libxr_config.yaml`.
5. For xrobot 1.0.1, take parameter names and order from the constructor in `DualBoard.hpp`, since the README says the header is authoritative.
6. Flash matching versions to both boards. When rolling back, roll back both boards and the navigation computer together.

## Where things are

| Path | What is there |
|---|---|
| [`DualBoard.hpp`](https://github.com/GUET-PLDX/DualBoard/blob/master/DualBoard.hpp) | Whole module: gimbal and chassis roles, frame formats, referee fragment coding, sentry decision protocol |
| [`README.md`](https://github.com/GUET-PLDX/DualBoard/blob/master/README.md) | Chinese reference for CAN IDs, periods, scaling, topics, timeouts and constructor arguments |
| [`tests/`](https://github.com/GUET-PLDX/DualBoard/tree/master/tests) | Protocol tests that run on a PC |
| `tests/chassis_velocity_frame_test.cpp` | Tests velocity frame coding, sequence number extension and the PC-side struct layout |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/DualBoard/blob/master/CMakeLists.txt) | CMake file; its contents were not reviewed for this note |

## Good to know

- Gimbal to chassis: motion command and gimbal yaw/pitch angles every 10 ms each. Sentry decisions go out on demand on `0x331`, each sent successfully at least 5 times, and the receiver removes repeats by sequence number.
- Chassis to gimbal: velocity from wheel speeds every 4 ms on `0x32B` (scaled x1000), gyro z every 10 ms (900 LSB per rad/s), and barrel heat, muzzle speed and robot level every 20 ms.
- Motion scaling depends on mode. NAVIGATION (4) and NAVIGATION_ROTOR (6) use x1000 in m/s and rad/s, range +/-32.767. Other modes use normalized values x32767, range +/-1.
- Referee data uses the 2027 layout, version 2. Longer data is split into 7-byte pieces plus a sequence byte, and incomplete groups expire after 20 ms. The gimbal rejects referee data if layout versions differ.
- Link loss: after `offline_timeout_ms` with no control frame, the chassis zeroes its command and enters RELAX. The gimbal zeroes launcher data and gyro z when chassis frames stop. Bus-off or error-passive counts as link loss at once.
- Force feedforward travels in a separate CAN frame and expires after 30 ms, while motion expires after 100 ms. Neither frame refreshes the other.
- It depends on PLDX's own modules and topic names. Another robot needs matching `CMD`, `Referee`, chassis and launcher interfaces, and a check that its CAN IDs do not collide with the listed ones.
- The README gives no build, flash or test commands. It points to firmware examples in `User/RobotConfig/`, which is not in this repository.
- No license is stated, so ask the team before reusing the code. The README reports no measured bus load or latency.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
