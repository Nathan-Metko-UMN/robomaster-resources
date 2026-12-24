# gary_can: SocketCAN send, receive and bus monitor library for ROS 2 (GMaster, XJTLU)

<!-- source: https://github.com/GMasterEmbeddedGroup/gary_can -->
<!-- section: electrical/communication -->
<!-- about: C++ ROS 2 library for non-blocking CAN send and receive on Linux through SocketCAN, with a lifecycle node that reports offline devices, bus errors, load and per-ID message rate. -->

C++ ROS 2 package from GMaster (Xi'an Jiaotong-Liverpool University) that lets a Linux computer talk directly to CAN devices. It provides a sender class, a receiver class and a bus monitor node, built as shared libraries for other packages. It is a CAN layer, not a motor driver or robot controller.

[Repository](https://github.com/GMasterEmbeddedGroup/gary_can) · C++ · GMaster (Xi'an Jiaotong-Liverpool University) · license: GPL-3.0 · last change 2025-03-14

## What you need

- Linux with SocketCAN
- A CAN interface that shows up in `ip link`
- ROS 2 with ament CMake (distribution not stated)
- `rclcpp_components`, if the monitor is loaded as a component

## Build and run

1. Add `<depend>gary_can</depend>` to your `package.xml`, then `find_package(gary_can REQUIRED)` and `ament_target_dependencies(<YOUR_TARGET_NAME> gary_can)` to your `CMakeLists.txt`.
2. Include `gary_can/socket_can_sender.hpp` and `gary_can/socket_can_receiver.hpp`.
3. Send: create `driver::can::SocketCANSender` with the interface name from `ip link`, call `open_socket()`, fill a `struct can_frame`, then call `send(frame)`.
4. Receive: create `driver::can::SocketCANReceiver` with the interface name, call `open_socket(id)` once for each CAN ID, then `read(id, &frame)`.
5. Before each send or read, check `is_opened` (sender) or `is_opened[id]` (receiver) and call `open_socket` again if it is false.
6. Start the monitor with `ros2 run gary_can socket_can_monitor`, or load `gary_can::SocketCANMonitor` into a component container.
7. Set the parameter `monitored_can_bus` to the buses to watch; it is empty by default.
8. Activate the monitor: `ros2 lifecycle set /socket_can_monitor configure`, then `ros2 lifecycle set /socket_can_monitor activate`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GMasterEmbeddedGroup/gary_can/blob/main/README.md) | Usage code for both classes, monitor commands and parameters (Chinese) |
| [`include/`](https://github.com/GMasterEmbeddedGroup/gary_can/tree/main/include) | C++ headers, including the sender and receiver classes |
| [`src/`](https://github.com/GMasterEmbeddedGroup/gary_can/tree/main/src) | C++ source files |
| [`package.xml`](https://github.com/GMasterEmbeddedGroup/gary_can/blob/main/package.xml) | ROS 2 package dependencies |
| [`CMakeLists.txt`](https://github.com/GMasterEmbeddedGroup/gary_can/blob/main/CMakeLists.txt) | Build targets |

## Good to know

- Each sender or receiver object handles one CAN bus. A receiver can open sockets for several CAN IDs on that bus.
- Send and read are non-blocking and return true or false, so the calling code must handle failures.
- Reconnection after a lost bus depends on your code: the README tells callers to check the open flag before every transfer and reopen the socket themselves.
- The monitor detects offline devices, transmission interference and bus overload, and reports bus load and message rate per CAN ID.
- Monitor defaults: publishes to `/diagnostics`, updates at 10 Hz, overload threshold 0.8.
- The README's receiver check has a likely typo: the code shows `can_receiver[id]->is_opened`, while the text says `can_receiver->is_opened[id]`. Use the second form.
- Not stated: ROS 2 distribution, build command, CAN adapter model, how to set bitrate or bring the interface up, and any latency or throughput results.
- The README shows no motor protocol. You must pack and decode the data bytes for your own motors and boards.
- License is GPL-3.0. Last change listed is 2025-03-14.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
