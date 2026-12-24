# ROS2 Humble basics, vision training lesson 13 (Central South University FYT, 2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: learning/robotics-courses -->
<!-- about: An 18-page ROS2 Humble primer for vision recruits, with C++ examples of topics, services, parameters and custom armor plate messages. -->

Lesson 13 of the vision group training series from team FYT, Central South University, dated December 2023 for the 2024 season. It introduces ROS2 Humble to new vision members with C++ examples. It is a general ROS2 primer and relies on no match rules.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD13-ROS2.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 18 pages · FYT, Central South University · 2024

## Key points

- Why ROS2: in ROS1 all communication depends on one master node, so its crash stops everything. ROS2 uses DDS, so nodes in the same data space talk directly, and it runs on Linux, Windows and macOS.
- Setup is the Humble desktop version, installed with a Chinese one-click install script. Most missing packages can then be added with apt as ros-humble-<package-name>.
- QoS warning: two nodes with incompatible QoS settings cannot communicate. For sensor data, set reliability to best effort, because losing a few packets is acceptable but retransmission delay is not.
- Full C++ code is given for a talker and listener that pass a Float32 counter on /cnt with SensorDataQoS, and for a client and server that add two integers.
- Code caution (our remark): the sample talker publishes in an endless loop inside its constructor, so it never reaches spin. Use a timer in real robot code.
- The lesson says only one node may publish a given topic. That is a team simplification: ROS2 itself allows several publishers on one topic.
- Actions combine a goal, a result and periodic feedback. They can be cancelled midway, and the lesson says a new goal replaces the running one. No action code is included beyond the interface file.
- Parameters avoid hard-coding values that need tuning. Values changed with 'ros2 param set' are lost unless dumped to a file, which can be loaded at node start or later.
- RoboMaster example of custom interfaces: Armor.msg holds an armor plate ID and two image corner points, Armors.msg holds an array of them, and SetMode.srv switches between power rune and auto-aim modes.
- Some snippets fail as printed (our remark): the Publisher type has an extra '::', the last publish call sends 'msg' instead of 'armor_msg', and the parameter sample declares 'thresh' as an integer but reads it as a double.

## Where to look

| Pages | Topic |
|---|---|
| 1 | ROS1 versus ROS2, installation |
| 2 | Workspace folders, colcon build, creating packages |
| 2-4 | Nodes and a minimal C++ node class |
| 5-6 | Topics and QoS |
| 6-9 | Talker and listener code, run and inspect commands |
| 9-13 | Services: client and server code |
| 13 | Actions, concept only |
| 14-15 | Parameters: command line and C++ calls |
| 15-17 | Custom msg, srv and action files, build settings |
| 18 | Building and using the interfaces package |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
