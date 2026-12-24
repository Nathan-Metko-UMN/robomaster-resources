# CanfdIMU: XRobot module that sends IMU data over CAN FD, classic CAN and UART

<!-- source: https://github.com/xrobot-org/CanfdIMU -->
<!-- section: embedded/drivers -->
<!-- about: XRobot/LibXR C++ module that sends IMU acceleration, gyro, quaternion and Euler data over CAN FD, classic CAN and 1 Mbps UART every 1 to 1000 ms, with settings changeable from a console. -->

A C++ module from xrobot-org for the LibXR/XRobot framework. It takes acceleration, angular velocity, quaternion and Euler angles from other modules and sends them to other devices at a fixed period. It is not tied to one robot type and does not read a sensor or compute attitude itself.

[Repository](https://github.com/xrobot-org/CanfdIMU) · C++ · license: Apache-2.0 · last change 2026-12-01

## What you need

- LibXR (no version stated)
- One FDCAN peripheral, registered by the board support package with `XR_REGISTER`
- One UART, registered the same way; the module sets it to 1 Mbps 8N1
- A LibXR Database and a LibXR RamFS, also registered by the board support package
- Separate IMU and attitude modules that publish the four input topics
- The `xrobot` command-line tool, used to add the module instance

## Build and run

1. Add an instance to an XRobot project: `xrobot instance add xrobot-org/CanfdIMU`.
2. In the generated YAML, set `can_bus`, `uart`, `database` and `ramfs` to the names your board support package registers. The example uses `fdcan1`, `uart_imu`, `database` and `ramfs`.
3. Check that the topic names match your IMU modules. Defaults are `imu_accl` (g), `imu_gyro` (rad/s), `imu_quat` and `imu_eulr` (rad).
4. At run time, enter `set_imu` in the RamFS console to print the output state, period, ID and usage.
5. Set the period with `set_imu set_delay <ms>` (1 to 1000) and the ID with `set_imu set_can_id <id>` (0 to 255).
6. Switch outputs with `set_imu enable|disable accl|gyro|quat|eulr|canfd|can|uart`. Changes apply at once and are stored in the Database.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/CanfdIMU/blob/master/README.md) | Purpose, console commands, frame layouts, constructor and YAML example, in Chinese and English |
| [`CanfdIMU.hpp`](https://github.com/xrobot-org/CanfdIMU/blob/master/CanfdIMU.hpp) | The only C++ source file listed; the module itself |
| [`CMakeLists.txt`](https://github.com/xrobot-org/CanfdIMU/blob/master/CMakeLists.txt) | CMake file for the module |
| [`LICENSE`](https://github.com/xrobot-org/CanfdIMU/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Defaults: ID 0x30, period 1 ms, CAN FD off, classic CAN and UART on. Classic CAN sends only angular velocity and Euler angles until you enable the others.
- `enable canfd` also turns on `can`, but only the CAN FD frame is then sent. `enable can` turns CAN FD off.
- UART frame: 59 bytes, little-endian, packed: 0xA5, ID, time in ms (uint32), quaternion wxyz, gyro in rad/s, acceleration in g, roll/pitch/yaw in rad (all float), then LibXR CRC8 over all earlier bytes.
- CAN FD frame: standard ID equal to the set ID, 64 data bytes with the payload in the first 56. Order is time, quaternion, gyro, acceleration, roll/pitch/yaw. The payload has no ID or CRC field.
- Classic CAN uses 8-byte standard frames at set ID +0 acceleration (±24 g), +1 gyro (±2000 deg/s, as rad/s), +3 Euler angles (±pi rad), +4 quaternion (four int16, scaled by 32767). Offset +2 is not listed.
- The three-axis classic CAN frames pack three 21-bit unsigned fields from the lowest bit, each mapped linearly over its range. The receiver must decode this.
- Euler order differs by output: classic CAN sends pitch, roll, yaw, while UART and CAN FD send roll, pitch, yaw.
- The module runs two medium-priority threads, one for UART and one for CAN, each with a default stack of 384 bytes.
- The README names no supported board or IMU, CAN bit rate, build or flash steps, receiver code or test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
