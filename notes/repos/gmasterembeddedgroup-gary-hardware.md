# gary_hardware: ros2_control drivers for DJI CAN motors and CAN IMUs (GMaster)

<!-- source: https://github.com/GMasterEmbeddedGroup/gary_hardware -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 ros2_control plugins from GMaster that expose DJI RoboMaster CAN motors and a CAN IMU through URDF, with offline detection. -->

ROS 2 package from GMaster's embedded group that exposes RoboMaster CAN motors and a CAN IMU as ros2_control interfaces described in URDF. It is the low-level hardware layer of the team's gary_ros2 stack and is not tied to one robot type. The README documents two hardware plugins and three C++ utilities, but no controllers or robot logic.

[Repository](https://github.com/GMasterEmbeddedGroup/gary_hardware) · C++ · GMaster (Xi'an Jiaotong-Liverpool University) · license: GPL-3.0 · last change 2025-03-14

## What you need

- ROS 2 with ros2_control (`controller_manager`, `ros2_control_node`); distribution not stated
- xacro, used by the example launch code
- Computer with CAN buses; the examples use bus names `can3-7` and `can3-2`
- DJI RoboMaster motors on CAN; M3508 and M2006 appear in the examples
- CAN IMU that sends orientation, gyro and acceleration on 3 separate CAN IDs; model not stated

## Build and run

1. Motors: in the URDF, add a `ros2_control` block of type `system` with plugin `gary_hardware/RMMotorSystem` and set `can_bus` and `cmd_id` (example `0x200`).
2. Add 1 to 4 `joint` entries to that block, each with a `motor_id` and a `motor_type` such as `m3508` or `m2006`.
3. IMU: add a block of type `sensor` with plugin `gary_hardware/RMIMUSensor`; set `can_bus`, `orientation_can_id`, `gyro_can_id`, `accel_can_id` and `update_rate` (example 250).
4. In a launch file, expand the URDF with xacro and pass it as `robot_description` to `ros2_control_node` from `controller_manager`. The node then loads the plugins.
5. Run `ros2 control list_hardware_interfaces` and check that every motor and IMU interface is listed.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GMasterEmbeddedGroup/gary_hardware/blob/main/README.md) | Chinese usage guide with URDF, launch and C++ examples |
| [`gary_hardware.xml`](https://github.com/GMasterEmbeddedGroup/gary_hardware/blob/main/gary_hardware.xml) | Top-level XML file; by its name, probably the plugin description for the two hardware plugins |
| [`include/`](https://github.com/GMasterEmbeddedGroup/gary_hardware/tree/main/include) | C++ headers; the README includes `utils/rm_motors.hpp`, `utils/offline_detector.hpp` and `utils/fp16_convert.hpp` |
| [`src/`](https://github.com/GMasterEmbeddedGroup/gary_hardware/tree/main/src) | C++ source folder |
| [`package.xml`](https://github.com/GMasterEmbeddedGroup/gary_hardware/blob/main/package.xml) | ROS package manifest; check it for dependencies |
| [`CMakeLists.txt`](https://github.com/GMasterEmbeddedGroup/gary_hardware/blob/main/CMakeLists.txt) | Build configuration |

## Good to know

- The README gives no build steps, ROS 2 distribution, operating system or CAN adapter setup. Start with `package.xml` and `CMakeLists.txt`.
- All motors that share a command CAN ID must belong to one `RMMotorSystem`, with at most 4 motors. Use a separate instance for each additional command ID.
- Each motor accepts only an `effort` command and reports `position`, `velocity`, `effort`, `temperature` and `offline`. Speed or position loops must come from a controller elsewhere.
- The IMU plugin reports an orientation quaternion, angular velocity, linear acceleration and an `offline` flag. Each `RMIMUSensor` reads one IMU.
- A device is marked offline only after a full detection period with no successful read or write, so one failed transfer does not trigger it.
- The authors say the code is realtime-ready and built for hardware reads and writes above 1 kHz. The README shows no benchmark.
- The utilities can be used from C++: `RMMotor` encodes commands and decodes feedback (`cmd()` returns false if effort is out of range), `OfflineDetector` tracks lost devices, and `fp16_convert` converts between float32 and fp16.
- The README says other CAN devices such as CAN2GPIO and CAN2PWM can also be controlled easily, but it documents no plugin for them.
- The launch example loads `demo.urdf` from a separate package, `gary_description`, which is not in this repository. Supply your own URDF. License is GPL-3.0; last change March 2025.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
