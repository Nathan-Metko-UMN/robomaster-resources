# Code tour: rm_motors_ros: ros2_control driver for GM6020, M3508 and M2006 motors over CAN

<!-- source: https://github.com/mjforan/rm_motors_ros -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 `ros2_control` plugin that drives GM6020, M3508 and M2006 motors over Linux SocketCAN, with a one-motor GM6020 demo and a simulation mode. -->

A ROS 2 `ros2_control` hardware plugin that drives DJI GM6020, M3508 and M2006 motors from a Linux computer over SocketCAN. The README reports testing on a Raspberry Pi 5 with a Waveshare CAN HAT. The example package is a one-motor GM6020 demo; the plugin itself accepts several joints, but shutdown and safety handling are minimal.

[Repository](https://github.com/mjforan/rm_motors_ros) · license: MPL-2.0 · commit `f6da600` of 2025-09-28

## How it runs

1. `rm_motors_example/launch/rm_motors.launch.py` runs `xacro` on `urdf/rm_motors.urdf.xacro`, then starts `ros2_control_node`, `robot_state_publisher`, three controller spawners and, if `rviz` is true (default), RViz2.
2. `ros2_control_node` reads `rm_motors_example/config/rm_motors_controllers.yaml`: 50 Hz `update_rate`, `joint_state_broadcaster`, `joint_trajectory_position_controller`, and `forward_effort_controller`, which the launch file spawns inactive.
3. `on_init` in `rm_motors_hw/hardware/rm_motors_hw.cpp` reads `can_interface`, `simulate` and each joint's `motor_type`, `motor_id` and `position_offset`. It rejects bad IDs, duplicate IDs and wrong interfaces.
4. `on_configure` in `rm_motors_hw.cpp` zeroes states and commands, opens the bus with `rm_motors_can::init_bus`, then calls `init_motor` per joint. A `velocity` interface selects `CmdMode::Velocity`; `effort` selects `CmdMode::Torque`.
5. `export_state_interfaces` and `export_command_interfaces` in `rm_motors_hw.cpp` expose position, velocity, effort and temperature, plus one command per joint.
6. Each cycle, `read` in `rm_motors_hw.cpp` calls `rm_motors_can::run_once`, then `get_state` per motor. It applies the offset, wraps position to [-pi, pi], and multiplies current by `nm_per_a` to get effort.
7. The active controller computes a command. By default `joint_trajectory_position_controller` turns position and velocity error into a `velocity` command, using the PID gains in `rm_motors_controllers.yaml`.
8. `write` in `rm_motors_hw.cpp` passes each command to `rm_motors_can::set_cmd`, returns ERROR if that fails, then calls `run_once` again. CAN frame packing is in the `rm_motors_can` Rust library, whose source is not shown here.
9. With `simulate` set to true, `read` in `rm_motors_hw.cpp` skips CAN and fakes a simple motor response at a fixed 27.0 temperature.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/README.md) | Parameters, CAN and Raspberry Pi setup, build notes, demo commands, Docker commands. Already in English. |
| [`rm_motors_hw/hardware/include/rm_motors_hw/rm_motors_hw.hpp`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_hw/hardware/include/rm_motors_hw/rm_motors_hw.hpp) | Class `RmMotorsSystemHardware`: lifecycle methods, stored parameters, and the fixed state interface order in `state_interface_types_`. |
| [`rm_motors_hw/hardware/rm_motors_hw.cpp`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_hw/hardware/rm_motors_hw.cpp) | The whole plugin: parameter checks, bus and motor start-up, `read`, `write`, and simulation mode. |
| [`rm_motors_example/urdf/rm_motors.ros2_control.xacro`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_example/urdf/rm_motors.ros2_control.xacro) | Per the README: CAN interface, motor ID, type, offset, command and state interfaces, limits. Contents not shown. |
| [`rm_motors_example/config/rm_motors_controllers.yaml`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_example/config/rm_motors_controllers.yaml) | Update rate, controller types, joint names, interfaces, and PID gains for unloaded and loaded operation. |
| [`rm_motors_example/launch/rm_motors.launch.py`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_example/launch/rm_motors.launch.py) | Starts the controller manager, robot state publisher, controller spawners and RViz2. |
| [`rm_motors_example/urdf/rm_motors_description.urdf.xacro`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_example/urdf/rm_motors_description.urdf.xacro) | Per the README: joint pose, size, color and inertia. Contents not shown. |
| [`rm_motors_hw/CMakeLists.txt`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_hw/CMakeLists.txt) | Per the README, builds the Rust crate through Corrosion and links it. Contents not shown. |
| [`rm_motors_hw/rm_motors_can`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_hw/rm_motors_can) | Location of the `rm_motors_can` Rust library with the CAN protocol code. It appears to be a git submodule; source not shown. |
| [`rm_motors_hw/rm_motors_hw.xml`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/rm_motors_hw/rm_motors_hw.xml) | By its name, the plugin description file for pluginlib. Contents not shown. |
| 80-can.link and 80-can.network | `systemd-networkd` files for the CAN interfaces; the README copies them to `/etc/systemd/network/`. Contents not shown. |
| [`Dockerfile`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/Dockerfile) | Container setup. The README builds it with `ROS_DISTRO=kilted` and runs it with host networking. |
| [`gm6020_demo.sh`](https://github.com/mjforan/rm_motors_ros/blob/f6da6003f710fb686cc7aa03068786e17b58fe7b/gm6020_demo.sh) | Demo script for the GM6020, by its name. Contents not shown. |

## To run it on your robot

- Motors: in `rm_motors_example/urdf/rm_motors.ros2_control.xacro` set `can_interface`, and per joint `motor_id`, `motor_type` (`gm6020`, `m3508` or `m2006`) and the optional `position_offset` (radians, -pi to pi).
- IDs: GM6020 accepts 1 to 7, M3508 and M2006 accept 1 to 8. Every joint in one hardware block needs a unique ID, even across motor types. The README sets the GM6020 ID with its DIP switches; ID 0 from the factory is invalid.
- Joints: the shown controller config covers only `joint1`. For more motors, add joint names to both controllers and a gains block per joint in `rm_motors_controllers.yaml`, and add the joints to the URDF xacro files.
- Gains: the active values are p 8.0, i 0.5, d 0.5, `i_clamp` 2.0 for an unloaded motor. A commented loaded set has p 120.0, i 50.0, d 10.0, `i_clamp` 80.0. Retune in `rm_motors_controllers.yaml`.
- Gear ratio: `rm_motors_hw.cpp` applies none and wraps position to one turn. For geared M3508 or M2006 joints, check what `rm_motors_can` reports, then add the ratio and multi-turn counting if needed.
- CAN hardware: the README's boot overlay lines are for an MCP2515 HAT with a 16 MHz oscillator and interrupts 25 and 23. Another adapter needs its own setup, and possibly changes to `80-can.link` and `80-can.network`.
- Loop rate: `update_rate` is 50 Hz in `rm_motors_controllers.yaml`. The plugin only exchanges CAN data inside `read` and `write`, so this also sets the command rate.
- Robot model: change joint pose, size and inertia in `rm_motors_example/urdf/rm_motors_description.urdf.xacro`.

## Worth reusing

- `rm_motors_hw` package: use the plugin in your own robot description without the example package. Needs ROS 2 `ros2_control`, Rust, `cargo-expand` and the `rm_motors_can` library.
- `rm_motors_can` library: use it without ROS. The plugin needs only `init_bus`, `init_motor`, `set_cmd`, `run_once`, `get_state` and `nm_per_a`. Needs Linux SocketCAN.
- Parameter checks in `on_init` of `rm_motors_hw.cpp`: a template for another `hardware_interface::SystemInterface` plugin with clear error messages.
- `simulate` mode: lets you test launch files and controllers without a motor. Set the parameter in `rm_motors.ros2_control.xacro`.
- Raspberry Pi CAN setup: `80-can.link`, `80-can.network` and the README boot lines. Depends on `systemd-networkd` and an MCP2515 HAT such as the Waveshare one.

## Watch out

- Controller switching: the plugin allows one command interface per joint, but the trajectory controller needs `velocity` and `forward_effort_controller` needs `effort`, both on `joint1`. The README's live switch looks unable to work without a xacro edit.
- Stopping: `on_deactivate` only logs a message. It sends no zero command, and `on_cleanup` has a TODO to release the socket. Confirm how the motor behaves on shutdown before mounting it on a robot.
- No fault checks: `read` does not check `run_once` for errors and always returns OK. This file has no check for a lost motor, old feedback or high temperature.
- Limits: the README says the limits in `rm_motors.ros2_control.xacro` are currently non-functional, and `write` does not clamp commands. Check `rm_motors_can`, which is not shown, for any clamping.
- Address overlap: GM6020 IDs 1 to 4 clash with M3508 and M2006 IDs 5 to 8 on one bus, per the README. `on_init` checks only for equal IDs, so it does not catch this.
- Units: `velocity` selects voltage mode and `effort` selects current mode, per the README. Effort feedback is converted with `nm_per_a`, but commands go to `set_cmd` unconverted here. Check the expected unit in `rm_motors_can`.
- Strict config: state interfaces must be exactly position, velocity, effort, temperature, in that order. A non-numeric `motor_id` or `position_offset` throws an exception that `on_init` does not catch.
- Build and license: run `git submodule update --init` first. The Rust build can sit at 0% for a long time, which the README calls normal. The license is MPL-2.0, so read its terms before sharing modified files.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
