# ROS 2 Tools: Vision Training Handout 15, Central South University FYT Team, 2024 Season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: learning/robotics-courses -->
<!-- about: Short ROS 2 tools handout from Central South University's FYT team: launch files, components, rosbag, URDF, xacro and tf2, with code samples. -->

A 9-page handout, dated 2023-12-23, from the 2024-season vision training of team FYT at Central South University. It introduces the everyday ROS 2 tools with short code samples, mostly based on the official ROS 2 Humble demos. It does not depend on any season's rules.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD15-ROS2%E5%B7%A5%E5%85%B7.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 9 pages · FYT, Central South University · 2024

## Key points

- Launch files: one file starts all of a robot's nodes. ROS 2 accepts Python, YAML and XML; the handout uses Python and lists the common Node arguments (package, name, namespace, executable, parameters, remappings).
- Three launch patterns come with code: including another launch file, loading node parameters from a YAML file in a package's config folder, and delaying a node with TimerAction (2 s in the example).
- Components: a node can be built as a shared library with no main function and loaded by a container process at run time. The steps shown are a registration macro in the .cpp file, two CMake entries, and a ComposableNodeContainer in the launch file.
- URDF: explains links (looks, mass, inertia, collision) and joints (parent, child, origin, axis, limits), using metres and radians. robot_state_publisher then publishes the described robot to TF.
- Xacro: covers constants, arguments, macros, file includes and inline math. The case for macros is a balancing robot with two identical wheels: define the part once and reuse it.
- tf2: C++ samples cover a static broadcaster for fixed frames, setup of a dynamic broadcaster, and a buffer plus listener that looks up the latest transform and catches exceptions.
- Thin spots: RViz, rqt and Foxglove are only named in the text, and rosbag gets three commands. The playback line is printed as "ros2 play"; the actual command is "ros2 bag play".
- If you read English, the ROS 2 demos, urdf_tutorial, xacro wiki and geometry_tutorials pages it links cover the same ground. Its main value is as a compact topic list for new vision members.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Launch files: arguments, includes, YAML parameters, delayed start |
| 2-3 | Components and running several in one process |
| 3 | Visualization tools (names only) |
| 4 | Command-line help and rosbag |
| 4-6 | URDF links, joints and units |
| 6-7 | Xacro constants, arguments, macros, includes, math |
| 8-9 | tf2 static and dynamic broadcasters, listener |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
