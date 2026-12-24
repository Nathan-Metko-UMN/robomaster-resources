# RM_Dron_mujoco_sim: MuJoCo quadrotor simulator with PX4 controllers and ROS 2

<!-- source: https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Quadrotor simulator on MuJoCo 3.3.7 and ROS 2 Humble with PX4 v1.14.3 control code, simulated stereo and mono cameras, 8x8 ToF and a noisy IMU. -->

A desktop simulator for a generic 1 kg quadrotor, by GitHub user Spaaaace-yyj (team not stated). It runs PX4 v1.14.3 position, attitude and rate control classes on MuJoCo physics and publishes camera, ToF and IMU data over ROS 2. It is not full PX4 SITL and has no RoboMaster shooter or armor plate features in its README.

[Repository](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim) · C++ · license: not stated · last change 2026-12-18

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- MuJoCo 3.3.7, installed with pip inside a Conda environment
- C++17 compiler, CMake, colcon, `libglfw3-dev`
- `px4_msgs` branch `release/1.14`, not main (a copy is in `src/px4_msgs`; its branch is not stated)
- ROS packages: joy, tf2-ros, sensor-msgs, nav-msgs, rosgraph-msgs, std-srvs
- GPU with EGL/OpenGL for camera images
- Optional: Jumper T14 transmitter in USB Joystick mode, no receiver needed

## Build and run

1. Leave Conda with `conda deactivate`, then `source /opt/ros/humble/setup.bash`. Install the apt packages listed in README section 1.
2. Put `drone_sim` and `px4_msgs` in the `src` folder of a colcon workspace. This repository already has both under `src/`.
3. Build: `colcon build --packages-up-to drone_sim --cmake-args -DCMAKE_BUILD_TYPE=Release -DCONDA_PYTHON=<conda env python> -DPython3_EXECUTABLE=/usr/bin/python3 -DPYTHON_EXECUTABLE=/usr/bin/python3`
4. Start: `source install/setup.bash`, then `ros2 launch drone_sim sim.launch.py`. Add `joy:=false` if no transmitter is connected.
5. In the Drone panel, tick Armed. In HOLD mode the drone takes off to the target, by default (0, 0, 1) m.
6. Try external control: `ros2 run drone_sim offboard_demo.py --ros-args -p north:=2.0 -p east:=1.0 -p altitude:=2.0`
7. For a transmitter, check axes with `ros2 topic echo /joy`, set `joy.axis.*` and `joy.sign.*` in `src/drone_sim/config/sim.yaml`, then restart. RC mode does not hold altitude; arming needs throttle below 10%.
8. Test: `colcon test --packages-select drone_sim`, then `colcon test-result --verbose`. With the simulator running, `python3 src/drone_sim/tests/ros_smoke.py` arms and flies the drone.

## Where things are

| Path | What is there |
|---|---|
| [`src/drone_sim/src/drone_controller.cpp`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/src/drone_controller.cpp) | PX4 controller adapter, frame conversion, flight modes, input timeouts, motor mixing |
| [`src/drone_sim/src/ros_bridge.cpp`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/src/ros_bridge.cpp) | ROS 2 messages, services, joystick mapping, TF and sensor timing |
| [`src/drone_sim/src/camera_renderer.cpp`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/src/camera_renderer.cpp) | Off-screen camera rendering, grayscale and depth conversion |
| [`src/drone_sim/src/imu_noise.cpp`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/src/imu_noise.cpp) | MEMS IMU error model: noise, bias, scale factor, quantization, saturation |
| [`src/drone_sim/config/`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/tree/main/src/drone_sim/config) | Simulator settings plus front-stereo and down-stereo sensor layouts (YAML) |
| [`src/drone_sim/docs/SENSOR_RIG.md`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/docs/SENSOR_RIG.md) | Sensor topics, layout switching and checks |
| [`src/drone_sim/scenes/`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/tree/main/src/drone_sim/scenes) | MuJoCo scenes: `arena.xml` is the large obstacle scene, `drone.xml` the small one |
| [`src/drone_sim/launch/`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/tree/main/src/drone_sim/launch) | `sim.launch.py` is the main launch file; `vins_hover.launch.py` is not explained in the README |
| [`src/drone_sim/scripts/offboard_demo.py`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/scripts/offboard_demo.py) | Example that sends heartbeat and setpoints, then requests OFFBOARD and arms |
| [`src/drone_sim/third_party/px4/`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/tree/main/src/drone_sim/third_party/px4) | PX4 v1.14.3 control and math source files |
| [`src/drone_sim/tests/`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/tree/main/src/drone_sim/tests) | Headless, IMU noise, sensor fault, sensor rig and ROS integration tests |
| [`src/drone_sim/TEST_RESULTS.txt`](https://github.com/Spaaaace-yyj/RM_Dron_mujoco_sim/blob/main/src/drone_sim/TEST_RESULTS.txt) | Recorded test results; contents not reviewed for this note |

## Good to know

- Control uses MuJoCo ground truth. There is no PX4 EKF, Commander, uORB scheduling, parameter service, MAVLink or full control allocation, so it cannot validate full PX4 behavior.
- Physics omits motor delay, propeller aerodynamics, wind, ground effect and body drag. The README warns against using its gains on a real flight controller.
- The model is an example: 1 kg, inertia 0.006/0.006/0.010 kg·m², rotors at ±0.12 m, 0 to 6 N each. The rate gains are tuned to this model.
- Offboard accepts position, velocity and acceleration setpoints only. Send heartbeat for at least 1 s before switching, and keep both streams going (20 Hz advised). A 0.5 s gap returns it to HOLD.
- Default sensors: 60 mm front stereo pair, downward mono camera and downward 8x8 ToF. Cameras request 30 Hz, ToF 15 Hz, IMU 500 Hz. Actual camera rate depends on the GPU and simulation speed.
- Cameras are ideal pinholes: no distortion, exposure or rolling shutter. A UI panel can force white or black images and invalid ToF data to test perception failures.
- The scene is 30 x 30 m with boxes, walls and pillars that collide. No obstacle avoidance or planner is included; you connect your own through ROS 2.
- Map is ENU, body is FLU, PX4 topics use NED/FRD. Set `use_sim_time=true` in other nodes and Best Effort QoS for RViz images. Keep real flight controllers from publishing the same /fmu topics on the same ROS_DOMAIN_ID.
- GitHub shows no repository license. `src/drone_sim` has its own `LICENSE`, `MUJOCO_LICENSE` and `THIRD_PARTY.md`; read these before reuse. README commands contain the author's own Conda path, which you must replace.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
