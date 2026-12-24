# rm_suspension: rigid-body suspension simulator for RoboMaster chassis (2020)

<!-- source: https://github.com/qiayuanl/rm_suspension -->
<!-- section: mechanical/chassis -->
<!-- about: C++ and ROS 1 simulator for checking RoboMaster suspension designs in drop, stairs, ramp jump, braking and diagonal ramp scenes, with RViz and rqt_plot output. -->

A C++ ROS package by Qiayuan Liao that simulates how a wheeled RoboMaster chassis and its suspension behave in five test scenes, so spring and geometry choices can be checked before building. It ships with demo parameters and an RViz layout. The team is not named.

[Repository](https://github.com/qiayuanl/rm_suspension) · C++ · 2020 · license: GPL-3.0 · last change 2020-03-24

## What you need

- ROS 1 with a catkin workspace (used for visualization and parameter loading; no ROS version stated)
- Eigen (`libeigen3-dev` on Ubuntu)
- Ubuntu 16.04 or 18.04 are the only systems mentioned
- RViz and rqt_plot for viewing results
- Optional: `rm_description` demo package from release 1.0, for visualization only
- SolidWorks, which the README uses to compute inertia values for your own robot
- Optional: SolidWorks plugin `sw_urdf_exporter`, to export a URDF of your own robot for display

## Build and run

1. Install ROS, then install Eigen with `sudo apt-get install libeigen3-dev -y`.
2. Clone `https://github.com/qiayuanl/rm_suspension` into the source folder of your catkin workspace.
3. Optional: download `rm_description.tar.xz` from release 1.0 and unpack it into the same workspace to see the robot model.
4. In the workspace root run `catkin_make`, then `source devel/setup.bash`.
5. In a new terminal run `roslaunch rm_suspension run_sim.launch`. RViz opens.
6. In RViz press Ctrl+O and open `sim.rviz` from `rm_suspension/config`.
7. Choose a simulation scene from the options printed in the terminal.
8. To test another design, edit `config/sim_param.yaml` and relaunch. Relaunching is required after every parameter change.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qiayuanl/rm_suspension/blob/master/README.md) | Setup, usage and parameter notes in both English and Chinese |
| `config/sim_param.yaml` | Robot, suspension and wheel parameters to edit for your own design |
| `config/sim.rviz` | RViz layout to load after launch |
| `launch/run_sim.launch` | Launch file that starts the simulation and RViz |
| [`main.cpp`](https://github.com/qiayuanl/rm_suspension/blob/master/main.cpp) | Top-level C++ source file |
| [`src/`](https://github.com/qiayuanl/rm_suspension/tree/master/src) | C++ source folder |
| [`include/`](https://github.com/qiayuanl/rm_suspension/tree/master/include) | C++ header folder |
| [`msg/`](https://github.com/qiayuanl/rm_suspension/tree/master/msg) | ROS message definitions |
| [`CMakeLists.txt`](https://github.com/qiayuanl/rm_suspension/blob/master/CMakeLists.txt) | Build configuration |
| [`package.xml`](https://github.com/qiayuanl/rm_suspension/blob/master/package.xml) | ROS package manifest and dependencies |

## Good to know

- Five scenes: a drop from 0.5 m, driving down stairs, the ramp jump, braking from maximum speed, and crossing the ramp diagonally.
- The README names two plots as most useful: `spring_length` shows whether spring travel is used up, and `base_twist/angular` shows how the body rotates.
- All suspensions and wheels take their parameters from `suspension_0` and `wheel_0`, so the documented setup does not cover different values per corner.
- The URDF model does not feed the calculation. Mass and inertia changes must be entered in `config/sim_param.yaml`, with inertia taken about the origin of the body's own frame.
- Axis rules: chassis forward is +X, and each suspension frame's X axis must be parallel to its wheel's X axis.
- `suspe_q_offset` must be set from the spring length limit of your design. The demo uses -0.32 rad.
- The README gives no comparison with a real robot and does not describe the contact or tire model, so accuracy is unknown.
- Last change was 2020-03-24. The build uses `catkin_make`, so ROS 2 would need a port. Check scene dimensions against the current field before relying on results.
- License is GPL-3.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
