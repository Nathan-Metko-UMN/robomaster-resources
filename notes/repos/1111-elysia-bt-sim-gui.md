# bt_sim_gui: ROS 2 GUI simulator for testing sentry behavior trees

<!-- source: https://github.com/1111-Elysia/bt_sim_gui -->
<!-- section: autonomy/decision -->
<!-- about: Unfinished ROS 2 Humble simulator with a PyQt5 GUI that publishes mock referee data and TF for testing sentry behavior trees without a robot. -->

A ROS 2 workspace that publishes mock referee system data and TF transforms, with a PyQt5 control window, so a sentry behavior tree can be tested without the robot. The author, whose team is not named, calls it half-finished and not verified in real use.

[Repository](https://github.com/1111-Elysia/bt_sim_gui) · C++ · license: not stated · last change 2025-09-27

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Python 3.10+
- Qt5 and PyQt5
- Eigen3
- matplotlib and numpy
- A graphical desktop for the GUI

## Build and run

1. Install Python packages: `pip3 install PyQt5 matplotlib numpy`
2. Install ROS dependencies (the README's recommended way): `rosdepc install -r --from-paths src --ignore-src --rosdistro humble -y`
3. Build in the project root: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`
4. Load the workspace: `source install/setup.bash`
5. Make the start script executable and run it: `sudo chmod 777 start.sh`, then `./start.sh`
6. If topics carry no data, check that the node is running and the topic names match: `ros2 node info /sentry_data_publisher`

## Where things are

| Path | What is there |
|---|---|
| `src/sentry_data_publisher/src/sentry_data_publisher_node.cpp` | C++ node that publishes TF and mock referee data; edit it to change what is published |
| `src/sentry_data_publisher/scripts/referee_monitor_gui.py` | PyQt5 control and monitoring window |
| `src/sentry_data_publisher/launch/gui_data.launch.py` | Launch file for the data publisher package |
| `src/control_interface/sentry_interfaces/` | Sentry messages (FollowTarget, RefereeInformation, RecordInformation) and services (NavGoal, NavTarget, BuyBullets, AimTarget) |
| `src/control_interface/rmos_interfaces/` | Auto-aim messages: Target, Armor, Aimpoint, AutoaimState, Mode |
| `src/control_interface/rmos-ec-interface/` | Messages between control, vision and navigation |
| `src/control_interface/robomaster2/` | Referee system messages: match state, robot state, damage and more |
| `src/control_interface/sentry_transporter/` | CAN, USB and ROS transport packages plus state processing |
| `src/control_interface/sbus_ros2/` | SBUS remote control interface |
| [`start.sh`](https://github.com/1111-Elysia/bt_sim_gui/blob/main/start.sh) | Start script named in the usage instructions |
| [`topic.txt`](https://github.com/1111-Elysia/bt_sim_gui/blob/main/topic.txt) | Described as the topic configuration file |
| [`rfid.txt`](https://github.com/1111-Elysia/bt_sim_gui/blob/main/rfid.txt) | Described as the RFID configuration file |

## Good to know

- The author says the project is half-finished and has not been tested in practice.
- Virtual navigation is reported as done, but simulating arrival at a navigation goal is still being worked out. A planned GUI change for detected robot IDs has no date.
- The author says they do not know GUI programming and that the base framework came from one afternoon of prompting an AI assistant, so review the code before relying on it.
- The message packages were copied from Xidian University's 2025 season navigation code, and the author is unsure whether this causes problems. This does not establish which team the author belongs to.
- To add a message type, put the `.msg` file in the matching interface package, update `rosidl_generate_interfaces` in `CMakeLists.txt`, and rebuild.
- The README does not describe an included behavior tree, name a behavior tree library, or explain how to connect your own tree.
- Published data can be changed in the C++ node or through parameters, but the README does not list the parameters or the topic names.
- No license is stated, so reuse terms are unclear, including for the copied message packages.
- The last change was on 2025-09-27, eight days after the repository was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
