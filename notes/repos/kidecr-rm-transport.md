# rm-transport: serial and CAN communication framework for ROS 2 or plain C++ (2025)

<!-- source: https://github.com/kidecr/rm-transport -->
<!-- section: electrical/communication -->
<!-- about: C++20 serial and CAN communication framework for ROS 2 or plain C++, with YAML port setup and automatic failover between ports. -->

A C++20 framework that sends and receives a robot's serial and CAN packets, with either ROS 2 or plain C++ interfaces. Published by GitHub user kidecr to help new teams. It includes gimbal and shooter interfaces, and you can add your own packets. The README gives no competition results and lists two improvements still to do.

[Repository](https://github.com/kidecr/rm-transport) · C++ · 2025 · license: not stated · last change 2025-09-08

## What you need

- C++20 compiler; README asks for gcc 9 or later
- CMake
- boost (required)
- Logging library: glog by default, or spdlog, or the ROS 2 logger
- spdlog, if used: 1.8.5 to 1.9.2 tested on ROS 2 Humble, 1.11.0 on Rolling
- ROS mode: ament_cmake, ament_cmake_auto, rclcpp, backward_ros, base_interfaces
- Optional: libbase, for shared types such as GimbalPose
- CAN or serial ports; the README mentions USB-to-CAN adapters but no model

## Build and run

1. Install boost and a logging library, for example `apt install libgoogle-glog-dev` for glog. The README recommends building spdlog from source instead of using its header-only version.
2. Edit the YAML file in `config/`: `port_list` names the ports, `id_list` gives the packet IDs each port handles, `schedule_group` lists ports that can replace each other.
3. Plain C++ build: `mkdir build`, `cd build`, `cmake .. -DUSE_ROS=OFF`, `make`.
4. ROS 2 build: `colcon build --symlink-install`, adding options after `--cmake-args`. Options include `DEBUG`, `USE_ROS`, `USE_LOG`, `USE_ROS_LOG`, `USE_SPD_LOG` and `USE_LIBBASE`.
5. Start in plain C++: `./transport_node`. A separate `./clear` program (ROS 2: `ros2 run transport clear`) appears to disable the motors, but its README label is unclear, so read the code first.
6. Start in ROS 2: `ros2 run transport transport_node` or `ros2 launch transport transport.launch.py`.
7. Keyboard test, ROS 2 only: run `ros2 run transport transport_node` and `ros2 run transport KeyboardControlROS` in separate terminals.
8. To add a packet: put its ID in `id_list` and in the `CAN_ID` enum in `Protocal.hpp`, write a class in `pkg/` with `encode` and/or `decode`, then expose it in `external-interface/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/kidecr/rm-transport/blob/master/README.md) | Architecture, build options, and steps for adding packets (Chinese) |
| [`config/`](https://github.com/kidecr/rm-transport/tree/master/config) | YAML settings for ports, packet IDs and failover groups |
| [`src/`](https://github.com/kidecr/rm-transport/tree/master/src) | Main program; the README names Transport.cpp as the real entry point |
| [`pkg/`](https://github.com/kidecr/rm-transport/tree/master/pkg) | Packet classes that convert between data and raw buffers |
| [`external-interface/`](https://github.com/kidecr/rm-transport/tree/master/external-interface) | Send and receive interfaces for application code: cxxInterface for plain C++, the others for ROS 2 |
| [`port/`](https://github.com/kidecr/rm-transport/tree/master/port) | Implementations of the port types |
| [`protocal/`](https://github.com/kidecr/rm-transport/tree/master/protocal) | Packet ID enums (Protocal.hpp) and shared global types (GlobalParam.hpp); folder name is spelled this way |
| [`include/`](https://github.com/kidecr/rm-transport/tree/master/include) | Core modules and utility classes |
| [`launch/`](https://github.com/kidecr/rm-transport/tree/master/launch) | ROS 2 launch files for the main node and keyboard control |
| [`doc/`](https://github.com/kidecr/rm-transport/tree/master/doc) | Chinese guides on packets, external interfaces and logging, plus images |
| [`test/`](https://github.com/kidecr/rm-transport/tree/master/test) | Test files |

## Good to know

- Three layers: ports, managers, and application interfaces. Application code calls send or recv on PackageManager by packet ID and does not handle the port directly.
- A packet ID missing from `id_list` crashes the program when that packet is sent or received.
- PortScheduler moves traffic from a failed port to another in the same `schedule_group`. It can be left off, but then traffic does not move when a USB-to-CAN adapter fails.
- The author measured about 7 us per packet on an i5-9300, from the start of the send logic until just before transmission. More than 2 packets waiting in a send queue adds noticeable delay.
- Nearly all code is in headers, so incremental builds help little and compiling is slow. The build enables AVX and -O3, so check the flags before using a non-x86 computer.
- `USE_LOCKFREE_QUEUE` exists, but the author says it did not bring the expected speedup.
- Starting keyboard control through its launch file can garble output, and nodes under `ros2 launch` may not read terminal input. Running the two nodes separately avoids the launch file.
- Still to do: sending or receiving several buffers at once, and replacing buffer copies with pointers.
- No license is stated, so ask the author about reuse terms. The README does not cover the matching embedded controller firmware, the CAN adapter model, or where to get `base_interfaces` and libbase.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
