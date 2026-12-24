# rm_referee_ros2: ROS 2 referee system driver, replay and mock tools (XDU IRobot, 2026)

<!-- source: https://github.com/XDU-IRobot/rm_referee_ros2 -->
<!-- section: embedded/referee-ui -->
<!-- about: ROS 2 driver that publishes RoboMaster referee system data as topics, sends data back through a service, and includes raw data replay, a TF publisher and mock tools. -->

ROS 2 packages from IRobot (Xidian University) that read the referee system serial ports, publish the data as typed topics, and send data back through a service. Also includes raw data replay, a TF publisher for robot positions, and mock components for work without referee hardware.

[Repository](https://github.com/XDU-IRobot/rm_referee_ros2) · Python · IRobot (Xidian University) · 2026 · license: Apache-2.0 · last change 2026-11-01

## What you need

- ROS 2: build matrix lists foxy, galactic, humble, iron, jazzy and rolling
- colcon, and git with submodule support
- Serial connection to the power management module port (normal link)
- Optional: serial connection to the video link module port (115200 baud, or 921600 for VT03)

## Build and run

1. In your workspace, run `git clone --recursive https://github.com/XDU-IRobot/rm_referee_ros2.git`. The `--recursive` flag is required for the submodules. Check out the tag that matches your protocol version.
2. Build with `colcon build`.
3. Copy `rm_referee/launch/referee_node.launch.py` into your own project. Set `normal_tty_device` and `vt_tty_device` (both default to `/dev/ttyUSB0`).
4. Choose links with `enable_normal` (default True) and `enable_vt` (default False). For the VT03 video link, set `new_vt` to True.
5. Launch your copy. Read data from the `/rm_referee/...` topics and send data to the referee serial port by calling the `/rm_referee/tx` service.
6. To record, set `record_raw_data` to True and choose `raw_data_path` (default `/tmp/rm_referee_data`).
7. To replay: `ros2 launch rm_referee referee_replay.launch.py normal_data_file:=<file>.bin replay_rate:=1.0 start_game_progress:=4`. Stage 4 is the match in progress; -1 plays from the start of the file.
8. For robot positions in TF, copy `rm_referee/launch/tf_publisher.launch.py`, adjust `root_frame_id` (default `map`) and `child_frame_prefix` (default `robot_`), then launch it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/rm_referee_ros2/blob/main/README.md) | Setup, parameter tables, and full topic and service lists (Chinese) |
| [`rm_referee/`](https://github.com/XDU-IRobot/rm_referee_ros2/tree/main/rm_referee) | Main package: serial driver, replay node and TF publisher |
| `rm_referee/launch/referee_node.launch.py` | Launch file for the serial driver; copy and edit it |
| `rm_referee/launch/tf_publisher.launch.py` | Launch file for the TF publisher; copy and edit it |
| [`rm_referee_msgs/`](https://github.com/XDU-IRobot/rm_referee_ros2/tree/main/rm_referee_msgs) | Message and service definitions, including `srv/Tx` |
| `rm_referee_mock/README.md` | How to use the components that simulate referee system data |

## Good to know

- Tags follow the official protocol version. `v1.2.0` matches the 2026 communication protocol V1.2.0 (20260209). `legacy-v1.7.0` matches the older serial protocol appendix V1.7.0 (20241225).
- `main` is the development branch and may contain unstable changes.
- The normal link has 20 topics, including game status, robot HP, power and barrel heat, projectile allowance, hurt data, buffs, RFID, radar station, sentry and dart data. The video link has 4 topics for the custom controller and custom client.
- Protocol V1.3.0 removed the old 0x0304 keyboard and mouse packet, so the driver no longer publishes `/rm_referee/remote_control`. The mock package offers `rm_referee_msgs/KeyboardMouseControl` for local simulation only.
- Replay uses the same unpacking and publishing code as the serial node and keeps the recorded timing. A `replay_rate` of 2.0 doubles the speed and 0.0 removes the waits. It opens no serial port and does not create the `/rm_referee/tx` service.
- Set `start_game_progress` to 0-5 to start where that stage first appears in the normal link file. If the stage is missing, the node reports an error and stops replaying that file. Use `vt_data_file` to replay video link data.
- TF covers the robot itself, hero, engineer, and infantry 3 and 4. Only the robot's own transform has a heading; the others are published with heading 0. The server sends the positions of all friendly ground robots only to the sentry.
- Both links default to `/dev/ttyUSB0`, so change at least one device name if you enable both.
- The README does not explain the `/rm_referee/tx` request format, list dependencies beyond the submodules, or give latency or match test results. License: Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
