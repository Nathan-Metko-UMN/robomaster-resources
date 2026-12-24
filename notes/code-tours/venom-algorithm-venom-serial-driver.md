# Code tour: venom_serial_driver: ROS 2 to DJI C board serial bridge (Venom-Algorithm, 2026)

<!-- source: https://github.com/Venom-Algorithm/venom_serial_driver -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 Humble Python driver that sends chassis and auto-aim commands to a DJI C board over serial and publishes robot and game status. -->

Python node for ROS 2 Humble on the onboard computer. It packs chassis velocity and auto-aim angles into CRC16-checked frames for a DJI C board and publishes the robot and game status it sends back. The PC side looks complete apart from receive bugs and one broken launch file. The C board firmware is not included.

[Repository](https://github.com/Venom-Algorithm/venom_serial_driver) · 2026 · license: MIT · commit `0d0a308` of 2026-04-03 · [README notes](../repos/venom-algorithm-venom-serial-driver.md)

## How it runs

1. `launch/serial_driver.launch.py` exits if the `port_name` device does not exist, then starts `serial_node` with `config/serial_params.yaml` plus its own `port_name` and `baud_rate` values.
2. `SerialDriverNode.__init__` in `venom_serial_driver/serial_node.py` reads the parameters and opens the port through `SerialInterface.connect()` in `serial_interface.py` (921600 baud, 8N1, 0.1 s read timeout).
3. In `serial_node.py`, `_cmd_vel_callback` caches `/cmd_vel` and `_auto_aim_callback` caches and timestamps `/auto_aim`. Each one immediately calls `_send_cached_ctrl_frame`, so transmit is event-driven.
4. `_send_cached_ctrl_frame` in `serial_node.py` merges both caches into `RobotCtrlData`. Flag bits 0/1/2 are detected/tracking/fire. If auto-aim data is older than `vision_timeout` (0.2 s), angles, distance and flags are sent as 0.
5. `pack_ctrl_frame` in `serial_protocol.py` builds a 39-byte frame: start byte 0xA5, uint16 length, command ID 0x02, 33-byte payload `<B7f2H`, then CRC16 from `crc_utils.py`. All fields are little-endian.
6. `serial_node.py` writes the frame through `SerialInterface.write_bytes`. The README says each sent command also goes to `/venom_cmd` as debug text with a hex dump; part of that code was cut from the source I saw.
7. If `heartbeat_rate` is above 0, `_heartbeat_timer_callback` in `serial_node.py` resends the cached command when nothing was sent within one heartbeat period. The default is 0.0 (off).
8. `_poll_serial_rx` in `serial_node.py` runs at `loop_rate` (50 Hz), reads up to 128 bytes, looks for 0xA5 and calls `unpack_state_frame` in `serial_protocol.py` (command ID 0x01, 72-byte payload, CRC16).
9. `_publish_robot_status` and `_publish_game_status` in `serial_node.py` turn each valid frame into `/robot_status` (velocities, gimbal angles and rates) and `/game_status` (HP as a 0-1 ratio, barrel heat, muzzle speed, projectile allowance).
10. Optional: `venom_serial_driver/teleop_node.py` reads the keyboard and publishes `/cmd_vel`, starting at 0.3 m/s and 1.0 rad/s. `launch/teleop.launch.py` opens it in `xterm`.

## Read in this order

| File | What is there |
|---|---|
| [`docs/protocol.md`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/docs/protocol.md) | Protocol description in English. Listed in the README; contents not seen for this tour. |
| [`venom_serial_driver/serial_protocol.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/venom_serial_driver/serial_protocol.py) | Core file: `RobotCtrlData`, `RobotStateData`, `pack_ctrl_frame`, `unpack_state_frame`, start byte and command IDs. Comments are in English. |
| [`venom_serial_driver/serial_node.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/venom_serial_driver/serial_node.py) | Main ROS 2 node `SerialDriverNode`: parameters, topics, transmit merge, receive parsing, status publishing. |
| [`venom_serial_driver/serial_interface.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/venom_serial_driver/serial_interface.py) | `SerialInterface`: pyserial wrapper with a lock and connect, read and write methods that log errors instead of raising. |
| [`venom_serial_driver/crc_utils.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/venom_serial_driver/crc_utils.py) | Table-based CRC8 and CRC16. A comment says they follow DJI's `crc_referee.c`. The protocol uses only CRC16. |
| [`config/serial_params.yaml`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/config/serial_params.yaml) | Port, baud rate, timeout, loop rate, topic names, heartbeat rate. |
| [`launch/serial_driver.launch.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/launch/serial_driver.launch.py) | Normal way to start the driver. Checks that the port exists. |
| [`msg/`](https://github.com/Venom-Algorithm/venom_serial_driver/tree/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/msg) | `AutoAimCmd.msg`, `RobotStatus.msg`, `GameStatus.msg`. Contents not seen. |
| [`docs/topic_io_zh.md`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/docs/topic_io_zh.md) | Topic input and output notes, Chinese only. Contents not seen. |
| [`test/test_loopback.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/test/test_loopback.py) | Four checks: two are pure frame and CRC checks, two need a serial port with TX wired to RX. |
| [`test/test_protocol_monitor.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/test/test_protocol_monitor.py) | Best debug tool: prints decoded frames, `--raw` adds hex, `--send-test` sends one control frame first. It has the most robust receive parser in the repository. |
| [`test/test_monitor.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/test/test_monitor.py) | Simpler live monitor: pitch, yaw, HP and frame rate. |
| [`test/test_hardware.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/test/test_hardware.py) | Moves the real robot: yaw sine sweep of +/-0.5236 rad, or chassis forward, back, left, right at 0.2 m/s for 2 s each. |
| [`venom_serial_driver/teleop_node.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/venom_serial_driver/teleop_node.py) | Keyboard driving node for `/cmd_vel`. |
| [`launch/teleop.launch.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/launch/teleop.launch.py) | Starts the keyboard node in `xterm` with speed and topic arguments. |
| [`launch/test_serial.launch.py`](https://github.com/Venom-Algorithm/venom_serial_driver/blob/0d0a308eae88bc4ade08957cb9c97e88f49d5e52/launch/test_serial.launch.py) | Broken: points to a missing script and a fixed home folder. |

## To run it on your robot

- C board firmware: it must implement the same frames (0xA5 start byte, IDs 0x01 and 0x02, 72-byte state, 33-byte control, CRC16). The code cites `vision_navigation_protocol.h`, which is not in this repository.
- Gimbal firmware: when auto-aim data is stale or absent, frames carry pitch 0, yaw 0 and flags 0. Check the flags before using the angles, or the gimbal may swing to zero.
- Serial port: pass `port_name:=` to `launch/serial_driver.launch.py`. Its default `/dev/ttyACM0` overrides `/dev/ttyUSB0` in `config/serial_params.yaml`. `baud_rate` is overridden the same way.
- Payload fields: to add or remove data, change the `struct` format strings, field order and the 72-byte length check in `venom_serial_driver/serial_protocol.py`, and the matching firmware struct.
- Gimbal direction: set `pitch_sign` and `yaw_sign` (default 1.0). They are declared in `serial_node.py` but missing from `config/serial_params.yaml`, so add them there. Angles are in rad.
- Auto-aim input: publish `AutoAimCmd` from the package `auto_aim_interfaces` with `pitch`, `yaw`, `distance`, `proj_x`, `proj_y`, `detected`, `tracking`, `fire`, or change the import in `serial_node.py`.
- Topic names: set `cmd_vel_topic`, `auto_aim_topic`, `venom_cmd_topic`, `robot_status_topic` and `game_status_topic` in `config/serial_params.yaml`.
- Timing: set `loop_rate` (50 Hz), `timeout` (0.1 s) and `heartbeat_rate` in `config/serial_params.yaml`. `vision_timeout` (0.2 s) is declared only in `serial_node.py`; add it to the file to change it.

## Worth reusing

- `venom_serial_driver/crc_utils.py`: CRC8 and CRC16 tables with `append_crc16` and `verify_crc16`. Plain Python, no dependencies.
- `venom_serial_driver/serial_protocol.py`: frame packing and unpacking without ROS. Needs only `struct` and `crc_utils.py`.
- `venom_serial_driver/serial_interface.py`: small serial port wrapper. Needs only pyserial.
- `test/test_protocol_monitor.py`: command-line frame monitor and test sender. Needs pyserial and the three modules above, not a running ROS node.
- `venom_serial_driver/teleop_node.py`: keyboard driving for any chassis that accepts `geometry_msgs/Twist`. Needs `rclpy` and a terminal.

## Watch out

- Fire risk: `send_control` in `test/test_hardware.py` always sends flags 0x07 (detected, tracking, fire), even in its final stop frame. `test_loopback.py` also sends 0x07 with pitch 12.3 rad. Unload the robot and disable the shooter first.
- No `/cmd_vel` timeout: the last velocity stays cached and is resent with every auto-aim message or heartbeat. If all input stops and heartbeat is off, nothing is sent, so the firmware needs its own timeout. There are no speed limits.
- Receive bug: `_poll_serial_rx` discards a frame that is only partly received. It reads up to 128 bytes, but frames are 78 bytes. Copy the wait logic from `test_protocol_monitor.py`, and also reject wrong lengths so a false 0xA5 cannot stall it.
- Each read can block for 0.1 s while the timer period is 0.02 s. The node spins in one thread, so waiting for bytes can delay outgoing commands.
- `serial_node.py` imports `AutoAimCmd` from `auto_aim_interfaces`, not from this package's own `msg/AutoAimCmd.msg`. The README does not list that dependency, and the node fails at import without it.
- If the port fails to open, the node logs an error and keeps running with no topics or timers. There is no reconnect code in the source shown.
- `/robot_status` reuses Twist fields: `velocity.linear.z` is chassis turn rate, `velocity.angular.x` is world-frame spin rate, and `velocity.angular.y/z` are gimbal pitch and yaw angles, not rates.
- In `teleop_node.py`, A sends +`linear.y` and D sends -`linear.y`, the opposite of its help text. Releasing a key does not stop the robot. E stops all motion; an unassigned key stops only translation.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
