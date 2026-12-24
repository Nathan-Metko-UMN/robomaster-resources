# rm-vision-foxglove-simulator: C++ auto-aim simulator with Foxglove display and EKF

<!-- source: https://github.com/p-xiexin/rm-vision-foxglove-simulator -->
<!-- section: autonomy/simulation -->
<!-- about: C++ simulator for testing RoboMaster auto-aim without a robot, with a 9-state EKF for robot center, yaw and radius and live display in Foxglove. -->

A software-only C++ test bench for RoboMaster auto-aim. It models camera, armor plate, robot body and world coordinate frames, tracks a simulated robot with an EKF, and streams results to Foxglove over WebSocket. By GitHub user p-xiexin; the README calls it experimental.

[Repository](https://github.com/p-xiexin/rm-vision-foxglove-simulator) · C++ · license: not stated · last change 2026-01-13

## What you need

- Linux with apt (the README does not name a distribution or version)
- CMake and a C++ compiler (versions not stated)
- Eigen (used by the code, but not in the README's apt command)
- nlohmann-json3-dev
- libwebsocketpp-dev
- libprotobuf-dev
- foxglove-websocket C++ library from foxglove/ws-protocol
- Foxglove, for example the web app at https://app.foxglove.dev/

## Build and run

1. Clone: `git clone https://github.com/p-xiexin/rm-vision-foxglove-simulator.git` and enter the folder.
2. Install packages: `sudo apt update`, then `sudo apt install -y nlohmann-json3-dev libwebsocketpp-dev libprotobuf-dev`.
3. Run the protobuf script: `./compile_proto.sh`.
4. Configure: `cmake . -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_EXPORT_COMPILE_COMMANDS=1`.
5. Build: `cmake --build build -j`.
6. Start the simulator: `./build/rm_robot_sim`.
7. Open https://app.foxglove.dev/ to view the output. The README does not give the WebSocket address or port to connect to.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/blob/main/README.md) | Purpose, EKF definition and build commands, in Chinese |
| `src/rm_robot_sim.cpp` | Robot simulation with the built-in simplified EKF; start here |
| [`src/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/src) | C++ source files |
| [`include/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/include) | C++ headers |
| [`CMakeLists.txt`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/blob/main/CMakeLists.txt) | Build targets and dependencies |
| [`compile_proto.sh`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/blob/main/compile_proto.sh) | Protobuf script to run before CMake |
| [`foxglove/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/foxglove) | Foxglove-related files; the README does not describe them |
| [`foxglove_pb/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/foxglove_pb) | By its name, Foxglove protobuf files; not described in the README |
| [`thirdparty/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/thirdparty) | Third-party code; contents not listed |
| [`doc/`](https://github.com/p-xiexin/rm-vision-foxglove-simulator/tree/main/doc) | Documentation folder; contents not listed |

## Good to know

- EKF state has 9 values: robot center x, y, z with a velocity for each, yaw, yaw rate, and the radius r from robot center to armor plate.
- EKF measurement has 4 values in the world frame: armor plate x, y, z and yaw. Position comes from PnP and is converted from the camera frame to the world frame.
- Measurement model: x_armor = x_c - r*cos(yaw), y_armor = y_c - r*sin(yaw), z_armor = z_c, yaw_armor = yaw. The state holds one radius and one height, so plates at different radii or heights are not modeled separately.
- An example linking chenjunnn/rm_auto_aim (rm-vision) to this simulator is ticked in the README's plan list, but the text still says "we plan to provide" it and gives no location or run steps.
- To test your own auto-aim you must connect it in code. The README describes no interface, message list or configuration file for this.
- ROS 2 and RViz are mentioned as possible connections, but no setup steps are given.
- The README gives no accuracy, latency or frame rate results and no comparison with a real robot.
- No license is stated, so ask the author about terms before reusing the code.
- Created 2024-03-16, last changed 2026-01-13, 0 stars. Team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
