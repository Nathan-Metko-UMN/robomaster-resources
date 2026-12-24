# Code tour: robomaster_sim: DJI RoboMaster S1 and EP emulator with a CoppeliaSim plugin

<!-- source: https://github.com/jeguzzi/robomaster_sim -->
<!-- section: s1-ep/projects -->
<!-- about: C++ emulator of the DJI RoboMaster S1 and EP that lets the official Python SDK control simulated robots in CoppeliaSim or a dummy-physics program. -->

C++17 library that answers DJI's Python SDK over the network as if it were a real S1 or EP. It runs on a Linux, macOS or Windows PC, as a CoppeliaSim plugin or as a dummy-physics program. Motion, camera, LED, arm and gimbal control are implemented; hit events and some telemetry are stubs.

[Repository](https://github.com/jeguzzi/robomaster_sim) · license: MIT · commit `7df9b55` of 2026-03-11 · [README notes](../repos/jeguzzi-robomaster-sim.md)

## How it runs

1. Create: `create_ep` or `create_s1` in `coppeliaSim_plugin/plugin.cpp` calls `add_robot()`, which finds joints, LEDs, camera, gyro and accelerometer by name in the scene and builds a `CoppeliaSimRobot`.
2. Network: if a remote API network is given, `add_robot()` also builds a `RoboMaster` (`src/robomaster.cpp`). It owns `Discovery`, `Connection`, `Commands` and a `VideoStreamer`; `spin(true)` runs their IO in a separate thread.
3. Discovery: `src/discovery.cpp` broadcasts every 1 s of simulated time: the serial number to UDP port 40927 and an encrypted connection message to 45678.
4. Connect: the SDK contacts `Connection` on UDP 30030 (`src/connection.cpp`), which returns the client's IP. Later commands go to `Commands` on UDP 20020 (`src/command.cpp`).
5. Decode: `Server` (`src/server.cpp`) calls `decode_request()` in `src/protocol.cpp`, looks up the handler by command set and ID, runs its `answer()` on the `Robot`, and sends the encoded reply.
6. Step: before each actuation, `onSimulationBeforeActuation()` in `plugin.cpp` calls `Robot::do_step()` (`src/robot/robot.cpp`). It reads wheels, IMU, distance sensors, gripper, vision, camera and servos.
7. Control: the same `do_step()` runs active actions (`src/robot/action.cpp`), then gimbal, chassis, LED, servo and gripper control. New targets leave through the virtual `forward_*` methods.
8. Simulator output: `coppeliaSim_plugin/coppeliasim_robot.cpp` turns `forward_*` and `read_*` into CoppeliaSim calls such as `simSetJointTargetVelocity`.
9. Telemetry: at the end of the step, `RoboMaster::do_step()` runs `Commands::do_step()`. Each `Topic` (`src/topic.cpp`) sends its `Subject` data from `include/command_subjects.hpp` at the subscribed rate.
10. Video: `src/streamer.cpp` passes the camera image to `Encoder` (`src/encoder.cpp`, H264 through `libx264rgb`) and sends it over TCP port 40921, or over UDP if chosen.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/README.md) | Install, build and run steps, including the options of the dummy program `test`. |
| [`examples/`](https://github.com/jeguzzi/robomaster_sim/tree/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/examples) | Python scripts for the DJI SDK. Start with `discover.py`, `client.py`, `chassis.py` and `camera.py`. |
| [`include/robot/robot.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/robot/robot.hpp) | Abstract `Robot` class. Its virtual `read_*` and `forward_*` methods are the boundary to any simulator. |
| [`src/robot/robot.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/robot/robot.cpp) | `Robot::do_step()`, the main update order, plus action submission and LED control. |
| [`include/utils.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/utils.hpp) | Shared types: `ControllableValue` (current, target, desired), `Pose2D`, `WheelValues`, servo unit conversion. |
| [`src/robot/`](https://github.com/jeguzzi/robomaster_sim/tree/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/robot) | Module code: `chassis.cpp` (mecanum kinematics, odometry), `gimbal.cpp`, `arm.cpp`, `action.cpp`, `led.cpp`, `vision.cpp`. |
| [`src/protocol.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/protocol.cpp) | Packet format: 0x55 header, CRC8, CRC16, `encode_msg()`, `decode_request()` (checks only the CRC8) and the discovery message. |
| [`src/server.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/server.cpp) | UDP server base class. `register_message` in `include/server.hpp` links a message type to its handler. |
| [`src/command.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/command.cpp) | List of supported messages and subjects, subscriptions, and the heartbeat timeout. |
| [`include/command_messages.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/command_messages.hpp) | Request, response and `answer()` for each SDK command. Best place to check whether a command does anything. |
| [`include/command_subjects.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/command_subjects.hpp) | Telemetry the SDK can subscribe to, with 64-bit IDs, units and byte layout. |
| [`include/action.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/action.hpp) | SDK versions of the actions, which push progress messages to the client. |
| [`include/event.hpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/include/event.hpp) | Pushed events: vision detections, armor hits and IR hits. A UART event is defined, but its creation is commented out. |
| [`src/streamer.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/streamer.cpp) | TCP and UDP video streaming; `src/encoder.cpp` does the H264 encoding. |
| [`src/dummy_robot.cpp`](https://github.com/jeguzzi/robomaster_sim/blob/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/src/dummy_robot.cpp) | Simple physics backend with fixed sensor values. `src/rt_dummy_robot.cpp` steps it from a timer. |
| [`coppeliaSim_plugin/`](https://github.com/jeguzzi/robomaster_sim/tree/7df9b554bcdf3fd97d0c74e650374b4a89e914eb/coppeliaSim_plugin) | `plugin.cpp` (script functions, robot creation), `coppeliasim_robot.cpp` (simulator backend), `simRobomaster.lua`. The Lua API is documented in `lua_api.md`. |

## To run it on your robot

- Other simulator: subclass `Robot` (`include/robot/robot.hpp`) and implement every pure virtual `read_*` and `forward_*` method. `DummyRobot` in `src/dummy_robot.cpp` is the smallest example.
- Other scene model: match the object names at the top of `coppeliaSim_plugin/plugin.cpp`, such as `front_left_wheel_joint`, `gimbal_yaw_motor`, `servo_motor_`, `Vision_sensor` and `GyroSensor`. A missing wheel or chassis LED aborts creation.
- Chassis size: change `axis_x` 0.1, `axis_y` 0.1 and `wheel_radius` 0.05 in `include/robot/chassis.hpp`, and also the defaults `l = 0.2` and `radius = 0.05` in `src/robot/chassis.cpp`, which odometry uses.
- Drive type: `wheel_speeds_from_twist()` and `twist_from_wheel_speeds()` in `src/robot/chassis.cpp` assume four mecanum wheels. Swerve or a wheel-legged chassis needs new kinematics and wheel types.
- Gimbal: `include/robot/gimbal.hpp` sets yaw limits of -250 to 250 deg, pitch -30 to 25 deg and maximum speed 540 deg/s. The control time constant `tau` = 0.5 s is in `src/robot/gimbal.cpp`.
- Arm: link length `L` = 0.12 m, `ZERO` and `OFFSET` are in `include/robot/arm.hpp`. Joint limits are typed as numbers in both `safe_motor_angles()` and `limit_motors()` in `src/robot/arm.cpp`.
- Network: pass the robot IP and prefix length as `ip/prefix` when creating the robot. Ports are fixed: 30030 and 20020 in `src/robomaster.cpp`, 40921 and 11111 in `src/streamer.cpp`, 39393, 40927 and 45678 in `src/discovery.cpp`.
- Vision targets: `init_vision()` in `coppeliasim_robot.cpp` detects models named `RoboMaster` as robots and `Bill` as people. Add other names with `set_vision_class`.

## Worth reusing

- `src/protocol.cpp` and `include/protocol.hpp`: DJI SDK packet encoding, decoding and CRC tables. Needs spdlog; the header also includes `robot/robot.hpp`.
- `include/command_messages.hpp` and `include/command_subjects.hpp`: readable reference for S1 and EP command IDs, byte layouts and units. Tied to `Robot`.
- `src/robot/chassis.cpp`: short mecanum forward and inverse kinematics with odometry. Includes `robot/robot.hpp`, but the math uses only `include/robot/chassis.hpp` and `include/utils.hpp`.
- `src/encoder.cpp`: small RGB24 to H264 encoder set for low latency. Needs FFmpeg built with libx264 and spdlog.
- `DummyRobot` with the `test` program: a stand-in robot for testing SDK scripts without hardware or CoppeliaSim. Needs Boost, spdlog and FFmpeg.
- `src/robot/action.cpp`: goal-based moves for chassis, arm, servo and gimbal with progress tracking. Depends on `Robot`.

## Watch out

- It models DJI's S1 and EP, not competition robots. The shown code has no referee system, barrel heat or projectile physics; the blaster interface in `Robot` only drives an LED.
- Hit events look unfinished: `Robot::do_step()` discards the results of `read_hit_events()` and `read_ir_events()`, and the CoppeliaSim versions return empty lists. `--armor_hits` may therefore send nothing.
- Some telemetry is fake: battery is always 88 percent, `GetSn` returns `serial_1234`, and sensor adapter ADC values are 548. Position and velocity report 0 for the angle, which the comments say copies the firmware.
- After 3.0 s without a heartbeat, `Commands::unconnect()` stops actions and video but does not call `chassis.stop()` itself. Wheels set by a plain speed command may keep turning.
- In the plugin, the IO thread handles commands while the simulator thread runs `do_step()`. No lock is visible in the shown code, although both use the same robot and publisher data.
- Only one vision detector runs at a time: `Vision::set_enable()` ignores a new mask until it is set to 0. The CoppeliaSim setup registers only robots and people.
- Likely bugs: `submit_action()` lets servo ID 3 past its bounds check on a 3-item array; `Gimbal::fixed_angles()` tests `frame.yaw` for pitch too; `read_camera_image()` uses an undefined `handle` for CoppeliaSim before 4.4.
- README slips: it runs `discovery.py`, but the file is `discover.py`, and one Ubuntu command lacks the word `install` (`sudo apt cmake gcc git`). Prebuilt plugins only fit the CoppeliaSim version in their file name.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
