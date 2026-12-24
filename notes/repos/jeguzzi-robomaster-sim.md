# RoboMaster S1 and EP simulator for CoppeliaSim

<!-- source: https://github.com/jeguzzi/robomaster_sim -->
<!-- section: s1-ep/projects -->
<!-- about: Known problems and fixes from the issue threads of jeguzzi/robomaster_sim. -->

Emulates the S1 and EP firmware and remote API, so DJI's Python SDK controls simulated robots like real ones. Supports CoppeliaSim 4.0 to 4.10, with prebuilt plugins to download. Adds a Lua API, a distance sensor model and a dummy-physics test tool.

[Repository](https://github.com/jeguzzi/robomaster_sim) · C++ · license: MIT · last change 2026-03-11 · **[Code tour](../code-tours/jeguzzi-robomaster-sim.md)**

## Known problems and fixes

- **EP gripper does not move in CoppeliaSim 4.9: "Failed moving gripper state: current state [21] != target state [1]"** Gripper code used the old signals API; fixed by PR #6. Pull, recompile, reinstall, run a real time simulation. Test in the command prompt: simRobomaster = require('simRobomaster'); simRobomaster.set_gripper_target(0, "close"). Reporter still failed on Pro 4.9.0 rev6 but it worked on Edu 4.10.0. ([issue 5](https://github.com/jeguzzi/robomaster_sim/issues/5))
- **EP arm moves in the opposite direction and its links come apart in CoppeliaSim 4.10** Owner updated the arm model for recent CoppeliaSim versions; reporter confirmed it. Pull the latest code and check with scenes/test_pick_and_place.ttt. Limits: arm-body collisions are ignored; physics accuracy is not the main goal, so models may need work for grasp learning. ([issue 7](https://github.com/jeguzzi/robomaster_sim/issues/7))
- **SDK cannot connect in CoppeliaSim stepping mode: "scan_robot_ip: exception timed out"** The simulation must be running while the SDK connects, because the robot sends a discovery message every second. Order: client.setStepping(False); sim.startSimulation(); ep_robot.initialize(conn_type="sta"); then client.setStepping(True). Tested by the owner. ([issue 4](https://github.com/jeguzzi/robomaster_sim/issues/4))
- **"Address already in use" when pressing play in CoppeliaSim after starting ./test** ./test starts a separate dummy robot on the same IP, so the two clash. Do not run it with CoppeliaSim, or give each a different IP. Just press play and run a normal RoboMaster SDK Python script such as examples/led.py. ([issue 3](https://github.com/jeguzzi/robomaster_sim/issues/3))
- **ep_robot.sensor.sub_distance always returns [0,0,0,0] in the simulator** Early versions had no distance sensors in the CoppeliaSim model. The owner added them later: update, read the README, and start from the scenes playground_tof_ep or playground_tof_s1. ([issue 1](https://github.com/jeguzzi/robomaster_sim/issues/1))
- **/joint_states never changes for the arm joints and /joint_states_p is not published (ROS 2, CoppeliaSim 4.10)** /joint_states is built from /joint_states_p, so it stays frozen if the latter is missing. Owner says ros2 launch robomaster_ros main.launch model:=ep sets everything up and that the current version works in his test. Suggested, not confirmed by the reporter. ([issue 8](https://github.com/jeguzzi/robomaster_sim/issues/8))
- **Can the simulator be used with the official RoboMaster app?** No. The app uses a different, closed-source protocol from the RoboMaster SDK. Use an SDK client to connect to the simulated robot. ([issue 9](https://github.com/jeguzzi/robomaster_sim/issues/9))
- **Is there a URDF or SDF of the RoboMaster EP for Gazebo or PyBullet?** Yes. URDF/xacro models are in the robomaster_description package of the jeguzzi/robomaster_ros repository (ROS 2), with documentation at jeguzzi.github.io/robomaster_ros. ([issue 2](https://github.com/jeguzzi/robomaster_sim/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
