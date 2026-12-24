# venom_serial_driver: ROS 2 serial driver for the DJI C board (Venom-Algorithm, 2026)

<!-- source: https://github.com/Venom-Algorithm/venom_serial_driver -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 Humble Python driver that exchanges chassis, auto-aim, robot and match data with a DJI C board over serial at 921600 baud. -->

A ROS 2 Python node that links a RoboMaster robot's vision computer to a DJI C board over serial. It sends chassis speed and auto-aim gimbal angles to the board and publishes robot and match status back. The README names no robot type, and the C board firmware is not among the listed files.

[Repository](https://github.com/Venom-Algorithm/venom_serial_driver) · Python · 2026 · license: MIT · last change 2026-04-03 · **[Code tour](../code-tours/venom-algorithm-venom-serial-driver.md)**

## What you need

- DJI C board running firmware that speaks the same protocol
- Onboard computer with a serial port, default `/dev/ttyUSB0`
- ROS 2 Humble
- Python 3
- pyserial

## Build and run

1. Put the package in a colcon workspace; the README uses `~/venom_ws`.
2. Build it: `colcon build --packages-select venom_serial_driver`, then `source install/setup.bash`.
3. Check framing and CRC without hardware: `python3 test/test_loopback.py`.
4. Set port, baud rate, loop rate and topic names in `config/serial_params.yaml`.
5. Find the port with `ls /dev/ttyUSB*`. If access is denied, run `sudo chmod 666 /dev/ttyUSB0`.
6. Start it: `ros2 launch venom_serial_driver serial_driver.launch.py port_name:=/dev/ttyUSB0 baud_rate:=921600`.
7. Watch live status with the board connected: `python3 test/test_monitor.py --port /dev/ttyUSB0`.
8. Test motion on hardware: `python3 test/test_hardware.py --port /dev/ttyUSB0 --test yaw`, or use `--test chassis`.

## Where things are

| Path | What is there |
|---|---|
| `docs/protocol.md` | Communication protocol in English; read this first to write the C board side |
| `config/serial_params.yaml` | Port, baud rate, read timeout, loop rate and topic names |
| [`venom_serial_driver/`](https://github.com/Venom-Algorithm/venom_serial_driver/tree/main/venom_serial_driver) | Python package folder |
| [`msg/`](https://github.com/Venom-Algorithm/venom_serial_driver/tree/main/msg) | Custom message folder; the README names AutoAimCmd, RobotStatus and GameStatus |
| [`launch/`](https://github.com/Venom-Algorithm/venom_serial_driver/tree/main/launch) | Launch files, including serial_driver.launch.py |
| `test/test_loopback.py` | Loopback and CRC check that needs no hardware |
| `test/test_monitor.py` | Live status monitor; needs a serial connection |
| `test/test_protocol_monitor.py` | Protocol monitor that can also send test yaw and pitch values in rad |
| `test/test_hardware.py` | Yaw and chassis motion tests on a real robot |
| `docs/topic_io_zh.md` | Topic inputs and outputs, in Chinese |

## Good to know

- Subscribes to `/cmd_vel` (Twist: linear.x, linear.y, angular.z) and `/auto_aim` (AutoAimCmd: gimbal angles in rad plus auto-aim state).
- Publishes `/robot_status` (chassis speed, gimbal angles in rad) and `/game_status` (match state, robot health, barrel heat and more).
- `/venom_cmd` publishes each command sent to the board as text, with key fields and the hex frame, which helps debugging.
- Defaults are 921600 baud, a 0.1 s read timeout and a 50 Hz loop.
- The binary protocol is two-way, with CRC16 checks, sliding-window frame parsing and timeout protection. It is based on `vision_navigation_protocol.h`, which the README does not say where to find.
- No C board firmware or flashing steps are given. Your embedded control code must implement the matching protocol.
- The README gives no latency, packet loss or match results.
- The README says MIT, but the top level has no license file and GitHub states none. Confirm the terms with the authors before reuse.
- The repository was created 2026-03-23 and last changed 2026-04-03.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
