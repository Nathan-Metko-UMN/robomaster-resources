# Vision_Control: ROS 2 gimbal and chassis control on the onboard computer (IRobot, 2024)

<!-- source: https://github.com/IRobot-Algorithm/Vision_Control -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: ROS 2 Galactic nodes that run gimbal and chassis control on a real-time Linux computer over two CAN buses, with an STM32 C board sending IMU and remote data by USB. -->

Runs gimbal and chassis control as ROS 2 nodes on a Linux onboard computer instead of the STM32. An STM32 C board only sends IMU and remote control data over USB; the computer drives motors over two CAN buses. By IRobot (Xidian University). The README mentions a test robot but does not name its type.

[Repository](https://github.com/IRobot-Algorithm/Vision_Control) · C++ · IRobot (Xidian University) · 2024 · license: not stated · last change 2024-03-16

## What you need

- ROS 2 Galactic (README says it cannot be Foxy)
- Linux with a real-time kernel, for example 5.15.133-rt69
- libusb 1.0.26 (other versions allowed)
- Eigen3
- STM32 C board connected by USB, seen as virtual COM port 0483:5740
- Two CAN interfaces on the computer: can0 for chassis, can1 for gimbal
- Four chassis wheel motors, plus yaw, pitch, feeder and two friction wheel motors (models not stated)
- Remote control with two 3-position switches, two sticks and a wheel
- Docker (optional)

## Build and run

1. Install ROS 2 Galactic, Eigen3, a real-time kernel and libusb 1.0.26. Run the libusb `listdevs` example to confirm that USB devices are listed.
2. Or use Docker: pull `ghcr.io/shitoujie/vision_control:latest`, or run `docker build -t vc_develop_image .` in `docker/develop`. Start with `--privileged --network host -v /dev:/dev`; mount your workspace at `/ros_ws`.
3. Build with `colcon build`, then `source install/setup.bash`. If you build packages one at a time, build `skider_interface` first. `sh/clean.sh` removes old build output.
4. Find the C board with `lsusb`, then give access with `./sh/usb.sh` or `sudo chmod 777 /dev/bus/usb/003/*`, using your bus number.
5. Run `./sh/can.sh`, then check the bus order: `candump can0` should show the chassis and `candump can1` the gimbal.
6. Check the parameter file paths in the launch files, and the control path, auto-aim path and computer password in the `sh/` scripts.
7. Launch in order: `ros2 launch skider_hw skider_hw.launch.py`, `ros2 launch skider_sensor skider_sensor.launch.py`, `ros2 launch skider_control skider_control.launch.py`.
8. Or start with `sh/control.sh` and stop with `./sh/kill_control.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/IRobot-Algorithm/Vision_Control/blob/master/README.md) | Setup, wiring checks, motor IDs, remote layout, launch and Docker steps |
| `src/skider_interface` | Custom ROS 2 message interfaces; the other packages depend on it |
| `src/skider_hw` | Low-level hardware communication nodes |
| `src/skider_sensor` | Sensor data processing nodes |
| `src/skider_control` | One gimbal control node and one chassis control node |
| [`firmware`](https://github.com/IRobot-Algorithm/Vision_Control/blob/master/firmware) | STM32 firmware, based on the IRobot 2022 gimbal framework (Qylann/gimbal-standard) |
| [`docker/`](https://github.com/IRobot-Algorithm/Vision_Control/tree/master/docker) | Dockerfiles for development (`develop`) and deployment (`deploy`) |
| [`sh/`](https://github.com/IRobot-Algorithm/Vision_Control/tree/master/sh) | Scripts for USB access, CAN setup, cleaning, starting and stopping |
| [`can.md`](https://github.com/IRobot-Algorithm/Vision_Control/blob/master/can.md) | By its name, notes on CAN; not described in the README |
| [`TODO.md`](https://github.com/IRobot-Algorithm/Vision_Control/blob/master/TODO.md) | By its name, open tasks; read it to judge what is unfinished |

## Good to know

- Gimbal feedback CAN IDs: AMMOR 0x201 and AMMOL 0x202 (by name, the friction wheels), ROTOR 0x203 (by name, the feeder wheel), yaw 0x205, pitch 0x206. Chassis feedback IDs are given as 200 + wheel index.
- Wheel numbering, drawn with the battery side at the top: 1 top right, 2 top left, 3 bottom left, 4 bottom right. The wheel type is not stated.
- On the team's test robot the CAN1 wire colors are reversed: red is L and black is H. Check polarity before you copy the wiring.
- The USB device number changes at each reconnect, while the bus number usually stays the same, so permissions are set for the whole bus.
- `gimbal_demo_node.hpp` includes the path of a custom `target.msg` from the auto-aim code. Set this path for your own setup.
- If something fails, the README says to check script paths and password, whether parameter files load, and whether can0 and can1 are swapped. Its `docker run` command for the pulled image writes `ghcr/` where the pull command uses `ghcr.io/`.
- The README does not explain how to build or flash the STM32 firmware. `firmware` looks like a Git submodule (there is a `.gitmodules` file), so check that its source is still available.
- The README gives no control rates, latency or test results, and does not describe the control algorithms or tuning.
- No license is stated, so reuse terms are unclear. The repository was last changed on 2024-03-16.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
