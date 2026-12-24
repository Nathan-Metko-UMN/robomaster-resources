# Fluorite: ROS 2 software stack for the 2025 engineer robot, IRobot (Xidian University)

<!-- source: https://github.com/XDU-IRobot/engineer-fluorite -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 C++ stack for Xidian University IRobot's 2025 swerve engineer: MoveIt arm planning, behavior-tree ore handling, exchange vision, custom controller and four PCB designs. -->

Full C++ software for IRobot's 2025 season engineer: chassis and arm control, decision logic, arm motion planning, navigation, auto-exchange vision and a custom controller. It also holds four PCB designs. The README covers operation, CAN IDs and deployment; the detailed technical report is marked as in progress.

[Repository](https://github.com/XDU-IRobot/engineer-fluorite) · C++ · IRobot (Xidian University) · 2025 · license: not stated · last change 2025-06-16 · **[Code tour](../code-tours/xdu-irobot-engineer-fluorite.md)**

## What you need

- Control, arm planning and navigation computer: Orange Pi 5 8 GB, Ubuntu 22.04 with RT kernel, ROS 2 Humble or newer
- Vision computer: Jetson Xavier NX 8 GB, Ubuntu 20.04, JetPack, OpenCV, ROS 2 Galactic or newer
- Chassis motors: 4x 6020 (steering), 4x 3508 (drive)
- Arm motors: 1x Benmo p1010a_111, 3x DM-J8009-2EC, 2x DM-J4310-2EC, 1x 6020
- Sensors: RealSense D435i main camera on the Jetson; WIT HWT606 IMU on Orange Pi uart4
- Remote: WFLY ET16S with RF209S receiver on Orange Pi uart0
- Custom controller: self-made ESP32-S3 board with I2C multiplexer and RS232, 6x AS5600 magnetic encoders
- 2x VN-C4 vacuum pumps
- Libraries: MoveIt, behaviortree_cpp_v3, NLopt, SDL 1.2, cv_bridge, camera_info_manager, Daheng Galaxy camera SDK, wiringOP (Orange Pi), mrc-net (Jetson)

## Build and run

1. Fetch the PCB files, stored in Git LFS, with `git lfs pull`.
2. Install the listed packages on each computer, for example `apt install ros-humble-moveit*`, `ros-humble-behaviortree-cpp-v3`, `libnlopt-dev` and `libnlopt-cxx-dev`.
3. On the Jetson, also set up the runtime environment for mrc-net (`amzn/mrc-net-6d-pose` on GitHub) by following that project's guide.
4. Run the setup script: `sudo python3 ./scripts/setup_env.py -o` on the Orange Pi, or `-j` on the Jetson.
5. Build with `python3 scripts/build.py`: `-o` for Orange Pi packages, `-j` for Jetson, `-c` for the custom controller, `-d` for everything on a development PC.
6. Run `source install/setup.bash`, then on the Orange Pi `chrt -f 99 ros2 launch fluorite_bringup opi.launch.py`, or on the Jetson `ros2 launch fluorite_bringup jetson.launch.py`.
7. Optional start at boot: `sudo ./scripts/install_service.py` with `-o`, `-j` or `-c`. Remove it with `--uninstall`.
8. For a match, set the remote to SA middle, SB up, SC up, SD up, SF inner. If the robot loses control, put SA, SB, SC and SD all down.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/engineer-fluorite/blob/main/README.md) | Operator controls, hardware list, CAN ID table, architecture diagrams, setup and motor configuration screenshots (Chinese) |
| [`src/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/main/src) | Source code |
| `scripts/setup_env.py` | Environment setup for the Orange Pi or Jetson |
| `scripts/build.py` | Build script with one option per target |
| `scripts/install_service.py` | Installs or removes the systemd start-at-boot service |
| `pcb/opi5.eprj` | Expansion board for the Orange Pi 5 |
| `pcb/engineer_2025.eprj` | Chassis power relay board, chassis power distribution board (2 used), and gimbal solenoid valve driver and distribution board |
| [`MATLAB/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/main/MATLAB) | MATLAB files; the README does not describe them |
| [`.gitmodules`](https://github.com/XDU-IRobot/engineer-fluorite/blob/main/.gitmodules) | Git submodule list; check it when cloning |
| [`.github/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/main/.github) | GitHub configuration; the README shows CI status for ROS 2 Foxy through Rolling |

## Good to know

- The chassis is swerve: four 3508 drive and four 6020 steering motors share can0. The seven arm and yaw motors are on can1. The README table gives master and slave IDs, with 500 Hz feedback for the 3508 and 6020 motors.
- The arm has a large yaw, small yaw, pitch 1, pitch 2, end yaw 1, end pitch and end yaw 2. Suction cups hold ore on the arm end and in left and right storage positions.
- Behavior-tree action groups on key combinations retract the arm, pick up silver ore, and store or retrieve ore on either side, with separate retrieval commands for silver and gold. They need SC and SD up and the custom controller off.
- The arm ignores the operator while an action group runs and the client UI shows EXECUTING. Toggle SC or SD on the remote to interrupt it. Ctrl+B forces a stuck trajectory to finish.
- The arm can also be driven by the custom controller, by keyboard moves of the arm end (SC middle), or one joint at a time from the remote for debugging (SF).
- The authors warn that setting up mrc-net on the Jetson cost them about a week.
- The README gives no arm dimensions, mechanical CAD, exchange success rate or timing. Its architecture and motor setup details are in images.
- For another robot, expect to change at least the CAN IDs, motor settings, arm model and remote channel setup. The computers use fixed addresses: 192.168.1.201 (Orange Pi) and 192.168.1.202 (Jetson).
- No license is stated, so reuse terms are unclear; ask the team before reusing code or boards. The repository is archived, with the last change on 2025-06-16.

## Known problems and fixes

- **Arm control crashes with a double free or the arm jumps in keyboard mode; log: "no reference trajectory"** Race condition: while the IK thread was in SwitchTrajectory with the vector cleared, the control loop called trajectory_tracker.Update(), saw an empty trajectory and called SwitchTrajectory too. Marked fixed. A mutex on IK alone did not prevent it. ([issue 10](https://github.com/XDU-IRobot/engineer-fluorite/issues/10))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
