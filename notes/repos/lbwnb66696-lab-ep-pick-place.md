# ep_pick_place: ROS 2 fixed-point pick-and-place for RoboMaster EP, simulated and real

<!-- source: https://github.com/lbwnb66696-lab/ep_pick_place -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble package that makes a RoboMaster EP pick up a bottle at a preset point, turn 45 degrees and place it, in CoppeliaSim or on the real robot, without vision. -->

A ROS 2 Humble package in which a RoboMaster EP picks up a water bottle at a calibrated point, turns its chassis 45 degrees, sets the bottle down and returns. It is a robotics course group's lab project. The README says both CoppeliaSim and real-robot tests were completed.

[Repository](https://github.com/lbwnb66696-lab/ep_pick_place) · Python · license: not stated · last change 2026-09-13

## What you need

- RoboMaster EP with arm and gripper (not a competition robot)
- Ubuntu 22.04 x86_64; the authors ran it in VMware Workstation on Windows
- ROS 2 Humble, Python 3.10
- RoboMaster ROS 2 driver that provides the `robomaster_msgs` actions (not in this repository)
- CoppeliaSim Edu 4.10.0 rev0 with its ZMQ Remote API, for simulation
- Wi-Fi connection to the robot's own hotspot (AP mode)
- A water bottle as the target object on the real robot; the simulation uses a cylinder

## Build and run

1. Put the package in the `src` folder of a ROS 2 workspace that also has the RoboMaster driver and `robomaster_msgs`. The authors' workspace is `/home/lemon/arm_ws`.
2. Build: `source /opt/ros/humble/setup.bash`, then `colcon build --packages-select ep_pick_place --symlink-install`, then source `install/setup.bash`.
3. For simulation, set the CoppeliaSim install path and scene path in `launch/simulation.launch.py`, then run `ros2 launch ep_pick_place simulation.launch.py`.
4. Watch progress: `ros2 topic echo /pick_place/status std_msgs/msg/String`.
5. For the real robot, join the EP hotspot. If using a VM, bridge its network to the Windows Wi-Fi card and check that Ubuntu gets an address on the robot's subnet.
6. Check the points and limits in `config/pick_place_hardware.yaml`, clear the area and keep an emergency stop or power switch within reach.
7. Start: `ros2 launch ep_pick_place hardware.launch.py run_count:=5 rotation_angle_deg:=45.0 gripper_power:=0.15 auto_start:=false start_driver:=true`.
8. Before each round, put the bottle at point A, then send one confirmation: `ros2 topic pub --once /pick_place/start std_msgs/msg/Bool "{data: true}"`. Do not queue several.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lbwnb66696-lab/ep_pick_place/blob/main/README.md) | Setup, interfaces, action sequence, parameters and safety rules, in Chinese |
| `ep_pick_place/pick_place_node.py` | Simulation task node; also resets and checks the target object through the CoppeliaSim ZMQ Remote API |
| `ep_pick_place/hardware_pick_place_node.py` | Real-robot task node with position checks, per-round confirmation and CSV logging |
| `config/pick_place.yaml` | Simulation points, safe heights, workspace limits, scene object paths, timeouts, run mode |
| `config/pick_place_hardware.yaml` | Calibrated real-robot points and safety parameters |
| `launch/simulation.launch.py` | Starts CoppeliaSim, the driver, robot state publishing, the task node and rosbag |
| `launch/hardware.launch.py` | Starts the driver with `conn_type=ap`, the real-robot node and rosbag |
| [`package.xml`](https://github.com/lbwnb66696-lab/ep_pick_place/blob/main/package.xml) | ROS 2 package manifest; check it for dependencies |
| [`test/`](https://github.com/lbwnb66696-lab/ep_pick_place/tree/main/test) | Test folder; the README does not describe its contents |

## Good to know

- There is no vision. On the real robot, the bottle must stand at the preset point A and be put back by hand before every round. In simulation, the node resets the target object itself.
- Real-robot points (x, z) in m: home (0.083, 0.058), pick A (0.160, 0.020), place B (0.209, 0.020), safe height 0.120. These are the authors' calibration, so recheck them on your robot.
- Arm, gripper and chassis are driven through the ROS 2 actions `/move_arm`, `/gripper` and `/move`. Simulation and hardware use the same interfaces but separate nodes and config files.
- Each arm target is checked against software workspace limits before it is sent, then against `/arm_position`. Tolerance is 0.010 m, or 0.020 m at safe height because the extended arm does not settle accurately.
- On real-robot faults, the node pauses the gripper and stops. By default it does not home the arm or correct the heading. If a chassis turn is not confirmed, it blocks the next round.
- Round 1 turns at 0.2618 rad/s and rounds 2 to 5 at 0.5236 rad/s. The stated goal is at least 4 successes in 5 rounds, but the README gives no measured success rate.
- The README does not say which RoboMaster ROS 2 driver to install or where to get it. The file list shows no obvious folder for the CoppeliaSim scene, so you may need to build your own.
- Paths under `/home/lemon/arm_ws` appear throughout the README, including the default log and rosbag folders. Expect to change them.
- No license is stated. The repository was created and last changed on 2026-09-13.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
