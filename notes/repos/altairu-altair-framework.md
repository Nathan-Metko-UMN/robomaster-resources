# Altair Framework: ROS 2 control of CAN motors, servos and valves with a web interface

<!-- source: https://github.com/Altairu/altair_framework -->
<!-- section: embedded/frameworks -->
<!-- about: Japanese ROS 2 framework that controls M3508, M2006 and GM6020 motors, servos and valves over CAN from a PC, with a browser interface, Blockly programs and a simulator. -->

Python ROS 2 packages by Altairu that control CAN actuator modules from a PC on the robot, through a browser or terminal. Covers DJI M3508, M2006 and GM6020 motors, a 4-channel DC motor driver, servos and solenoid valves. A general robot-contest framework, not a RoboMaster robot; includes a simulator.

[Repository](https://github.com/Altairu/altair_framework) · Python · license: Apache-2.0 (LICENSE file); README says MIT · last change 2026-12-23

## What you need

- ROS 2 Lyrical Luth on Ubuntu 26.04 (recommended) or ROS 2 Humble on Ubuntu 22.04
- PC on the robot, such as a NUC; optional second PC for the operator
- Ethernet-CAN converter board (W5500), default address 192.168.2.123:5000
- USB-to-CAN adapter (slcan) as a deprecated alternative
- 1 Mbps CAN bus
- Any of: M3508, M2006, GM6020, RobStride motors; Altair 4-channel DC motor driver (MDD), 6-channel servo and 12-channel solenoid valve modules
- apt packages: ros-${ROS_DISTRO}-can-msgs, python3-colcon-common-extensions, python3-fastapi, python3-uvicorn, python3-pydantic, python3-websockets
- Optional: Docker Compose to try the simulator on ROS 2 Lyrical
- Optional: game controller connected to the phone or PC that runs the browser

## Build and run

1. Install the listed packages with `apt`. On Ubuntu 26.04 avoid plain `pip install`; use `apt` or `venv --system-site-packages`.
2. Make the scripts executable: `chmod +x build.sh run_standalone.sh run_cli.sh run_nuc.sh run_operator.sh run_rviz.sh` and `chmod +x altair_can_bridge/scripts/setup_slcan.sh`.
3. Build with `./build.sh`. After cloning or moving to another PC, use `./build.sh --clean`.
4. Try it without hardware: `./run_standalone.sh --sim`, then open `http://localhost:8000/`. Run `./run_rviz.sh` in a second terminal for the 3D view. Docker alternative: `docker compose up --build`.
5. Set modules and chassis type (`3_OMNI`, `4_OMNI`, `4_MECANUM`, `2_DIFF`) in `altair_core/config/modules_config.json`.
6. On the robot, run `./run_standalone.sh` for Ethernet-CAN or add `--usb` for USB-CAN. Open port 8000 at the robot PC's IP address from a phone or PC on the same network.
7. For two PCs, run `./run_nuc.sh` on the robot and `./run_operator.sh` on the operator PC. For terminal-only control, run `./run_cli.sh`.
8. Test the chassis by publishing `geometry_msgs/msg/Twist` to `/altair/cmd_vel` at 20 to 100 Hz. For your own programs, copy `template_behavior.py` within `user_behaviors/` and start the copy from the Programs tab.

## Where things are

| Path | What is there |
|---|---|
| `altair_core/config/modules_config.json` | Module list and chassis kinematics settings |
| `altair_core/altair_core/module_manager.py` | Converts between CAN and ROS 2, runs inverse kinematics, sets command priority |
| `altair_core/altair_core/modules/robomas_module.py` | Plugin for M3508, M2006 and GM6020 motors |
| `altair_core/altair_core/modules/base_module.py` | Base class and register decorator for new CAN module plugins |
| `altair_core/altair_core/kinematics.py` | Inverse kinematics for 3 and 4 wheel omni, mecanum and differential drive |
| `altair_core/altair_core/virtual_can_node.py` | Virtual CAN simulator used by --sim |
| [`altair_eth_can_bridge/`](https://github.com/Altairu/altair_framework/tree/main/altair_eth_can_bridge) | Ethernet-CAN bridge over TCP (recommended) |
| [`altair_can_bridge/`](https://github.com/Altairu/altair_framework/tree/main/altair_can_bridge) | USB-CAN bridge through SocketCAN (deprecated) |
| [`altair_interfaces/`](https://github.com/Altairu/altair_framework/tree/main/altair_interfaces) | Custom ROS 2 messages and services |
| [`altair_web_server/`](https://github.com/Altairu/altair_framework/tree/main/altair_web_server) | FastAPI server and browser interface |
| `user_behaviors/template_behavior.py` | Starting point for your own Python motion programs |
| [`docs/`](https://github.com/Altairu/altair_framework/tree/main/docs) | Detailed technical documents |

## Good to know

- The README is in Japanese. It describes no referee system, auto-aim, shooter or power limit support, so a RoboMaster team would have to add these.
- RoboMaster motor modes are `current`, `voltage`, `speed_pid` and `position_pid`, with P-only default gains (`vel_kp=20.0`, `pos_kp=3.0`). M3508/M2006 IDs 5 to 8 and GM6020 IDs 1 to 4 share command ID `0x1FF`, so do not mix them on one bus.
- The CAN send rate can be set to 100, 500 or 1000 Hz (default 1000 Hz). The README gives no measured latency or timing results.
- `/altair/cmd_vel` stops the chassis after 0.5 s without a message. The emergency stop topic is described as zeroing all MDD outputs; the README does not say whether it also stops RoboMaster motors.
- The chassis kinematics are documented around MDD wheel drivers. The README does not make clear whether `/altair/cmd_vel` can drive M3508 wheels directly. Swerve is not in the list of chassis types.
- Units and axes differ: `/altair/cmd_vel` uses m/s with x forward by default, while the example Python program calls `set_chassis_velocity(0.0, 400.0, 0.0)` in mm/s with y forward.
- A new CAN board needs one added `<name>_module.py` plugin file, with no change to `module_manager.py`. RobStride topics are listed, but the README's file tree shows no RobStride plugin. Localization is left to external nodes.
- Humble support is planned until its end of life in May 2027. The tag `v1.0.0-humble` keeps the state before the move to Lyrical, dated 2026-12-05.
- License conflict: the README says MIT, but GitHub reports Apache-2.0. Check `LICENSE` before reuse. The README also gives no source, schematics or firmware for the Ethernet-CAN board or the Altair modules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
