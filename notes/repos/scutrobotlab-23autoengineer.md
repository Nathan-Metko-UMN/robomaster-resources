# 23AutoEngineer: automatic ore pickup and exchange, SCUT South China Tiger, 2023

<!-- source: https://github.com/scutrobotlab/23AutoEngineer -->
<!-- section: vision/engineer-vision -->
<!-- about: SCUT's 2023 engineer project for automatic ore pickup and exchange, with 6D pose dataset tools, a vision PDF and arm-planning code linked as submodules. -->

Vision and arm-planning code that lets an engineer robot pick up gold ore and place ore in the exchange station without manual arm control. Made by South China Tiger (South China University of Technology) for the 2023 season. The team says the method works, but deploying the ore recognition model is still an open problem.

[Repository](https://github.com/scutrobotlab/23AutoEngineer) · Python · SouthChinaTiger (South China University of Technology) · 2023 · license: Technical exchange only; no commercial use without the authors' permission · last change 2023-10-21

## What you need

- RGB module camera at the front of the small three-axis stage, for ore pose
- Two industrial cameras, one on each side of the robot, for the exchange slot
- Robot arm matching the team's 2023 national finals engineer
- Main controller connected to the vision computer over serial
- ROS Noetic
- OpenCV 4.7
- Keras
- OpenVINO
- Embedded side: an RTOS or any environment that can run a loop, plus C `math.h`

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/scutrobotlab/23AutoEngineer/blob/master/readme.md) | Overview in Chinese: features, dependencies, method, open problems |
| Vision PDF in the top folder (Chinese file name, starts with RM2023) | Detailed description of the vision part; the README points here for details |
| [`.gitmodules`](https://github.com/scutrobotlab/23AutoEngineer/blob/master/.gitmodules) | Links to the two embedded control submodules, `ArmMotionPlan_array` and `StationLinearPath` |
| [`Linemod-Real/`](https://github.com/scutrobotlab/23AutoEngineer/tree/master/Linemod-Real) | Python scripts whose names cover recording, registration, ground-truth poses and label files for real images |
| PDF in Linemod-Real/ (Chinese file name) | Second PDF, titled as the team's engineer vision open-source document |
| [`Linemod-Real/README.md`](https://github.com/scutrobotlab/23AutoEngineer/blob/master/Linemod-Real/README.md) | Readme for the real-image dataset tools |
| [`Linemod-Real/doc/installation.md`](https://github.com/scutrobotlab/23AutoEngineer/blob/master/Linemod-Real/doc/installation.md) | Installation notes for the dataset tools |
| [`Linemod-Real/arucomarkers/`](https://github.com/scutrobotlab/23AutoEngineer/tree/master/Linemod-Real/arucomarkers) | ArUco marker PDF and ID list |
| [`Linemod-Real/scripts/`](https://github.com/scutrobotlab/23AutoEngineer/tree/master/Linemod-Real/scripts) | Helper scripts for model info, ground-truth files, renaming, reformatting and train/test lists |
| [`Linemod-Render/BlenderProc/`](https://github.com/scutrobotlab/23AutoEngineer/tree/master/Linemod-Render/BlenderProc) | Copy of BlenderProc, with its own README and LICENSE; makes up much of the file count |
| [`Linemod-Render/BlenderProc/README_BlenderProc4BOP.md`](https://github.com/scutrobotlab/23AutoEngineer/blob/master/Linemod-Render/BlenderProc/README_BlenderProc4BOP.md) | BlenderProc readme for BOP datasets |

## Good to know

- Ore pickup: one RGB image goes into the EfficientPose network, which estimates the 6D pose of the gold ore.
- Ore exchange: OpenCV filters light spots, sorts and finds the four slot corners, then solvePnP gives the pose. A confidence check across the two cameras selects the result.
- Vision sends a function flag, xyz position and a quaternion over serial. Quaternions were chosen for their small data size and mathematical properties. The controller can switch vision functions over the same link.
- Arm code turns the pose into a homogeneous transform, solves inverse kinematics with joint limit checks, and plans a path through a middle point. The end point is 20 cm (one ore) in front of the station and can be changed.
- The team chose vision over a custom controller because a custom controller depends on how well the operator performs in the match. They also wrote an executor that takes in trajectory data and runs the path automatically.
- The inverse kinematics fit the team's 2023 national finals engineer arm. A different arm needs its own kinematics and joint limits.
- The arm code is in two git submodules, so a plain download will not include it. Check that both submodule links still open before relying on this project.
- The README lists three open tasks: deploying the ore recognition model, raising the exchange success rate and improving path planning. It gives no success rate, timing or accuracy figures.
- No build, training or launch steps in the README. The file list, which was cut off, shows dataset tools but no EfficientPose code, weights or slot detector. Commercial use needs the authors' permission; no overall license is stated, but `Linemod-Real` and `BlenderProc` have their own.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
