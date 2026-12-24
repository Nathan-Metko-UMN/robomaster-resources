# SJTU-RM-Engineering-Arm-Sim: MATLAB kinematics simulator for a 6-DOF engineer arm

<!-- source: https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim -->
<!-- section: embedded/engineer-control -->
<!-- about: MATLAB simulator for a 6-DOF engineer arm with analytical inverse kinematics, a slider GUI and a 1000-pose accuracy test. -->

MATLAB simulator for the small 6-DOF arm of a RoboMaster engineer robot, indexed under Shanghai Jiao Tong University. It solves forward and analytical inverse kinematics with the same logic as the arm's C++ firmware, and adds a slider GUI and an accuracy test. Kinematics only; the firmware is not included.

[Repository](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim) · MATLAB · Jiaoloong (Shanghai Jiao Tong University) · license: MIT · last change 2025-12-15

## What you need

- MATLAB R2018b or later
- Optional: Robotics Toolbox for MATLAB by Peter Corke, used only for a cross-check in `Test_Accuracy.m`

## Build and run

1. Put the repository files in one folder and make it the current folder in MATLAB.
2. To model your own arm, edit the link dimensions, DH table and joint zero offsets in `ArmConfig.m`. The simulator and the solver both read from it.
3. Run `App_Simulator` and move the sliders for X, Y, Z, roll, pitch and yaw. The window draws the arm, the tool direction and a ghost of the target; the title turns red if the target is unreachable.
4. Run `Test_Accuracy` to send 1000 random poses through forward, inverse and forward kinematics again. It prints the number of failures and the maximum position error.

## Where things are

| Path | What is there |
|---|---|
| [`ArmConfig.m`](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim/blob/main/ArmConfig.m) | Configuration class: arm dimensions, DH table, joint zero offsets |
| [`RMArm.m`](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim/blob/main/RMArm.m) | Kinematics class with static methods `fkine` (forward) and `ikine` (inverse) |
| [`App_Simulator.m`](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim/blob/main/App_Simulator.m) | Slider GUI with live drawing of the arm and solver status |
| [`Test_Accuracy.m`](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim/blob/main/Test_Accuracy.m) | 1000-pose closed-loop accuracy test, with optional Robotics Toolbox comparison |
| [`README.md`](https://github.com/AzureDescent/SJTU-RM-Engineering-Arm-Sim/blob/main/README.md) | Chinese README: file roles, usage, algorithm summary |

## Good to know

- Inverse kinematics is closed-form: it subtracts the tool length to find the wrist center, solves J1 to J3 with the law of cosines, then gets J4 to J6 from the remaining rotation matrix.
- The method relies on a spherical wrist and a wrist center that depends only on J1 to J3. An arm with a different joint layout needs a new solver in `RMArm.m`, not just new numbers in `ArmConfig.m`.
- Frames follow the standard DH convention, with the origin at the center of the base. Convert your parameters first if your arm uses modified DH.
- The README's sample test output shows 0 failures in 1000 poses and a maximum closed-loop position error of 2.34e-06 m. This checks the math against itself, not against a real arm.
- Version 2 fixed the `atan2` quadrant logic for J4 and J6 when sin(J5) > 0. The earlier `sign()` shortcut flipped the wrist by 180 degrees and gave a 12.6 cm closed-loop error.
- The README says the logic matches the firmware file `arm.cpp`, but that file is not in this repository and no link to it is given.
- The README does not mention dynamics, motor torque, collision checking or path planning. It also gives no arm dimensions, joint limits or season.
- MIT license. The repository was created and last changed on 2025-12-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
