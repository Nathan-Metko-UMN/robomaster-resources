# AtomCan: XRobot CAN receiver module for the AtomF3 IMU, Vanguard (SCNU)

<!-- source: https://github.com/SCNU-Vanguard/AtomCan -->
<!-- section: embedded/drivers -->
<!-- about: C++ XRobot/LibXR module that reads an AtomF3 IMU over 1 Mbps CAN and publishes mounting-corrected Euler angles with continuous yaw, plus angular velocity. -->

A single-header C++ module for the XRobot/LibXR framework that reads an AtomF3 IMU over 1 Mbps classic CAN and publishes Euler angles and angular velocity. Made by Vanguard, South China Normal University. It is a driver only, not robot code; no robot type is named.

[Repository](https://github.com/SCNU-Vanguard/AtomCan) · C++ · VANGUARD (South China Normal University, Foshan Campus) · license: Apache-2.0 · last change 2026-12-06

## What you need

- AtomF3 IMU
- Classic CAN bus at 1 Mbps
- Main controller with a CAN peripheral supported by LibXR (no board named)
- LibXR (no version given)
- XRobot project to host the module

## Build and run

1. Wire the AtomF3 connector to the CAN bus: pin 1 CANL, pin 2 CANH, pin 3 GND, pin 4 +5V input.
2. If the bus also carries motors, use the IMU's serial shell to output only `gyro` and `eulr`, and limit the rate, for example `set_delay 4` (about 500 Hz).
3. Add `SCNU-Vanguard/AtomCan` to the `modules` list of the XRobot YAML configuration, passing `can_bus` (for example `can1`) and `ramfs`.
4. Set `can_id` to the IMU's base ID (default 48, or 0x30) and `rotation` to the mounting quaternion that aligns the sensor with the vehicle frame.
5. Subscribe to the output topics, by default `big_yaw_euler` (rad) and `big_yaw_gyro` (rad/s).
6. Use the `atom_can` diagnostic command in RamFS to check online state, packet age, and received and dropped frame counts.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/AtomCan/blob/master/README.md) | Chinese and English documentation: packet layout, parameters, topics, YAML example, wiring |
| [`AtomCan.hpp`](https://github.com/SCNU-Vanguard/AtomCan/blob/master/AtomCan.hpp) | The module source, the only C++ file listed |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/AtomCan/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/SCNU-Vanguard/AtomCan/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Each 8-byte frame packs three 21-bit unsigned fixed-point values, little-endian. Base ID + 1 carries gyro x, y, z (range +/-2000 deg/s, output in rad/s); base ID + 3 carries pitch, roll, yaw (+/-pi rad).
- The module subscribes to base ID through base ID + 4 (0x30 to 0x34 by default), so keep other devices on the bus off those IDs.
- Yaw is unwrapped into a continuous angle. If no valid frame arrives for 50 ms (default), the module goes offline, resets the unwrapping and publishes zero angular velocity once. Controllers should handle that yaw reset.
- The CAN interrupt passes frames to a high-priority thread through a 16-slot ring buffer. When the buffer is full, new frames are dropped and counted. The default thread stack setting is 1536.
- The default topic names refer to a "big yaw" axis. Rename them with `euler_topic_name` and `gyro_topic_name` for any other use.
- Only gyro and Euler angle frames are documented as decoded. The README lists no accelerometer or quaternion output topic.
- The README gives no standalone build or flash steps, supported board list, LibXR version, or test results. It assumes a working XRobot project.
- The repository was created and last changed on 2026-12-06 and had 0 stars, so there is no sign yet of outside use.
- Licensed under Apache-2.0. The library index also lists AtomUart, a companion driver that reads the same IMU over 2 Mbps UART.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
