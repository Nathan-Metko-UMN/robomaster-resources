# Venom training: C++, ROS 2, wheel-legged balancing and Nav2 exercises (Venom)

<!-- source: https://github.com/Venom-Algorithm/training -->
<!-- section: learning/robotics-courses -->
<!-- about: Venom algorithm group's four-unit course with starter code: C++ and Git, ROS 2 with wheel-legged LQR/VMC control in MuJoCo, coordinate transforms, and Nav2 simulation. -->

Training course of the Venom algorithm group: four units with starter code covering Linux, C++ and Git; ROS 2 with wheel-legged LQR/VMC balancing in MuJoCo; coordinate transforms; and Nav2 in simulation. It is teaching material with parts left for the trainee, not robot firmware.

[Repository](https://github.com/Venom-Algorithm/training) · Python · license: not stated · last change 2026-11-25

## What you need

- Ubuntu 22.04
- C++ compiler, VS Code and Git
- GitHub account (work is submitted through a fork)
- ROS 2 Humble (named for the Nav2 unit)
- MuJoCo for the wheel-legged simulation (version not stated in the top README)
- Python for most of the example code

## Build and run

1. Fork the repository on GitHub and keep the name `training`.
2. Clone into a path with only ASCII characters: `mkdir -p ~/venom && cd ~/venom`, then `git clone https://github.com/USERNAME/training.git`.
3. Unit 1: `cd training/01-first-assignment`, open it with `code .`, then debug, fix, recompile and test `password_checker.cpp`.
4. Unit 2: follow `02-ros2-wheelleg/README.md` for environment setup, build self-check, study order and troubleshooting. The workspace is `02-ros2-wheelleg/Tutorial/ros2_ws`.
5. Add the source repository once: `git remote add upstream https://github.com/Venom-Algorithm/training.git`.
6. To get new units, commit local work, then run `git fetch upstream`, `git merge --no-edit upstream/main` and `git push origin main`.

## Where things are

| Path | What is there |
|---|---|
| [`01-first-assignment/`](https://github.com/Venom-Algorithm/training/tree/main/01-first-assignment) | Compile and debug sample `direction.cpp`, and `password_checker.cpp` with deliberate bugs to fix |
| [`02-ros2-wheelleg/README.md`](https://github.com/Venom-Algorithm/training/blob/main/02-ros2-wheelleg/README.md) | Entry point for unit 2: setup, build check, study order, assignment, troubleshooting table |
| [`02-ros2-wheelleg/Tutorial/ros2_ws/src/`](https://github.com/Venom-Algorithm/training/tree/main/02-ros2-wheelleg/Tutorial/ros2_ws/src) | Six example ROS 2 packages: first nodes, gimbal service, messages, TF2, wheel-legged bridge and simulation |
| [`02-ros2-wheelleg/Tutorial/ros2_ws/src/rm_msgs/`](https://github.com/Venom-Algorithm/training/tree/main/02-ros2-wheelleg/Tutorial/ros2_ws/src/rm_msgs) | Custom messages for chassis, gimbal target and wheel-legged commands, plus a gimbal angle service |
| [`02-ros2-wheelleg/Tutorial/tests/`](https://github.com/Venom-Algorithm/training/tree/main/02-ros2-wheelleg/Tutorial/tests) | Regression tests for the tutorial nodes, with a README |
| [`02-ros2-wheelleg/Wheel_Leg/LQR_VMC/robot_control_main.py`](https://github.com/Venom-Algorithm/training/blob/main/02-ros2-wheelleg/Wheel_Leg/LQR_VMC/robot_control_main.py) | Main control script of the original wheel-legged project |
| [`02-ros2-wheelleg/Wheel_Leg/LQR_VMC/`](https://github.com/Venom-Algorithm/training/tree/main/02-ros2-wheelleg/Wheel_Leg/LQR_VMC) | LQR update, VMC, roll and leg control, ground detection, Xbox controller input and MuJoCo models |
| [`02-ros2-wheelleg/Wheel_Leg/cal_lqr_k.m`](https://github.com/Venom-Algorithm/training/blob/main/02-ros2-wheelleg/Wheel_Leg/cal_lqr_k.m) | MATLAB file for the LQR gain, judging by its name |
| [`03-robotics-basics/code/`](https://github.com/Venom-Algorithm/training/tree/main/03-robotics-basics/code) | Python demos for transforms, a target TF demo, a big and small yaw demo, and `exercise.py` |
| [`04-nav2/README.md`](https://github.com/Venom-Algorithm/training/blob/main/04-nav2/README.md) | Nav2 unit: simulation, path planning, obstacle avoidance tests and an optional patrol node |

## Good to know

- The full `ros2_ws` path must contain no Chinese characters: the README says ROS 2 `rosidl` cannot handle non-ASCII paths and the build fails.
- The workspace has no `wheel_leg_controller` package on purpose. Writing it is the trainee's main assignment, described in section 5 of tutorial chapter 09.
- `Wheel_Leg/` is the original wheel-legged project, holds the LQR and VMC solver code, and is meant as reference only, not to be edited.
- The ROS 2 tutorial has 10 chapters (00 to 09): setup, turtlesim, Python nodes, messages, services and parameters, launch files, TF2, serial link to the embedded controller board, and MuJoCo with ROS 2.
- The tutorials and unit READMEs appear to be in Chinese only; no English version is listed. A team that does not read Chinese would need to translate them.
- In `04-nav2/`, the `config` and `images` folders hold only placeholder files and `patrol_node` holds only a README, so no ready Nav2 configuration or patrol code is listed.
- The top README gives no ROS 2 build commands, library versions or measured control results. It sends readers to the unit READMEs, which were not read for this note.
- No license is stated, so reuse terms are unknown. Ask the authors before copying code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
